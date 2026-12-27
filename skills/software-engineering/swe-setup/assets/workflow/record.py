#!/usr/bin/env python3
"""Keep the pieces of work in this folder in order.

  record.py new spec SLUG --title TITLE [--from WHO]    a new spec, with the next number
  record.py new issue SLUG --title TITLE [--from WHO]   a new single issue, the same way
  record.py new ticket SLUG --in NUMBER --title TITLE   the next ticket of a spec
  record.py list [--all]                                what is open, or everything
  record.py check [NUMBER]                              what doesn't belong or is missing
  record.py save NUMBER MESSAGE                         check a piece, and commit it alone
  record.py save setup MESSAGE                          the same for the files at the top
  record.py save retros MESSAGE                         the same for the folder retros/
  record.py close NUMBER                                move a closed or dropped piece to closed/

SLUG is two to four words in lower case, joined by hyphens, that name the
outcome. `new` prints the file it made, for you to fill in. A number is taken
by making a folder with that name in .numbers/, which only one caller can do,
and no number is ever given out twice.

It can be called from any folder, and refuses to work from another project whose
main folder has the same name as this one's.

Needs Python 3.9, git, and nothing else.
"""

from __future__ import annotations

import argparse
import datetime
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOP = {"settings.md", "tracker.md", "for-agents.md", "record.py"}
TOP_FOLDERS = {"templates", "closed", "retros"}
TEMPLATES = "spec issue ticket build-notes sessions retro"
STRAY = "doesn't belong here"
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+){1,3}")
PIECE = re.compile(r"(\d+)-(.+)")
STATES = {"draft", "ready-for-agent", "needs-a-human", "closed", "dropped"}
TICKET_STATES = {"open", "merged", "dropped"}
# The title of whatever becomes one commit, a ticket or a single issue, unless the
# project's settings name another form for it.
COMMIT_TITLE = r"[a-z]+(\([^()]+\))?!?: \S.*"
# The heading under which a talk keeps its list in a draft.
DECISIONS = "\n## Decisions\n"
# How the template's line under `## Approval` starts, which stays until the launch.
WAITS = "<Stays as it is until"
# What may lie in each kind of folder.
WORK = r"notes\.md|answer-\d+\.md|(unfinished-)?(second-)?review-\d+\.md"
PIECE_FILES = (
    r"from-issue-[\w-]+\.md|build-notes\.md|sessions\.md|pull-request\.md|retro\.md"
)
SPEC_FILES = PIECE_FILES + r"|spec\.md|(unfinished-)?final-check-\d+\.md"
ISSUE_FILES = PIECE_FILES + r"|issue\.md|" + WORK
TICKET_FILES = r"ticket\.md|" + WORK
REBASE_FILES = r"rebase\.md|" + WORK.replace(r"notes\.md|", "")
FIRST_LINE = {
    r"(second-)?review-\d+\.md": r"VERDICT: (pass|changes|unverified), at [0-9a-f]{40}\b",
    r"answer-\d+\.md": r"ANSWER: at [0-9a-f]{40}\b",
    r"final-check-\d+\.md": r"FINAL CHECK: (pass|fail), at [0-9a-f]{40}\b",
    r"rebase\.md": r"REBASE:",
}


def fail(text: str) -> None:
    sys.exit(f"record.py: {text}")


def read(file: Path) -> str:
    return file.read_text(encoding="utf-8", errors="replace")


def git_in(folder: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(folder), *args],
        check=False,
        capture_output=True,
        text=True,
    )


def git(*args: str) -> subprocess.CompletedProcess[str]:
    return git_in(ROOT, *args)


def pieces() -> list[tuple[int, Path]]:
    """Every piece of work as (number, folder), by number."""
    found = []
    for parent in (ROOT, ROOT / "closed"):
        if parent.is_dir():
            for folder in parent.iterdir():
                match = PIECE.fullmatch(folder.name)
                if match and folder.is_dir():
                    found.append((int(match[1]), folder))
    return sorted(found)


def find(number: str) -> Path:
    if not number.isdigit():
        fail(f"{number!r} is not the number of a piece of work")
    folders = [folder for n, folder in pieces() if n == int(number)]
    if len(folders) != 1:
        fail(f"{len(folders)} folders have the number {number}")
    return folders[0]


