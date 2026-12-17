"""Check the Factory ledger format without running anything named in a row."""

import argparse
import re
from pathlib import Path


MILESTONES = ("ID", "Outcome", "Done when", "Status", "Check")
UNITS = ("Unit", "Milestone", "Status", "Gaps", "Check", "Note")
OPEN = {"open", "active", "blocked", "later"}
RESOLVED = {"verified", "removed", "n/a"}


def table(path, columns):
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    if len(lines) < 4 or not lines[0].startswith("# ") or lines[1].strip():
        raise ValueError(f"{path}: expected a title, blank line and table")
    for number, line in enumerate(lines[2:], 3):
        location = f"{path}:{number}"
        cells = tuple(cell.strip() for cell in line.strip().split("|")[1:-1])
        if not re.fullmatch(r"\|.*\|", line.strip()) or len(cells) != len(columns) or not all(cells):
            raise ValueError(f"{location}: expected {len(columns)} cells, use '-' for absent values")
        if number == 3:
            if cells != columns:
                raise ValueError(f"{location}: expected columns {', '.join(columns)}")
        elif number == 4:
            if not all(re.fullmatch(r"-{3,}", cell) for cell in cells):
                raise ValueError(f"{location}: invalid table separator")
        else:
            yield location, cells


def outside_code_blocks(text):
    fence = None
    for line in text.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + fence + fence[0] + r"*[ \t]*", line):
                fence = None
            continue
        opening = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening.group(1)
        else:
            yield line


def note_ids(path):
    ids = set()
    prose = "\n".join(outside_code_blocks(path.read_text(encoding="utf-8")))
    sections = re.split(r"^## ", prose, flags=re.MULTILINE)
    for section in sections[1:]:
        heading, _, body = section.partition("\n")
        note, _, title = heading.partition(" ")
        if not re.fullmatch(r"N[1-9][0-9]*", note) or not title.strip() or not body.strip():
            raise ValueError(f"{path}: expected a numbered note with title and text at {heading!r}")
        if note in ids:
            raise ValueError(f"{path}: duplicate note {note}")
        ids.add(note)
    return ids


def require_pass(location, proof):
    if not re.fullmatch(r"PASS \S.*", proof) or proof == "PASS -":
        raise ValueError(f"{location}: record a passing check as 'PASS <name and result>'")


def check(root):
    notes = note_ids(root / "notes.md")
    milestones = {}
    members = {}
    for filename, statuses in (("ledger.md", OPEN), ("done.md", {"done"})):
        for location, (key, outcome, condition, status, proof) in table(root / filename, MILESTONES):
            if not re.fullmatch(r"M[1-9][0-9]*", key) or key in milestones:
                raise ValueError(f"{location}: invalid or duplicate milestone {key}")
            if status not in statuses:
                raise ValueError(f"{location}: check status {status!r} for {key}")
            if "-" in (outcome, condition, proof):
                raise ValueError(f"{location}: {key} needs an outcome, completion condition and check")
            if status == "done":
                require_pass(location, proof)
            milestones[key] = status
            members[key] = set()

    files = sorted((root / "units").rglob("*.md"))
    if not files:
        raise ValueError(f"{root}: expected at least one units/*.md table")
    units = set()
    for path in files:
        for location, (unit, key, status, gaps, proof, note) in table(path, UNITS):
            if unit == "-" or unit in units:
                raise ValueError(f"{location}: missing or duplicate unit {unit}")
            units.add(unit)
            if key not in milestones:
                raise ValueError(f"{location}: unknown milestone {key}")
            if note != "-" and note not in notes:
                raise ValueError(f"{location}: unknown note {note}")
            if status in {"todo", "partial"}:
                if gaps == "-" or proof == "-":
                    raise ValueError(f"{location}: {status} needs a gap and check")
            elif status == "verified":
                if gaps != "-":
                    raise ValueError(f"{location}: verified units must have no gaps")
                require_pass(location, proof)
            elif status in {"removed", "n/a"}:
                if note == "-" or gaps != "-" or proof != "-":
                    raise ValueError(f"{location}: {status} needs a note and no gaps or check")
            else:
                raise ValueError(f"{location}: unknown unit status {status}")
            members[key].add(status)

    for key, statuses in members.items():
        if not statuses:
            raise ValueError(f"{key}: milestone has no units")
        if milestones[key] == "done" and (statuses - RESOLVED or "verified" not in statuses):
            raise ValueError(f"{key}: done needs a verified unit and no unresolved units")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="directory containing ledger.md")
    args = parser.parse_args()
    try:
        check(args.work)
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from None
    print(f"{args.work}: ledger consistent")
