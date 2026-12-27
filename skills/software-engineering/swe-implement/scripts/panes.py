#!/usr/bin/env python3
"""Open, name, find and close the panes of this workflow, in Herdr or Rex.

The main agent has the left side of its tab, and there is one of it. The agents
it starts share the right side: two of them one below the other, more of them
also side by side. A seventh one, or one for which there is no room, gets a tab
of its own. So does a wake-up loop, which Herdr then keeps out of its lists. An
agent's pane never takes the keyboard from the user. The next main agent's does,
because they go on in it.

  panes.py check                             which multiplexer, and where agents open
  panes.py name NAME                         gives the pane this runs in its name
  panes.py open WORKTREE --run FILE          an agent, on the right
  panes.py open FOLDER --run FILE --tab NAME a program that needs no look at it
  panes.py next FOLDER NAME --run FILE       the next main agent, left of this pane
  panes.py list [NAME]                       the panes, and what they are doing
  panes.py close NAME...                     these, never the one it runs in
  panes.py close --all NAME                  this one and every NAME-..., but that one
  panes.py close --own                       the one it runs in, as your last act

FILE holds shell lines that `sh` runs in the folder, and has been read when the
command returns. An agent is named by the end of its worktree's path in lower
case: ~/agents/worktrees/shop/45/export-button is `shop-45-export-button`. NAME
stands for whole parts, so `shop-4` is no start of it. Names are looked up at the
moment they are used, because a multiplexer gives an old ID to a new pane.

When an agent's program ends, its pane stays until it is closed, with its last
words and the state `error`. What is typed into it then goes nowhere. `list` calls
any other program that has ended `ended`, and `open --tab` takes its place.

Needs Python 3.9 and `wake.py` beside it.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import re
import shutil
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from wake import Herdr, LookFailed, Rex, run, run_json

MOST_ON_THE_RIGHT = 6
# On less than this, an agent's questions and its input box don't fit.
MIN_COLUMNS, MIN_ROWS = 50, 14
ENDED = "[ended, exit code"
# What each multiplexer knows of a program's state comes from this sequence, and
# the last one stays when the program dies. So these lines say what became of it.
STATE = r"printf '\033]7501;state={}\033\\'"
RUN = 'cd "$1" && sh "$2"; echo "' + ENDED + ' $?]"; '
AGENT = RUN + STATE.format("error:app=swe") + "; exec cat > /dev/null"
PLAIN = RUN + STATE.format("clear") + "; exec cat > /dev/null"
MAIN = 'cd "$1" && sh "$2"; ' + STATE.format("clear") + '; exec "${SHELL:-sh}"'


@dataclass
class Pane:
    name: str
    address: str
    tab: str
    columns: int
    rows: int
    folder: str
    program: str
    # In Herdr. An agent's: how it was split off on the right, `tl` for the left
    # half of the top half. The main agent's: the size that the right side has.
    place: str = ""


class HerdrPanes:
    title = "Herdr"

    def __init__(self) -> None:
        self.look = Herdr()
        self.own = self.pane(os.environ["HC_TERMINAL_ID"])
        # Without the window, as on a server, panes can't be placed.
        self.can_split = bool(
            shutil.which("herdr-app") and self.own.address in self.places()
        )

    def pane(self, address: str) -> Pane:
        got = run_json("hc", "get", address, "--json")
        labels, front = got.get("labels") or {}, got.get("foreground") or {}
        return Pane(
            labels.get("swe") or got.get("name") or "",
            got["address"],
            labels.get("herdr.tab", ""),
            got.get("cols") or 0,
            got.get("rows") or 0,
            front.get("cwd") or got.get("cwd") or "",
            (got.get("status") or {}).get("app") or front.get("name") or "",
            labels.get("swe.place", ""),
        )

    def all(self) -> list[Pane]:
        found = run_json("hc", "ls", "--json")
        rows = found.get("terminals", []) if isinstance(found, dict) else found
        return [self.pane(row["address"]) for row in rows]

    def places(self) -> dict[str, tuple[str, str]]:
        """The window's own IDs for each terminal: its pane, and its space."""
        try:
            found = run_json("herdr-app", "ls")
        except LookFailed:
            return {}
        return {
            row["terminal"]: (row["pane"], space["id"])
            for space in (found["spaces"] if isinstance(found, dict) else found)
            for tab in space.get("tabs", [])
            for row in tab.get("terminals", [])
            if row.get("pane")
        }

    def window(self, command: str, **arguments) -> dict:
        return run_json("herdr-app", "do", command, json.dumps(arguments))

    def sizes(self, right: list[Pane]) -> list[tuple[int, int]]:
        """Worked out: Herdr goes on giving a pane's old size while its tab is hidden."""
        columns, rows = self.own.columns, self.own.rows
        shown = run_json("herdr-app", "status").get("tab") == self.own.tab
        if not shown and self.own.place:
            columns, rows = map(int, self.own.place.split("x"))
        places = [pane.place for pane in right]
        found = []
        for pane in right:
            share = {"lr": 1.0, "tb": 1.0}
            for i, half in enumerate(pane.place):
                pair = "lr" if half in "lr" else "tb"
                other = pane.place[:i] + pair.replace(half, "")
                if any(p.startswith(other) for p in places):  # else it has closed
                    share[pair] /= 2
            wide, high = int(columns * share["lr"]), int(rows * share["tb"])
            if shown:  # its size is the real one, and the user may have moved a border
                wide, high = min(wide, pane.columns), min(high, pane.rows)
            found.append((wide, high))
        return found

    def split(self, beside: Pane, side: str, name: str, start: list[str]) -> Pane:
        places = self.places()
        mine = places[self.own.address][0]
        made = self.window(
            "pane.split",
            direction="down" if side == "below" else "right",
            pane=places[beside.address][0],
            argv=start,
        )
        self.name(made["terminal"], name)
        self.window("pane.rename", pane=made["pane"], name=name)
        if beside.address == self.own.address:
            half = f"{beside.columns // 2}x{beside.rows}"
            run("hc", "label", self.own.address, f"swe.place={half}")
        else:
            old, new = "tb" if side == "below" else "lr"
            run("hc", "label", beside.address, f"swe.place={beside.place}{old}")
            run("hc", "label", made["terminal"], f"swe.place={beside.place}{new}")
        if side == "left":
            self.window("pane.swap", pane=mine, target=made["pane"])
        else:
            # The new pane has the keyboard now. Zooming in on this one and out
            # again gives it back, and leaves alone which tab the user looks at.
            self.window("pane.zoom", pane=mine)
            self.window("pane.zoom", pane=mine)
        return self.pane(made["terminal"])

    def new_tab(self, name: str, folder: str, start: list[str]) -> Pane:
        if self.can_split:
            space = self.places()[self.own.address][1]
            made = self.window(
                "tab.new",
                name=name,
                space=space,
                folder=folder,
                argv=start,
                focus=False,
            )["terminal"]
            self.name(made, name)
        else:
            options = ["--cwd", folder, "--label", f"swe={name}"]
            made = run_json(
                *("hc", "run", "--bg", "--outlive-parent", "--no-notify", *options),
                *("--", *start),
            )["address"]
        return self.pane(made)

    def put_away(self, pane: Pane) -> str:
        """Its tab leaves the lists and runs on. Herdr brings it back when it is shown."""
        if self.can_split and pane.tab:
            with contextlib.suppress(LookFailed):  # an older Herdr can't
                self.window("tab.settle", id=pane.tab)
                return ", which Herdr keeps out of its lists"
        return ""

    def name(self, address: str, name: str) -> None:
        run("hc", "label", address, f"swe={name}")

    def close(self, address: str) -> None:
        run("hc", "kill", address)