def main_file(folder: Path) -> Path | None:
    for name in ("spec.md", "issue.md"):
        if (folder / name).is_file():
            return folder / name
    return None


def field(file: Path, name: str) -> str:
    """A line such as `Status: draft` from the top of a file."""
    for line in read(file).split("\n## ")[0].splitlines():
        if line.startswith(name + ":"):
            return line[len(name) + 1 :].strip()
    return ""


def title(file: Path) -> str:
    return read(file).partition("\n")[0].removeprefix("# ").strip()


def unfinished(retro: Path) -> bool:
    """Whether this retro was begun and has a step that isn't ticked."""
    step = r"^- \[ \] (Prerequisites|[1-5]\. )"
    return retro.is_file() and bool(re.search(step, read(retro), re.MULTILINE))


def retro_stopped(folder: Path) -> bool:
    return unfinished(folder / "retro.md")


def take_number(used: list[int], prefix: str = "") -> int:
    """The next number, from 1. PREFIX is a spec's, for its tickets."""
    numbers = ROOT / ".numbers"
    numbers.mkdir(exist_ok=True)
    pattern = re.compile(re.escape(prefix) + r"(\d+)")
    taken = [int(m[1]) for p in numbers.iterdir() if (m := pattern.fullmatch(p.name))]
    number = max(used + taken, default=0) + 1
    while True:
        try:
            (numbers / f"{prefix}{number}").mkdir()
            return number
        except FileExistsError:
            number += 1


def new(kind: str, slug: str, heading: str, origin: str, inside: str) -> None:
    if not SLUG.fullmatch(slug):
        fail(f"{slug!r}: a slug is two to four words such as csv-export")
    if "\n" in heading or not heading.strip():
        fail("a title is one line")
    template = ROOT / "templates" / f"{kind}.md"
    if not template.is_file():
        fail(f"{template} is missing: run /swe-setup")
    if kind == "ticket":
        if not inside:
            fail("a ticket needs --in NUMBER, its spec's number")
        spec = find(inside)
        if not (spec / "spec.md").is_file():
            fail(f"{spec.name} is no spec")
        tickets = spec / "tickets"
        tickets.mkdir(exist_ok=True)
        taken = [int(t.name[:2]) for t in tickets.iterdir() if t.name[:2].isdigit()]
        folder = tickets / f"{take_number(taken, f'{int(inside)}-'):02d}-{slug}"
        origin = f"spec {inside}"
    else:
        folder = ROOT / f"{take_number([n for n, _ in pieces()])}-{slug}"
    folder.mkdir()
    text = read(template).replace("ORIGIN", origin, 1).replace("TITLE", heading, 1)
    file = folder / f"{kind}.md"
    file.write_text(text, encoding="utf-8")
    print(file)


def show(everything: bool) -> None:
    rows = []
    for number, folder in pieces():
        is_open = folder.parent == ROOT or retro_stopped(folder)
        if not (everything or is_open):
            continue
        file = main_file(folder)
        if file is None:
            rows.append(
                f"{number:>4}  {'?':<16} {folder.name}: no spec.md, no issue.md"
            )
            continue
        state = field(file, "Status")
        notes = []
        tickets = sorted(folder.glob("tickets/*/ticket.md"))
        if tickets:
            merged = sum(field(t, "Status") == "merged" for t in tickets)
            notes.append(f"{merged} of {len(tickets)} tickets merged")
        text = read(file)
        if state == "draft" and DECISIONS in text:
            listed = text.split(DECISIONS, 1)[1].split("\n## ")[0]
            still_open = listed.count("\n- Open:")
            confirmed = "Confirmed: by " in listed
            notes.append(
                "decisions confirmed, to be written up"
                if confirmed
                else f"being talked through, {still_open} open"
            )
        elif state == "draft":
            approval = text.partition("\n## Approval\n")[2].strip()
            if approval.startswith("Taken back by a wipe"):
                notes.append("written up, its build was wiped")
            elif any(WAITS not in line for line in template_text(file)):
                notes.append("kept in the words it came with")
            else:
                notes.append("written up, waits for the launch")
        if state in {"ready-for-agent", "needs-a-human"}:
            started = (folder / "build-notes.md").is_file()
            notes.append("build started" if started else "not started")
        if state == "closed" and is_open:
            if (folder / "retro.md").is_file():
                notes.append("retro begun, not finished")
            elif file.name == "spec.md":
                notes.append("retro not begun")
        for name in ("From", "Pull request"):
            if field(file, name):
                notes.append(f"{name.lower()} {field(file, name)}")
        kind = file.stem
        rows.append(f"{number:>4}  {state:<16} {kind:<6} {title(file)}")
        rows.append(f"{'':>6}{folder.relative_to(ROOT)}; {'; '.join(notes)}")
    for file in sorted((ROOT / "retros").glob("*.md")):
        if unfinished(file):
            rows.append(f"{'':>6}retros/{file.name}: look back begun, not finished")
    print("\n".join(rows) or "nothing is open")
    print(since_retro())


