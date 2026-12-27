#!/usr/bin/env python3
"""Wake the main agent when one of its agents needs it.

Runs in a tab of its own, in Herdr (`hc`) or Rex (`rex`). It asks the
multiplexer for the state of every pane whose name starts with --watch, and
types --line into the main agent's pane when one of them has stopped working or
has gone. It is the only thing that types there, so that nothing is sent
together with what the user has half typed. The names are the
ones that the tracker notes give.

  wake.py --main ID --watch PREFIX --line TEXT --check   look once, type nothing
  wake.py --main ID --watch PREFIX --line TEXT           run until ID is gone
  wake.py --main ID --line TEXT --at 'YYYY-MM-DD HH:MM'  type once, after that time

It holds the line back while the main agent sits at a question, while its input
box holds text or can't be found, and while it works, for up to ten minutes.
With nothing to report it types the line every ten minutes for as long as an
agent works, or the main agent's pane shows an error, which is how a main agent
that is out of usage gets started again. When no agent works any more it does so
once more and is then quiet.

Needs Python 3.9 and nothing else. On a Mac it keeps the machine awake while an
agent works, while the main agent's pane shows an error, and while it waits for
a time.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import subprocess
import sys
import time
from dataclasses import dataclass

STOPPED = {"idle", "done"}
RULE = set("─━═")
PROMPTS = {"❯", "›", ">"}
LAST_LOOK = "a last look, since no agent is working"


@dataclass
class Status:
    name: str
    state: str  # working, idle, done, blocked, error, or none when nothing reports
    mark: str  # changes when a new turn has ended

    @property
    def kind(self) -> str:
        return "stopped" if self.state in STOPPED else self.state


class LookFailed(Exception):
    """The multiplexer didn't answer, which says nothing about any pane."""