class RexPanes:
    title = "Rex"
    can_split = True

    def __init__(self) -> None:
        own = run_json("rex", "block", "inspect", os.environ["REX_BLOCK"], "--json")
        self.look = Rex(own["block"]["block_id"])
        self.session = own["session_id"]
        self.own = self.pane(own["block"])

    def pane(self, block: dict) -> Pane:
        address = block["block_id"]
        size = run_json("rex", "block", "call", "-b", address, "size")
        front = run_json("rex", "block", "call", "-b", address, "process")
        front = front.get("foreground") or front.get("child") or {}
        return Pane(
            block.get("label") or "",
            address,
            block.get("window_id") or "",
            size.get("columns") or 0,
            size.get("rows") or 0,
            front.get("cwd") or "",
            front.get("name") or "",
        )

    def all(self) -> list[Pane]:
        found = run_json("rex", "block", "ls", "-s", self.session, "--json")
        panes = []
        for block in found.get("blocks", []):
            try:
                panes.append(self.pane(block))
            except LookFailed:
                continue  # a block that is no terminal has no size and no program
        return panes

    def made(self, *command: str) -> str:
        return run_json("rex", *command)["block_ids"][0]

    def found(self, address: str) -> Pane:
        return self.pane(
            run_json("rex", "block", "inspect", address, "--json")["block"]
        )

    def sizes(self, right: list[Pane]) -> list[tuple[int, int]]:
        """Worked out from the smallest, because one that isn't shown keeps an old size."""
        view = run_json("rex", "api", "call", "-s", self.session, "session.view")
        parts = {}

        def walk(node: dict) -> None:
            if "split" in node:
                walk(node["split"]["before"])
                walk(node["split"]["after"])
            else:
                parts[node["block_id"]] = node["rect"][2:]

        for window in view["windows"]:
            for layer in window["layers"]:
                if layer["kind"] == "tiled":
                    walk(layer["layout"])
        mine = [(pane, *parts[pane.address]) for pane in (self.own, *right)]
        columns = min(pane.columns / width for pane, width, _ in mine)
        rows = min(pane.rows / height for pane, _, height in mine)
        return [(int(columns * w), int(rows * h)) for _, w, h in mine[1:]]

    def split(self, beside: Pane, side: str, name: str, start: list[str]) -> Pane:
        focus = "true" if side == "left" else "false"
        return self.found(
            self.made(
                *("split", "-b", beside.address, f"--split={side}", f"--focus={focus}"),
                *("--label", name, "--json", "--", *start),
            )
        )

    def new_tab(self, name: str, folder: str, start: list[str]) -> Pane:
        address = self.made(
            *("window", "new", name, "-s", self.session, "-c", folder),
            *("--focus=false", "--json", "--", *start),
        )
        self.name(address, name)
        return self.found(address)

    def put_away(self, pane: Pane) -> str:
        return ""  # Rex has no place for a window that isn't in its list

    def name(self, address: str, name: str) -> None:
        run("rex", "block", "rename", address, name)

    def close(self, address: str) -> None:
        run("rex", "block", "close", address)