def since_retro() -> str:
    """What came into the default branch since a retro last read it, as one line."""
    branch = setting("Default branch") or "main"
    folder = main_folder()
    if folder is None:
        return ""

    def project(*args: str) -> str:
        done = git_in(folder, *args)
        return "" if done.returncode else done.stdout.strip()

    here = (
        f"origin/{branch}"
        if project("rev-parse", "-q", "--verify", f"origin/{branch}")
        else branch
    )
    count = ("rev-list", "--count", "--first-parent")
    counts = []
    for pattern in ("*/retro.md", "closed/*/retro.md", "retros/*.md"):
        for file in ROOT.glob(pattern):
            commit = re.match(r"`?([0-9a-f]{7,40})", field(file, "Read up to"))
            if commit and file.parent.name != "templates":
                counts.append(project(*count, f"{commit[1]}..{here}"))
    known = [int(n) for n in counts if n]
    if known:
        return f"{min(known)} merged into {here} since the last retro"
    first = git("log", "--reverse", "--format=%cI").stdout.split("\n")[0]
    merged = project(*count, f"--since={first}", here) if first else ""
    return (
        f"{merged} merged into {here} since the setup, and no retro yet"
        if merged
        else ""
    )


def headings(text: str) -> list[str]:
    return [line for line in text.splitlines() if line.startswith("## ")]


def template_text(file: Path) -> list[str]:
    """The lines that are still as the template has them, waiting to be filled in."""
    pattern = read(ROOT / "templates" / file.name).splitlines()
    left = {line for line in pattern if re.search(r"<[^`]+>", line)}
    return [line for line in read(file).splitlines() if line in left]


def check_text(file: Path, template: str, strict: bool) -> list[str]:
    """Headings that are missing and, once approved, text of the template."""
    text = read(file)
    pattern = read(ROOT / "templates" / template)
    problems = [
        f"no heading `{h}`" for h in headings(pattern) if h not in headings(text)
    ]
    if strict:
        problems += [
            f"still has the template's text: {line[:60]}"
            for line in template_text(file)
        ]
    return [f"{file.relative_to(ROOT)}: {p}" for p in problems]


def check_folder(folder: Path, files: str, folders: str = "") -> list[str]:
    problems = []
    for entry in sorted(folder.iterdir()):
        name = entry.name
        if name == ".DS_Store":
            continue
        allowed = folders if entry.is_dir() else files
        if not re.fullmatch(allowed or r"(?!)", name):
            problems.append(f"{entry.relative_to(ROOT)}: {STRAY}")
        elif entry.is_file():
            for pattern, start in FIRST_LINE.items():
                first = read(entry).partition("\n")[0]
                if re.fullmatch(pattern, name) and not re.match(start, first):
                    where = entry.relative_to(ROOT)
                    problems.append(f"{where}: its first line is not the one it needs")
    return problems


def check_title(file: Path) -> list[str]:
    settings = ROOT / "settings.md"
    form = field(settings, "- Commit titles") if settings.is_file() else ""
    if form not in ("", "Conventional Commits"):
        return []  # a form of the project's own, which its AGENTS.md describes
    if re.fullmatch(COMMIT_TITLE, title(file)):
        return []
    rule = "becomes a commit's title, so it needs the form of one"
    example = "`feat(auth): rotate refresh tokens`"
    return [f"{file.relative_to(ROOT)}: its title {rule}, such as {example}"]


