#!/usr/bin/env python3
"""Record what is on a machine before a test run, then find what the run left.

Runs on macOS and Linux with Python 3.9 or later, standard library only.
It reads and lists. It never moves or removes anything.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

RECORD_NAME = "record.json"
# A tool can write a file a moment before the record's own time is taken.
MARGIN_SECONDS = 60
# Bigger files are disk images and databases of other programs. They are
# listed as not searched, so that skipping them is never taken for a pass.
DEFAULT_MAX_MB = 256
# One read of a file that is being searched. Small enough to hold in memory.
CHUNK_BYTES = 1 << 20
# Output past this many lines of one kind is cut by most agent harnesses.
DEFAULT_MAX_LINES = 200

EXIT_CLEAN, EXIT_FOUND, EXIT_USAGE, EXIT_NOT_CHECKED = 0, 1, 2, 3

EPILOG = """\
examples:
  check_leftovers.py record LOG/start --list ~/Projects --tree ~/agents/worktrees \\
      --tree ~/agents/workflow --tree ~/.pi/agent/sessions --sum ~/.codex/config.toml
  check_leftovers.py search LOG/start my-proj my_proj --skip LOG
  check_leftovers.py compare LOG/start

record always lists the top level of the home folder, of the cache folders
and of the temporary folders. Add the projects folder, the folders with
worktrees and records, and each agent's sessions and settings.

search prints one line for each thing found, tab-separated:
  name  PATH                the name holds one of the NAMEs (a folder is not opened)
  text  PATH  COUNT  NAMES  a file changed since the record holds these NAMEs
  new   PATH                made since the record, in a cache or temporary folder
A new line is not always the run's: other programs write there too. Give a
NAME in every form a tool might write it, such as my-proj and my_proj.
Compressed and encrypted files are not searched inside.

exit status:
  0  nothing found, or nothing differs
  1  something found, or something differs
  2  wrong arguments
  3  could not check: no record, a record already there, or no folder to read