def run(*command: str, timeout: int = 20) -> str:
    try:
        done = subprocess.run(
            command, capture_output=True, text=True, timeout=timeout, check=False
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise LookFailed(str(error)) from error
    if done.returncode != 0:
        raise LookFailed((done.stderr or done.stdout).strip()[:200])
    return done.stdout


def run_json(*command: str):
    try:
        return json.loads(run(*command))
    except json.JSONDecodeError as error:
        raise LookFailed(f"{command[0]} printed no JSON") from error


class Herdr:
    submits = True  # its send brings the Enter along, in one step

    def names(self) -> dict[str, str]:
        found = run_json("hc", "ls", "--json")
        rows = found.get("terminals", []) if isinstance(found, dict) else found
        return {row["address"]: self.name(row) for row in rows}

    def name(self, row: dict) -> str:
        if row.get("name"):
            return row["name"]
        # A pane opened through the Herdr window has no name of its own, so
        # it gets one as a label, `swe=NAME`, which only `get` shows. A tab
        # opened by hand has the end of its `where`: `herdr-app / NAME`.
        try:
            labels = run_json("hc", "get", row["address"], "--json").get("labels") or {}
        except LookFailed:
            labels = {}  # it was closed since the list was made
        by_hand = (row.get("where") or "").rpartition(" / ")[2]
        return labels.get("swe") or by_hand

    def status(self, address: str, name: str) -> Status:
        got = run_json("hc", "get", address, "--json")
        status = got.get("status") or {}
        return Status(name, status.get("state") or "none", str(got.get("turn", "")))

    def screen(self, address: str) -> str:
        return run("hc", "read", "--lines", "0", address)

    def type_line(self, address: str, line: str) -> None:
        run("hc", "send", address, line, timeout=120)

    def enter(self, address: str) -> None:
        run("hc", "keys", address, "enter")


class Rex:
    submits = False  # its send only puts the text into the box

    def __init__(self, main: str) -> None:
        self.main = main
        self.session = ""

    def names(self) -> dict[str, str]:
        try:
            found = run_json(
                "rex", "window", "ls", "-s", self.session or self.main, "--json"
            )
        except LookFailed as error:
            if self.session and "not found" in str(error).lower():
                return {}
            raise
        self.session = found["session_id"]
        # Rex calls a block that nobody named `shell`.
        return {
            block["block_id"]: window.get("label") or ""
            if block.get("label") in (None, "", "shell")
            else block["label"]
            for window in found.get("windows", [])
            for layer in window.get("layers", [])
            for block in layer.get("blocks", [])
        }

    def status(self, address: str, name: str) -> Status:
        got = run_json("rex", "block", "call", "-b", address, "program_status")
        records = got.get("records") or [{}]
        last = max(records, key=lambda record: record.get("updated_at", ""))
        state = last.get("state") or "none"
        # Rex counts no turns. `done` with a new time is a new turn. Going from
        # `done` to `idle` is only the user having looked at the pane.
        mark = last.get("updated_at", "") if state == "done" else ""
        return Status(name, state, mark)

    def screen(self, address: str) -> str:
        # The capture brings the scrollback too, and only its end is the screen.
        text = run("rex", "capture", "-b", address, "--trim")
        return "\n".join(text.splitlines()[-60:])

    def type_line(self, address: str, line: str) -> None:
        run("rex", "send", "-b", address, line)

    def enter(self, address: str) -> None:
        run("rex", "send-key", "-b", address, "enter")


def is_rule(line: str) -> bool:
    text = line.strip()
    drawn = sum(character in RULE for character in text)
    if drawn < 20 or drawn < len(text) / 2:
        return False
    # The border of a table that somebody pasted ends in corners.
    return text[0] in RULE and text[-1] in RULE


def unsent_text(screen: str) -> str | None:
    """What stands in the input box: the lines between the last two rules."""
    lines = screen.splitlines()
    rules = [number for number, line in enumerate(lines) if is_rule(line)]
    if len(rules) < 2:
        return None
    inside = "\n".join(
        line.strip() for line in lines[rules[-2] + 1 : rules[-1]]
    ).strip()
    return inside[1:].strip() if inside[:1] in PROMPTS else inside


def say(text: str) -> None:
    now = datetime.datetime.now()  # noqa: DTZ005  # local time, for the user
    print(now.strftime("%F %H:%M:%S"), text, flush=True)


class Awake:
    """Keeps a Mac from going to sleep, for as long as it is needed."""

    def __init__(self) -> None:
        self.helper: subprocess.Popen | None = None

    def set(self, needed: bool) -> None:
        if needed and self.helper is None and sys.platform == "darwin":
            command = ["caffeinate", "-i", "-w", str(os.getpid())]
            try:
                self.helper = subprocess.Popen(command)
            except OSError:
                say("caffeinate isn't there, so the machine may go to sleep")
        elif not needed and self.helper is not None:
            self.helper.terminate()
            self.helper.wait()
            self.helper = None


class Loop:
    def __init__(self, mux: Herdr | Rex, options: argparse.Namespace) -> None:
        self.mux = mux
        self.options = options
        self.settled: dict[str, Status] = {}  # what each agent last showed for sure
        self.seen: dict[str, Status] = {}  # what it showed at the last look
        self.missing: dict[str, int] = {}
        self.closed: set[str] = set()  # went while the main agent worked
        self.main_kind = ""  # what the main agent's pane showed at the last look
        self.awake = Awake()
        self.news: dict[str, str] = {}  # what to wake the main agent for, by pane
        self.typed_at = time.monotonic()
        self.last_word_given = False
        self.held = ""

    def look(self) -> tuple[Status | None, dict[str, Status]]:
        try:
            return self.look_once()
        except (KeyError, TypeError, AttributeError) as error:
            raise LookFailed(f"it answered something unexpected: {error!r}") from error

    def look_once(self) -> tuple[Status | None, dict[str, Status]]:
        names = self.mux.names()
        main = self.options.main
        prefix = (self.options.watch or "").lower()
        own_pane = os.environ.get("HC_TERMINAL_ID") or os.environ.get("REX_BLOCK")
        agents = {
            address: self.agent(address, name)
            for address, name in names.items()
            if prefix
            and name.lower().startswith(prefix)
            and name.lower() not in (prefix + "wake", prefix + "wake-at")
            and address not in (main, own_pane)
        }
        return (self.mux.status(main, "main") if main in names else None), agents

    def agent(self, address: str, name: str) -> Status:
        try:
            return self.mux.status(address, name)
        except LookFailed:
            return Status(name, "none", "")  # one unreadable pane hides no other

    def take_in(self, main: Status, agents: dict[str, Status]) -> None:
        for address, now in agents.items():
            self.missing.pop(address, None)
            self.closed.discard(address)
            before, settled = self.seen.get(address), self.settled.get(address)
            self.seen[address] = now
            # Two looks in a row have to agree: an agent that starts, or that is
            # between two steps, shows a state for a moment.
            if before is None or (before.kind, before.mark) != (now.kind, now.mark):
                continue
            new_turn = bool(settled and now.mark and now.mark != settled.mark)
            if settled is None or settled.kind != now.kind or new_turn:
                if now.kind == "working":
                    self.news.pop(address, None)  # somebody has dealt with it
                elif settled is not None or now.kind != "none":
                    self.news[address] = f"{now.name} is {now.state}"
                self.settled[address] = now
            elif now.mark:
                self.settled[address] = now
        for address in [known for known in self.seen if known not in agents]:
            self.missing[address] = self.missing.get(address, 0) + 1
            # Its turn may have ended between closing the pane and this look.
            if "working" in (main.kind, self.main_kind):
                self.closed.add(address)
            if self.missing[address] < 2:
                continue
            gone = self.settled.pop(address, None) or self.seen[address]
            del self.seen[address], self.missing[address]
            # The main agent closes panes whose work is done, during its own turn.
            if address in self.closed and gone.kind == "stopped":
                self.news.pop(address, None)
            # A pane that never showed a state ran a plain program, such as a check.
            # An agent that ended and left its shell is in the news already.
            elif gone.kind != "none" or address in self.news:
                self.news[address] = f"{gone.name} has gone"
            self.closed.discard(address)
        self.main_kind = main.kind

    def due(self, main: Status, agents: dict[str, Status]) -> str:
        if self.news:
            self.last_word_given = False
            if main.kind == "working" and not self.overdue():
                return ""
            return next(iter(self.news.values()))
        if not self.overdue():
            return ""
        if main.kind == "error":
            return "the main agent's pane shows an error"
        if any(now.kind == "working" for now in agents.values()):
            self.last_word_given = False
            return "time for a look"
        if agents and not self.last_word_given:
            return LAST_LOOK
        return ""

    def overdue(self) -> bool:
        return time.monotonic() - self.typed_at >= self.options.again

    def deliver(self, main: Status, reason: str) -> bool:
        why_not = ""
        if main.kind == "blocked":
            why_not = "a question is open in the main agent's pane"
        elif main.kind == "none":
            why_not = "no agent reports from the main agent's pane"
        else:
            text = unsent_text(self.mux.screen(self.options.main))
            if text is None:
                why_not = "the main agent's input box can't be found on its screen"
            elif text and text != self.options.line:
                why_not = "there is unsent text in the main agent's input box"
        if why_not:
            if why_not != self.held:
                say(f"held back ({reason}): {why_not}")
            self.held = why_not
            return False
        if text != self.options.line:
            self.mux.type_line(self.options.main, self.options.line)
            time.sleep(2)
        # Enter goes only onto the line itself. The user may have begun to type
        # since the last look, and an Enter can be swallowed.
        text = unsent_text(self.mux.screen(self.options.main))
        if text == self.options.line:
            self.mux.enter(self.options.main)
            time.sleep(1)
            if unsent_text(self.mux.screen(self.options.main)) == self.options.line:
                return False
        elif text and not self.mux.submits and self.options.line in text:
            say("the line met text of the user's, so it was not sent")
            return False
        say(f"typed ({reason})")
        self.held = ""
        self.news.clear()
        self.typed_at = time.monotonic()
        self.last_word_given = reason == LAST_LOOK
        return True

    def run(self) -> int:
        main_missing = failures = 0
        while True:
            try:
                main, agents = self.look()
                failures = 0
                if main is None:
                    main_missing += 1
                    if main_missing >= 3:
                        say("the main agent's pane has gone, so this stops")
                        return 0
                else:
                    main_missing = 0
                    self.take_in(main, agents)
                    works = any(now.kind == "working" for now in agents.values())
                    self.awake.set(works or main.kind == "error")
                    if reason := self.due(main, agents):
                        self.deliver(main, reason)
            except LookFailed as error:
                failures += 1
                if failures in (1, 10):
                    say(f"the multiplexer didn't answer, trying again: {error}")
            time.sleep(self.options.every)

    def run_at(self, moment: datetime.datetime) -> int:
        say(f"waiting until {moment:%F %H:%M}")
        self.awake.set(True)
        try:
            self.look()  # learns which session this is, while the pane is there
        except LookFailed as error:
            say(f"the multiplexer didn't answer, trying again: {error}")
        while True:
            # The wall clock, because a machine that sleeps stops the other one.
            if datetime.datetime.now() > moment:  # noqa: DTZ005  # both are local time
                try:
                    main, _ = self.look()
                    if main is None:
                        say("the main agent's pane has gone, so this stops")
                        return 0
                    if main.kind != "working" and self.deliver(main, "it is time"):
                        return 0
                except LookFailed as error:
                    say(f"the multiplexer didn't answer, trying again: {error}")
            time.sleep(self.options.every)

    def check(self) -> int:
        main, agents = self.look()
        if main is None:
            print(f"main agent: no pane has the ID {self.options.main}")
            return 1
        print(f"main agent: {main.state}")
        if self.options.watch:
            print(f"panes named {self.options.watch}...: {len(agents)}")
        for address, now in agents.items():
            print(f"  {now.name} ({address}): {now.state}")
        text = unsent_text(self.mux.screen(self.options.main))
        print(
            "input box: not found, so unsent text can't be seen"
            if text is None
            else f"input box: {'holds text' if text else 'empty'}"
        )
        nobody = bool(self.options.watch) and not agents
        return 1 if main.kind == "none" or text is None or nobody else 0


def multiplexer(options: argparse.Namespace) -> Herdr | Rex:
    inside = {
        "herdr": bool(os.environ.get("HC_TERMINAL_ID")),
        "rex": bool(os.environ.get("REX_BLOCK")),
    }
    name = options.multiplexer
    if not name:
        found = [key for key, here in inside.items() if here]
        if len(found) != 1:
            sys.exit("Can't tell which multiplexer this is: give --multiplexer.")
        name = found[0]
    return Herdr() if name == "herdr" else Rex(options.main)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--main", required=True, help="ID of the main agent's pane")
    parser.add_argument("--line", required=True, help="the line to type there")
    parser.add_argument("--watch", help="how the names of the agents' panes start")
    parser.add_argument("--at", help="type the line once, after 'YYYY-MM-DD HH:MM'")
    parser.add_argument("--check", action="store_true", help="look once and stop")
    parser.add_argument("--multiplexer", choices=["herdr", "rex"])
    parser.add_argument("--every", type=float, default=10, help="seconds between looks")
    parser.add_argument(
        "--again", type=float, default=600, help="seconds until the line is due again"
    )
    options = parser.parse_args()
    if not options.watch and not options.at:
        parser.error("give --watch or --at")
    moment = None
    if options.at:
        try:
            # Local time, as the user gives it.
            moment = datetime.datetime.strptime(options.at, "%Y-%m-%d %H:%M")  # noqa: DTZ007
        except ValueError:
            parser.error("--at takes 'YYYY-MM-DD HH:MM', in local time")
    loop = Loop(multiplexer(options), options)
    if options.check:
        try:
            return loop.check()
        except LookFailed as error:
            sys.exit(f"The multiplexer didn't answer: {error}")
    say(f"watching {options.watch or 'the clock'}")
    return loop.run_at(moment) if moment else loop.run()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