def check_piece(folder: Path) -> list[str]:
    file = main_file(folder)
    if file is None:
        return [f"{folder.name}: has no spec.md and no issue.md"]
    kind = file.stem
    folders = r"evidence|rebase-\d+|tickets" if kind == "spec" else "evidence"
    problems = check_folder(
        folder, SPEC_FILES if kind == "spec" else ISSUE_FILES, folders
    )
    problems += [
        f"{p.parent.relative_to(ROOT)}/.git: {STRAY}" for p in folder.rglob(".git")
    ]
    state = field(file, "Status")
    if state not in STATES:
        problems.append(f"{file.relative_to(ROOT)}: `Status: {state}` is no state")
    # One agent alone builds a kept draft from its words, without a branch line,
    # and leaves the rest of the file as it was.
    alone = state == "closed" and kind == "issue" and not field(file, "Branch")
    live = state not in {"draft", "dropped"} and not alone
    problems += check_text(file, file.name, live)
    if live and not re.search(
        r"^## Approval\n+(Approved|Asked for|Accepted) by ",
        read(file),
        re.MULTILINE,
    ):
        problems.append(f"{file.relative_to(ROOT)}: {state}, and no approval line")
    if live and file.name == "issue.md":
        problems += check_title(file)
    if live and DECISIONS in read(file):
        problems.append(
            f"{file.relative_to(ROOT)}: still has the talk's `## Decisions`"
        )
    for name in ("build-notes.md", "retro.md"):
        if (folder / name).is_file():
            problems += check_text(folder / name, name, False)
    for rebase in sorted(folder.glob("rebase-*")):
        problems += check_folder(rebase, REBASE_FILES)
    tickets = sorted(p for p in folder.glob("tickets/*") if p.name != ".DS_Store")
    numbers = [t.name[:2] for t in tickets]
    titles = [title(t / "ticket.md") for t in tickets if (t / "ticket.md").is_file()]
    for heading in sorted({t for t in titles if titles.count(t) > 1}):
        problems.append(f"{folder.name}: two tickets are titled {heading!r}")
    for ticket in tickets:
        where = ticket.relative_to(ROOT)
        text = ticket / "ticket.md"
        if not re.fullmatch(r"\d\d-.+", ticket.name) or not text.is_file():
            problems.append(f"{where}: is no ticket's folder with a ticket.md")
            continue
        if numbers.count(ticket.name[:2]) > 1:
            problems.append(f"{where}: its number is used twice")
        problems += check_folder(ticket, TICKET_FILES)
        problems += check_text(text, "ticket.md", live)
        if state == "draft" or live:
            problems += check_title(text)
        if state == "closed" and field(text, "Status") == "open":
            problems.append(f"{where}: is open, and its spec is closed")
        if field(text, "Status") not in TICKET_STATES:
            problems.append(f"{where}: `Status: {field(text, 'Status')}` is no state")
        for blocker in re.findall(r"\d+", field(text, "Blocked by")):
            if blocker not in numbers or blocker == ticket.name[:2]:
                problems.append(
                    f"{where}: blocked by {blocker}, which is no other ticket"
                )
    if (folder / "evidence").is_dir():
        written = "".join(
            read(p) for p in folder.rglob("*.md") if p.parent.name != "evidence"
        )
        for entry in sorted((folder / "evidence").iterdir()):
            if entry.name != ".DS_Store" and f"evidence/{entry.name}" not in written:
                where = entry.relative_to(ROOT)
                problems.append(f"{where}: no file here says what it is for")
    return problems


