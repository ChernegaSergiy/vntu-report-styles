#!/usr/bin/env python3
"""Generate vntu-structure.sty from data/structure.toml.

Usage:
    python3 scripts/gen_structure.py           # write vntu-structure.sty
    python3 scripts/gen_structure.py --check   # fail if the file is out of date

Needs Python 3.11 or newer (tomllib); no third-party packages.
"""

import argparse
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "structure.toml"
OUTPUT = ROOT / "vntu-structure.sty"

ID_RE = re.compile(r"^[a-z][a-z0-9]*$")
# Characters that would change meaning inside a TeX macro definition.
TEX_SPECIAL = set("\\{}%#&~^_$")


def fail(message: str) -> None:
    sys.exit(f"error: {message}")


def check_text(where: str, text: str) -> str:
    bad = sorted(set(text) & TEX_SPECIAL)
    if bad:
        fail(f"{where}: contains TeX special characters {' '.join(bad)}")
    return text


def aliases_for(entry: dict) -> list[str]:
    """Keys accepted for a department: id, abbreviation and extra aliases."""
    keys = [entry["id"]]
    for key in [entry.get("short"), *entry.get("aliases", [])]:
        if key:
            keys += [key, key.lower()]
    # Keep the order, drop repeats.
    return list(dict.fromkeys(keys))


def load() -> dict:
    with DATA.open("rb") as file:
        return tomllib.load(file)


def validate(data: dict) -> None:
    faculties = {}
    for faculty in data.get("faculty", []):
        fid = faculty.get("id", "")
        if not ID_RE.match(fid):
            fail(f"faculty id {fid!r} must be lowercase letters and digits")
        if fid in faculties:
            fail(f"duplicate faculty id {fid!r}")
        check_text(f"faculty {fid}", faculty.get("name", ""))
        if not faculty["name"]:
            fail(f"faculty {fid} has no name")
        faculties[fid] = faculty

    seen = {}
    department_ids = set()
    for department in data.get("department", []):
        did = department.get("id", "")
        if not ID_RE.match(did):
            fail(f"department id {did!r} must be lowercase letters and digits")
        if did in department_ids:
            fail(f"duplicate department id {did!r}")
        department_ids.add(did)
        if not department.get("name"):
            fail(f"department {did} has no name")
        check_text(f"department {did}", department["name"])
        faculty = department.get("faculty")
        if faculty is not None and faculty not in faculties:
            fail(f"department {did} refers to unknown faculty {faculty!r}")
        for key in aliases_for(department):
            check_text(f"department {did} key {key!r}", key)
            if key in seen and seen[key] != did:
                fail(f"key {key!r} is used by both {seen[key]} and {did}")
            seen[key] = did

    university = data.get("university", {})
    for field in ("ministry", "name"):
        if not university.get(field):
            fail(f"[university] needs a {field!r} value")
        check_text(f"university {field}", university[field])


def render(data: dict) -> str:
    university = data["university"]
    lines = [
        "% Generated from data/structure.toml by scripts/gen_structure.py.",
        "% Do not edit by hand: change the data file and run `make structure`.",
        "\\NeedsTeXFormat{LaTeX2e}",
        "\\ProvidesPackage{vntu-structure}[VNTU faculties and departments]",
        "",
        f"\\@namedef{{vntu@ministry}}{{{university['ministry']}}}",
        f"\\@namedef{{vntu@university}}{{{university['name']}}}",
        "",
    ]
    for faculty in data.get("faculty", []):
        lines.append(f"\\@namedef{{vntu@faculty@{faculty['id']}}}{{{faculty['name']}}}")
    lines.append("")
    for department in data.get("department", []):
        did = department["id"]
        lines.append(f"\\@namedef{{vntu@dept@{did}@name}}{{{department['name']}}}")
        lines.append(f"\\@namedef{{vntu@dept@{did}@faculty}}{{{department.get('faculty', '')}}}")
        for key in aliases_for(department):
            lines.append(f"\\@namedef{{vntu@alias@{key}}}{{{did}}}")
        lines.append("")
    lines.append("\\endinput")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--check", action="store_true", help="fail if vntu-structure.sty is out of date"
    )
    args = parser.parse_args()

    data = load()
    validate(data)
    text = render(data)

    if args.check:
        current = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
        if current != text:
            fail(f"{OUTPUT.name} is out of date; run `make structure`")
        print(f"{OUTPUT.name} is up to date")
        return

    OUTPUT.write_text(text, encoding="utf-8")
    departments = len(data.get("department", []))
    print(f"wrote {OUTPUT.name}: {len(data.get('faculty', []))} faculties, {departments} departments")


if __name__ == "__main__":
    main()
