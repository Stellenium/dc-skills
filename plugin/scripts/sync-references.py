#!/usr/bin/env python3
"""sync-references.py -- Populate per-skill copies of shared reference files.

Single source of truth: plugin/references/ (the editable library, 11 files).
For each skill, this scans its SKILL.md for `references/<file>` link targets and,
for any <file> that exists in the canonical plugin/references/ set, writes a copy
into plugin/skills/<name>/references/<file> prefixed with a generated-marker
comment. This makes every skill folder self-contained (zippable / portable).

Authored skill-local references (files NOT in the canonical set, e.g.
cooling-technologies.md) are left untouched.

The operation is idempotent: re-running on a synced tree produces no diff. CI
uses that property as a drift-check (sync, then `git diff --exit-code`).

Usage: python3 plugin/scripts/sync-references.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PLUGIN_DIR = Path(__file__).resolve().parent.parent
SKILLS_DIR = PLUGIN_DIR / "skills"
CANONICAL_DIR = PLUGIN_DIR / "references"

# Matches `references/<file>` targets (markdown link, backtick, or bare),
# capturing the filename. Excludes any path with a slash after references/.
REF_TOKEN_RE = re.compile(r"(?:\.\./)*references/([A-Za-z0-9._-]+)")


def marker(filename: str) -> str:
    return (
        f"<!-- GENERATED from plugin/references/{filename} — edit the source, then run "
        f"scripts/sync-references.py. Do not edit this copy. -->\n"
    )


def main() -> int:
    if not CANONICAL_DIR.is_dir():
        print(f"ERROR: canonical references dir not found: {CANONICAL_DIR}", file=sys.stderr)
        return 2

    canonical = {p.name: p for p in CANONICAL_DIR.glob("*.md")}
    written = 0

    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if not skill_dir.is_dir() or skill_dir.name == "_template":
            continue
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            continue

        body = skill_file.read_text(encoding="utf-8")
        wanted = {m for m in REF_TOKEN_RE.findall(body) if m in canonical}
        if not wanted:
            continue

        dest_dir = skill_dir / "references"
        dest_dir.mkdir(exist_ok=True)
        for filename in sorted(wanted):
            content = marker(filename) + canonical[filename].read_text(encoding="utf-8")
            dest = dest_dir / filename
            if not dest.exists() or dest.read_text(encoding="utf-8") != content:
                dest.write_text(content, encoding="utf-8")
                written += 1
                print(f"synced {skill_dir.name}/references/{filename}")

    print(f"\nDone. {written} file(s) written/updated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