def check_top() -> list[str]:
    problems = [
        f"{name}: is missing, run /swe-setup"
        for name in sorted(TOP | {f"templates/{t}.md" for t in TEMPLATES.split()})
        if not (ROOT / name).is_file()
    ]
    problems += check_folder(
        ROOT / "templates", f"({TEMPLATES.replace(' ', '|')})\\.md"
    )
    if (ROOT / "retros").is_dir():
        problems += check_folder(ROOT / "retros", r"\d{4}-\d\d-\d\d(-\d)?\.md")
        for file in sorted((ROOT / "retros").glob("*.md")):
            problems += check_text(file, "retro.md", False)
    for parent in (ROOT, ROOT / "closed"):
        for entry in sorted(parent.iterdir()) if parent.is_dir() else []:
            known = TOP_FOLDERS if entry.is_dir() else TOP
            if entry.name.startswith(".") or (parent == ROOT and entry.name in known):
                continue
            if not (entry.is_dir() and PIECE.fullmatch(entry.name)):
                problems.append(f"{entry.relative_to(ROOT)}: {STRAY}")
    numbers = [n for n, _ in pieces()]
    for number in sorted({n for n in numbers if numbers.count(n) > 1}):
        problems.append(f"the number {number} is used twice")
    folder = main_folder()
    if folder is None or not folder.is_dir():
        problems.append("settings.md: its `Main folder` names no folder")
    machine = setting("This machine's settings")
    if machine and not Path(machine).expanduser().is_file():
        problems.append(f"settings.md names {machine}, and no such file is there")
    return problems


def setting(name: str) -> str:
    """The first word behind this name in settings.md, or nothing."""
    file = ROOT / "settings.md"
    text = read(file) if file.is_file() else ""
    match = re.search(rf"^- {name}: *(?:`([^`]+)`|([^\s`]+))", text, re.MULTILINE)
    return (match[1] or match[2]) if match else ""


def main_folder() -> Path | None:
    """The main folder of the project that this is the record of."""
    named = Path(setting("Main folder")).expanduser()
    return named if named.is_absolute() else None


def clone_of(folder: Path | None) -> Path | None:
    """The git folder that a project's main folder and its worktrees share."""
    if folder is None:
        return None
    asked = git_in(folder, "rev-parse", "--path-format=absolute", "--git-common-dir")
    return Path(asked.stdout.strip()).resolve() if asked.returncode == 0 else None


def refuse_namesake() -> None:
    """Stop in another project of this name: the record's place goes by the name."""
    folder, caller = main_folder(), clone_of(Path.cwd())
    if folder is None or caller in (None, clone_of(ROOT), clone_of(folder)):
        return
    listed = git_in(Path.cwd(), "worktree", "list", "--porcelain").stdout
    here = Path(listed.partition("\n")[0].removeprefix("worktree "))
    if here.name.lower() != ROOT.name.lower():
        return
    if not folder.is_dir():
        fail(
            f"settings.md says that the project's main folder is {folder}, which is"
            f" gone. If {here} is that project, it was moved: /swe-setup puts right"
            " what goes by the old path."
        )
    fail(
        f"this is the record of {folder}, and you are in {here}, another project of"
        " the same name. Records, worktrees and panes go by that name: tell the user"
        " that one of the two folders needs another."
    )


def keep_copies_ignored() -> None:
    """Agents get copies in .workflow/ in their worktree, which nobody may commit.

    The line that keeps git from it is in the project's clone. A new clone has lost
    it, and this record is still here.
    """
    clone = clone_of(main_folder())
    if clone is None:
        return
    file = clone / "info/exclude"
    text = file.read_bytes() if file.is_file() else b""
    if re.search(rb"^/?\.workflow/?\s*$", text, re.MULTILINE):
        return
    gap = b"" if not text or text.endswith(b"\n") else b"\n"
    file.parent.mkdir(exist_ok=True)
    with file.open("ab") as end:
        end.write(gap + b"/.workflow/\n")
    print(
        f"record.py: {main_folder()} is new since the last call: git didn't ignore the"
        f" agents' copies there, and now does, by a line in {file}. Either the project"
        " was cloned again, or another one has taken its name and its place. See which"
        " it is now: if what the settings and the pieces of work name isn't in that"
        " folder, stop, and tell the user that this record is about another project.",
        file=sys.stderr,
    )


def refuse_strays(problems: list[str]) -> None:
    """A file nobody expects may hold a secret, and history keeps what it gets."""
    strays = [p for p in problems if p.endswith(STRAY)]
    if strays:
        fail("nothing saved. Move these away or into evidence/:\n" + "\n".join(strays))