def here() -> HerdrPanes | RexPanes:
    if os.environ.get("REX_BLOCK"):
        return RexPanes()
    if os.environ.get("HC_TERMINAL_ID"):
        return HerdrPanes()
    sys.exit(
        "This runs in no pane of Herdr or Rex: REX_BLOCK and HC_TERMINAL_ID are not set."
    )


def under(pane: Pane, name: str) -> bool:
    """Whether the pane has this name, or one that goes on after a dash."""
    return f"{pane.name.lower()}-".startswith(f"{name.lower().rstrip('-')}-")


def main_name(name: str, folder: str) -> str:
    """The name, if it is one by which other sessions find a main agent."""
    name = name.lower()
    try:
        git = run("git", "-C", folder, "rev-parse", "--git-common-dir").strip()
    except LookFailed:
        return name  # no repository to compare it with
    repository = (Path(folder) / git).resolve().parent.name.lower()
    if not re.fullmatch(re.escape(repository) + r"(-\d+|-[a-z]+)?", name):
        sys.exit(
            f"Nobody would find {name}. A main agent's pane is {repository}-NUMBER,"
            f" with the piece's number alone, such as {repository}-7."
        )
    return name


def others(panes: HerdrPanes | RexPanes) -> list[Pane]:
    return [pane for pane in panes.all() if pane.address != panes.own.address]


def open_agent(
    panes: HerdrPanes | RexPanes, folder: str, file: str
) -> tuple[Pane, str]:
    parts = [part.lower() for part in Path(folder).parts[-3:]]
    name = "-".join(parts)
    there = others(panes)
    if any(pane.name.lower() == name for pane in there):
        sys.exit(f"{name} is open already. Type to it, or close it first.")
    start = ["sh", "-c", AGENT, "swe", folder, file]
    right = [p for p in there if under(p, parts[0]) and p.tab == panes.own.tab]
    if panes.can_split and not right and panes.own.columns >= 2 * MIN_COLUMNS:
        return panes.split(panes.own, "right", name, start), "on the right"
    if panes.can_split and 0 < len(right) < MOST_ON_THE_RIGHT:
        sizes = panes.sizes(right)
        largest = max(range(len(right)), key=lambda i: sizes[i][0] * sizes[i][1])
        beside, (columns, rows) = right[largest], sizes[largest]
        wide, tall = columns >= 2 * MIN_COLUMNS, rows >= 2 * MIN_ROWS
        # Two lie one below the other, where lines have their full length. From
        # the third on they stand side by side: rows run out before columns do.
        if tall and (len(right) == 1 or not wide):
            made = panes.split(beside, "below", name, start)
            return made, f"below {beside.name}"
        if wide:
            made = panes.split(beside, "right", name, start)
            return made, f"right of {beside.name}"
    return panes.new_tab(name, folder, start), "in a tab of its own"


def open_program(
    panes: HerdrPanes | RexPanes, folder: str, file: str, name: str
) -> tuple[Pane, str]:
    """In a tab, and never two of one name: two wake-up loops would both type."""
    for pane in others(panes):
        if pane.name.lower() != name:
            continue
        if ENDED not in panes.look.screen(pane.address):
            sys.exit(f"{name} is open already. Close it first.")
        panes.close(pane.address)
        print(f"closed the old {name}, which had ended")
    start = ["sh", "-c", PLAIN, "swe", folder, file]
    made = panes.new_tab(name, folder, start)
    away = panes.put_away(made) if re.search(r"-wake(-at)?$", name) else ""
    return made, f"in a tab of its own{away}"