"""


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    sys.exit(EXIT_NOT_CHECKED)


def expand(path: str) -> str:
    return os.path.abspath(os.path.expanduser(path))


def temp_folders() -> list[str]:
    found = []
    for folder in (tempfile.gettempdir(), "/tmp", "/var/tmp"):
        real = os.path.realpath(folder)
        if os.path.isdir(real) and real not in found:
            found.append(real)
    return found


def cache_folders() -> list[str]:
    home = Path.home()
    return [
        str(p) for p in (home / "Library" / "Caches", home / ".cache") if p.is_dir()
    ]


def read_place(kind: str, path: str) -> dict:
    """Read one place as it is now: a list of names, a tree or a checksum."""
    place = {"kind": kind, "path": path, "state": "present"}
    try:
        if kind == "sum":
            digest = hashlib.sha256()
            with open(path, "rb") as handle:
                for block in iter(lambda: handle.read(CHUNK_BYTES), b""):
                    digest.update(block)
            place["sha256"] = digest.hexdigest()
        elif kind == "list":
            place["entries"] = sorted(os.listdir(path))
        else:
            # os.walk says nothing about a folder that is missing, so ask first.
            os.listdir(path)
            entries = {}
            for folder, _, files in os.walk(path):
                rel = os.path.relpath(folder, path)
                if rel != ".":
                    entries[rel + os.sep] = 0
                for name in files:
                    try:
                        size = os.lstat(os.path.join(folder, name)).st_size
                    except OSError:
                        size = -1
                    entries[os.path.normpath(os.path.join(rel, name))] = size
            place["entries"] = entries
    except FileNotFoundError:
        return {"kind": kind, "path": path, "state": "missing"}
    except OSError as error:
        return {"kind": kind, "path": path, "state": f"unreadable: {error.strerror}"}
    return place


def load_record(start: str) -> dict:
    record_file = os.path.join(start, RECORD_NAME)
    try:
        with open(record_file, encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        fail(f"no record at {record_file}. Run `record {start}` before the run starts.")
    except (OSError, ValueError) as error:
        fail(f"the record at {record_file} can't be read: {error}")
    return {}


def do_record(args: argparse.Namespace) -> int:
    start = expand(args.start)
    record_file = os.path.join(start, RECORD_NAME)
    if os.path.exists(record_file) and not args.replace:
        made = load_record(start).get("made_at", "an unknown time")
        fail(
            f"a record made at {made} is already at {record_file}. A new one would hide "
            "what has been left since then. Pass --replace only if nothing has run since."
        )
    wanted = [("list", str(Path.home()))]
    wanted += [("list", folder) for folder in cache_folders() + temp_folders()]
    wanted += [("list", expand(p)) for p in args.list]
    wanted += [("tree", expand(p)) for p in args.tree]
    wanted += [("sum", expand(p)) for p in args.sum]
    places = []
    for kind, path in dict.fromkeys(wanted):
        place = read_place(kind, path)
        places.append(place)
        size = len(place.get("entries", [])) if kind != "sum" else 1
        print(
            f"{kind}\t{path}\t{place['state']}\t{size if place['state'] == 'present' else 0}"
        )
    now = datetime.now(timezone.utc)  # noqa: UP017  # Python 3.9 has no datetime.UTC
    record = {
        "made_at": now.isoformat(timespec="seconds"),
        "made_at_seconds": now.timestamp(),
        "places": places,
    }
    os.makedirs(start, exist_ok=True)
    with open(record_file, "w", encoding="utf-8") as handle:
        json.dump(record, handle, indent=1)
    print(
        f"recorded {len(places)} places at {record['made_at']} in {record_file}",
        file=sys.stderr,
    )
    return EXIT_CLEAN


def differences(before: dict, now: dict) -> list[str]:
    if before["state"] != now["state"]:
        return [f"was {before['state']}, is {now['state']}"]
    if before["state"] != "present":
        return []
    if before["kind"] == "sum":
        return (
            [] if before["sha256"] == now["sha256"] else ["the file's contents changed"]
        )
    old, new = before["entries"], now["entries"]
    lines = [f"+ {name}" for name in sorted(set(new) - set(old))]
    lines += [f"- {name}" for name in sorted(set(old) - set(new))]
    if before["kind"] == "tree":
        lines += [
            f"~ {name}"
            for name in sorted(set(old) & set(new))
            if old[name] != new[name]
        ]
    return lines


def do_compare(args: argparse.Namespace) -> int:
    record = load_record(expand(args.start))
    differing = 0
    for before in record["places"]:
        lines = differences(before, read_place(before["kind"], before["path"]))
        differing += bool(lines)
        print(
            f"{'differs' if lines else 'same'}\t{before['kind']}\t{before['path']}\t{len(lines)}"
        )
        for line in lines[: args.max]:
            print(f"\t{line}")
        if len(lines) > args.max:
            print(f"\t... {len(lines) - args.max} more: raise --max to see them")
    print(
        f"{differing} of {len(record['places'])} places differ from the record "
        f"made at {record['made_at']}. + is new, - is gone, ~ has changed size.",
        file=sys.stderr,
    )
    return EXIT_FOUND if differing else EXIT_CLEAN


def holds(path: str, needles: list[bytes]) -> dict[bytes, int]:
    """Count how often each needle occurs in a file, read a chunk at a time."""
    overlap = max(len(needle) for needle in needles) - 1
    counts, tail = dict.fromkeys(needles, 0), b""
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(CHUNK_BYTES), b""):
            data = tail + block.lower()
            for needle in needles:
                # What lies wholly in the tail was counted with the chunk before.
                counts[needle] += data.count(needle) - tail.count(needle)
            tail = data[-overlap:] if overlap else b""
    return {needle: count for needle, count in counts.items() if count}


def made_at(status: os.stat_result) -> float:
    """When a file was made, where the system keeps that, else when it last changed."""
    return getattr(status, "st_birthtime", status.st_mtime)


class Search:
    def __init__(self, names: list[str], since: float, skip: list[str], max_bytes: int):
        self.names = [name.lower() for name in names]
        self.needles = [name.encode() for name in self.names]
        self.since, self.skip, self.max_bytes = since, skip, max_bytes
        self.found: dict[str, list[str]] = {"name": [], "text": [], "new": []}
        self.listed: set[str] = set()
        self.unreadable: list[str] = []
        self.too_big: list[str] = []
        self.walked = 0

    def skipped(self, path: str) -> bool:
        return any(path == s or path.startswith(s + os.sep) for s in self.skip)

    def walk(self, root: str) -> None:
        try:
            entries = sorted(os.scandir(root), key=lambda entry: entry.name)
        except OSError:
            self.unreadable.append(root)
            return
        for entry in entries:
            if self.skipped(entry.path):
                continue
            self.walked += 1
            if any(name in entry.name.lower() for name in self.names):
                self.found["name"].append(entry.path)
                self.listed.add(entry.path)
                continue
            try:
                if entry.is_dir(follow_symlinks=False):
                    self.walk(entry.path)
                elif entry.is_file(follow_symlinks=False):
                    self.read(entry)
            except OSError:
                self.unreadable.append(entry.path)

    def read(self, entry: os.DirEntry) -> None:
        status = entry.stat(follow_symlinks=False)
        if status.st_mtime < self.since:
            return
        if status.st_size > self.max_bytes:
            self.too_big.append(entry.path)
            return
        counts = holds(entry.path, self.needles)
        if counts:
            names = ",".join(needle.decode() for needle in counts)
            self.found["text"].append(f"{entry.path}\t{sum(counts.values())}\t{names}")
            self.listed.add(entry.path)

    def new_under(self, folder: str, depth: int) -> None:
        try:
            entries = sorted(os.scandir(folder), key=lambda entry: entry.name)
        except OSError:
            return
        for entry in entries:
            if self.skipped(entry.path) or entry.path in self.listed:
                continue
            try:
                status = entry.stat(follow_symlinks=False)
                if made_at(status) >= self.since:
                    self.found["new"].append(entry.path)
                elif depth > 1 and entry.is_dir(follow_symlinks=False):
                    self.new_under(entry.path, depth - 1)
            except OSError:
                continue


def parse_since(text: str, record: dict) -> float:
    if text == "record":
        return record["made_at_seconds"] - MARGIN_SECONDS
    if text == "all":
        return 0.0
    try:
        # Before Python 3.11, fromisoformat can't read a time that ends in Z.
        moment = datetime.fromisoformat(text.replace("Z", "+00:00"))  # noqa: FURB162
    except ValueError:
        print(
            f"error: --since takes `record`, `all` or a time such as 2026-01-31T18:00:00Z. "
            f'Received: "{text}"',
            file=sys.stderr,
        )
        sys.exit(EXIT_USAGE)
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)  # noqa: UP017  # as above
    return moment.timestamp()


def do_search(args: argparse.Namespace) -> int:
    start = expand(args.start)
    record = load_record(start)
    short = [name for name in args.names if len(name) < 3]
    if short:
        print(
            f"error: a NAME under three letters matches too much: {short}",
            file=sys.stderr,
        )
        return EXIT_USAGE
    roots = [expand(p) for p in args.root] or [str(Path.home())] + temp_folders()
    roots = [root for root in dict.fromkeys(roots) if os.path.isdir(root)]
    if not roots:
        fail("none of the folders to search exists")
    search = Search(
        args.names,
        parse_since(args.since, record),
        [start] + [expand(p) for p in args.skip],
        args.max_mb << 20,
    )
    for root in roots:
        search.walk(root)
    for folder in temp_folders():
        search.new_under(folder, 1)
    for folder in cache_folders():
        search.new_under(folder, 2)
    total = 0
    for kind, lines in search.found.items():
        total += len(lines)
        for line in lines[: args.max]:
            print(f"{kind}\t{line}")
        if len(lines) > args.max:
            print(f"{kind}\t... {len(lines) - args.max} more: raise --max to see them")
    notes = [
        f"looked at {search.walked} paths under {', '.join(roots)}",
        f"found {total}",
    ]
    for label, paths in (
        ("could not read", search.unreadable),
        (f"not searched inside, over {args.max_mb} MB", search.too_big),
    ):
        if paths:
            notes.append(f"{label}: {len(paths)}, such as {', '.join(paths[:5])}")
    print(". ".join(notes) + ".", file=sys.stderr)
    return EXIT_FOUND if total else EXIT_CLEAN


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.split("\n\n")[0],
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    commands = parser.add_subparsers(
        dest="command", required=True, metavar="{record,compare,search}"
    )

    record = commands.add_parser(
        "record", help="write the starting record, before the run"
    )
    record.add_argument(
        "start", metavar="START", help="folder the record is written to"
    )
    record.add_argument(
        "--list",
        action="append",
        default=[],
        metavar="DIR",
        help="record the names in DIR",
    )
    record.add_argument(
        "--tree",
        action="append",
        default=[],
        metavar="DIR",
        help="record every path under DIR",
    )
    record.add_argument(
        "--sum",
        action="append",
        default=[],
        metavar="FILE",
        help="record FILE's checksum",
    )
    record.add_argument(
        "--replace",
        action="store_true",
        help="overwrite a record that is already there",
    )
    record.set_defaults(run=do_record)

    compare = commands.add_parser("compare", help="list what differs from the record")
    compare.add_argument("start", metavar="START", help="folder that holds the record")
    compare.add_argument(
        "--max",
        type=int,
        default=DEFAULT_MAX_LINES,
        help="lines to print for one place",
    )
    compare.set_defaults(run=do_compare)

    search = commands.add_parser(
        "search", help="find what names the run's projects or is new"
    )
    search.add_argument("start", metavar="START", help="folder that holds the record")
    search.add_argument(
        "names",
        nargs="+",
        metavar="NAME",
        help="a project's name, in each form a tool writes",
    )
    search.add_argument(
        "--root",
        action="append",
        default=[],
        metavar="DIR",
        help="search here instead of the home and temporary folders",
    )
    search.add_argument(
        "--skip",
        action="append",
        default=[],
        metavar="DIR",
        help="leave this folder out, such as the log folder",
    )
    search.add_argument(
        "--since",
        default="record",
        metavar="TIME",
        help="search inside files changed since TIME, or `all` (default: the record's time)",
    )
    search.add_argument(
        "--max-mb",
        type=int,
        default=DEFAULT_MAX_MB,
        help="largest file to search inside",
    )
    search.add_argument(
        "--max", type=int, default=DEFAULT_MAX_LINES, help="lines to print for one kind"
    )
    search.set_defaults(run=do_search)

    args = parser.parse_args()
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