def save(which: str, message: str) -> None:
    top = git("rev-parse", "--show-toplevel").stdout.strip()
    if not top or Path(top).resolve() != ROOT:
        fail(f"{ROOT} is no longer a git repository of its own: tell the user")
    if which in {"setup", "retros"}:
        problems = check_top()
        names = ["retros"] if which == "retros" else sorted(TOP) + ["templates"]
        message = f"{which}: {message}"
    else:
        problems = check_piece(find(which))
        # Both places, so that a move to closed/ is one commit.
        name = find(which).name
        names = [name, f"closed/{name}"]
        message = f"{which}: {message}"
    refuse_strays(problems)
    print("\n".join(problems) or "check: nothing wrong")
    tracked = git("ls-files", "--", *names).stdout.splitlines()
    names = [
        n
        for n in names
        if (ROOT / n).exists() or any((t + "/").startswith(n + "/") for t in tracked)
    ]
    for _ in range(20):
        # -f, because the user's own ignore rules may name a file in evidence/.
        added = git("add", "-A", "-f", "--", *names, ":(exclude,glob)**/.DS_Store")
        done = added
        if not added.returncode:
            if not git("diff", "--cached", "--quiet", "--", *names).returncode:
                print("nothing had changed")
                break
            done = git("commit", "-qm", message, "--", *names)
            if not done.returncode:
                print("saved")
                break
        if "lock" not in done.stderr:
            fail(f"not saved: {(done.stderr or done.stdout).strip()}")
        time.sleep(0.25)  # another session is committing
    else:
        fail(f"not saved: {(done.stderr or done.stdout).strip()}")
    backup = backup_remote()
    if backup and git("push", "-q", backup, "HEAD").returncode:
        print(f"the backup {backup} could not be reached: tell the user once")


def backup_remote() -> str:
    name = setting("Backup of this folder")
    if name in ("", "none"):
        return ""
    # Only a remote that was added by hand, never an address from the file.
    if name in git("remote").stdout.split():
        return name
    print(f"the backup {name} is no remote of {ROOT}: tell the user")
    return ""


def close(number: str) -> None:
    folder = find(number)
    file = main_file(folder)
    if file is None or field(file, "Status") not in {"closed", "dropped"}:
        fail(f"{folder.name} is neither closed nor dropped")
    unscored = file.name == "spec.md" and not (folder / "retro.md").is_file()
    if unscored and field(file, "Status") == "closed":
        fail("its retro hasn't run. If the user wants none, say so in retro.md")
    if folder.parent == ROOT:
        refuse_strays(check_piece(folder))
        (ROOT / "closed").mkdir(exist_ok=True)
        folder.rename(ROOT / "closed" / folder.name)
    save(number, "moved to closed/")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    commands = parser.add_subparsers(dest="command", required=True)
    make = commands.add_parser("new")
    make.add_argument("kind", choices=["spec", "issue", "ticket"])
    make.add_argument("slug")
    make.add_argument("--title", required=True)
    make.add_argument("--from", dest="origin", default="the user")
    make.add_argument("--in", dest="inside", default="")
    commands.add_parser("list").add_argument("--all", action="store_true")
    commands.add_parser("check").add_argument("number", nargs="?")
    keep = commands.add_parser("save")
    keep.add_argument("which")
    keep.add_argument("message")
    commands.add_parser("close").add_argument("number")
    args = parser.parse_args()
    refuse_namesake()
    keep_copies_ignored()
    if args.command == "new":
        today = datetime.date.today().isoformat()  # noqa: DTZ011  # the user's own day
        new(args.kind, args.slug, args.title, f"{args.origin}, {today}", args.inside)
    elif args.command == "list":
        show(args.all)
    elif args.command == "save":
        save(args.which, args.message)
    elif args.command == "close":
        close(args.number)
    else:
        folders = [find(args.number)] if args.number else [f for _, f in pieces()]
        problems = [] if args.number else check_top()
        for folder in folders:
            problems += check_piece(folder)
        print("\n".join(problems) or "nothing wrong")
        sys.exit(1 if problems else 0)


if __name__ == "__main__":
    os.umask(0o077)
    main()