def see_it_run(panes: HerdrPanes | RexPanes, made: Pane, where: str) -> int:
    time.sleep(2)  # it reads its file in this time, and one that can't start has ended
    screen = panes.look.screen(made.address).strip()
    if ENDED in screen:
        panes.close(made.address)
        print(f"{made.name} ended as soon as it started, so it is closed. It said:")
        print("\n".join(screen.splitlines()[-20:]))
        return 1
    print(f"{made.name}  {made.address}  {where}")
    return 0


def close(panes: HerdrPanes | RexPanes, options: argparse.Namespace) -> int:
    if options.own:
        panes.close(panes.own.address)
        return 0
    if bool(options.names) == bool(options.all):
        sys.exit("Give names, or --all NAME, or --own.")
    if options.all:
        found = [pane for pane in others(panes) if under(pane, options.all)]
    else:
        wanted = [name.lower() for name in options.names]
        found = [pane for pane in others(panes) if pane.name.lower() in wanted]
        for name in wanted:
            if name not in [pane.name.lower() for pane in found]:
                print(f"{name}: no other pane has this name")
    # First what could start another agent: the main one, then its wake-up loop.
    found.sort(key=lambda pane: (pane.name.count("-"), "-wake" not in pane.name))
    for pane in found:
        panes.close(pane.address)
        print(f"closed {pane.name}")
    if options.all and under(panes.own, options.all):
        print(f"left open: {panes.own.name}, which is this pane")
    return 0


def without_main_agent(names: list[str], name: str) -> list[str]:
    """The builds that still have agents or a loop, but no pane of their own name."""
    names, start = [one.lower() for one in names], name.lower().rstrip("-")
    builds = (re.match(re.escape(start) + r"-\d+(?=-)", one) for one in names)
    found = {build[0] for build in builds if build}
    if not found and re.search(r"-\d+$", start):  # the name of one build
        rest = [one[len(start) :] for one in names if one.startswith(f"{start}-")]
        if any(not one.startswith(("-explore-", "-setup-")) for one in rest):
            found = {start}
    return sorted(found - set(names))


def show(panes: HerdrPanes | RexPanes, name: str) -> int:
    shown = [pane for pane in panes.all() if not name or under(pane, name)]
    if name:
        for gone in without_main_agent([pane.name for pane in shown], name):
            print(f"{gone}  no such pane: this build's main agent is gone")
    for pane in shown:
        state = panes.look.status(pane.address, pane.name).state
        if state == "none" and ENDED in panes.look.screen(pane.address):
            state = "ended"
        mine = "  (this pane)" if pane.address == panes.own.address else ""
        print(
            f"{pane.name or '(no name)'}  {pane.address}  {pane.program}  {state}"
            f"  {pane.folder}{mine}"
        )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check")
    commands.add_parser("name").add_argument("name")
    make = commands.add_parser("open")
    make.add_argument("folder")
    make.add_argument("--run", required=True, metavar="FILE")
    make.add_argument("--tab", metavar="NAME")
    after = commands.add_parser("next")
    after.add_argument("folder")
    after.add_argument("name")
    after.add_argument("--run", required=True, metavar="FILE")
    commands.add_parser("list").add_argument("name", nargs="?", default="")
    end = commands.add_parser("close")
    end.add_argument("names", nargs="*", metavar="NAME")
    end.add_argument("--all", metavar="NAME")
    end.add_argument("--own", action="store_true")
    options = parser.parse_args()
    panes = here()
    if options.command == "check":
        beside = panes.can_split and panes.own.columns >= 2 * MIN_COLUMNS
        where = "on the right of this pane" if beside else "in tabs of their own"
        print(f"{panes.title}, pane {panes.own.address}: agents open {where}")
        return 0
    if options.command == "name":
        panes.name(panes.own.address, main_name(options.name, os.getcwd()))
        return 0
    if options.command == "list":
        return show(panes, options.name)
    if options.command == "close":
        return close(panes, options)
    folder = str(Path(options.folder).expanduser().resolve())
    file = str(Path(options.run).expanduser().resolve())
    if not Path(folder).is_dir() or not Path(file).is_file():
        sys.exit(f"{folder} has to be a folder, and {file} a file.")
    if options.command == "next":
        name = main_name(options.name, folder)
        start = ["sh", "-c", MAIN, "swe", folder, file]
        if panes.can_split:
            made, where = panes.split(panes.own, "left", name, start), "on the left"
        else:
            made, where = panes.new_tab(name, folder, start), "in a tab of its own"
    elif options.tab:
        made, where = open_program(panes, folder, file, options.tab.lower())
    else:
        made, where = open_agent(panes, folder, file)
    return see_it_run(panes, made, where)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except LookFailed as error:
        sys.exit(f"The multiplexer didn't do it: {error}")
