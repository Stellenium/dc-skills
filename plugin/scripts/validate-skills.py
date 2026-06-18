#!/usr/bin/env python3
"""validate-skills.py -- Open-spec conformance validator for DC Skills.

Validates every skill under plugin/skills/ against the open Agent Skills spec
(agentskills.io) plus this library's conventions. Replaces the old
validate-all.sh, which broke on apostrophes in descriptions.

Checks per skill:
  - frontmatter is the first ---...--- block and parses as a YAML mapping
  - name: ^[a-z0-9]+(-[a-z0-9]+)*$, <=64 chars, == directory name,
    no reserved words (anthropic/claude), no XML tags
  - description: non-empty, <=1024 chars, no XML tags (warn on first-person voice)
  - top-level keys limited to: name, description, metadata, license
  - self-containment: every references/<f> and scripts/<f> path in the body
    resolves to a file inside the skill folder; zero '../..' anywhere in body
  - body <= 500 lines
  - evals/evals.json (if present) parses and has the documented shape

Exit code is non-zero if any skill has an error. Warnings never fail the build.

Usage: python3 plugin/scripts/validate-skills.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml  # type: ignore
    HAVE_YAML = True
except ImportError:  # pragma: no cover - fallback path
    HAVE_YAML = False

PLUGIN_DIR = Path(__file__).resolve().parent.parent
SKILLS_DIR = PLUGIN_DIR / "skills"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
XML_TAG_RE = re.compile(r"<[^>]+>")
RESERVED_WORDS = ("anthropic", "claude")
ALLOWED_TOP_LEVEL_KEYS = {"name", "description", "metadata", "license"}
# Reference/script path tokens, in markdown links or backticks or bare text.
PATH_TOKEN_RE = re.compile(r"(?:\.\./)*(?:references|scripts)/[A-Za-z0-9._/-]+")
FIRST_PERSON_RE = re.compile(r"\b(I|I'?ll|I'?m|my|me)\b")


def split_frontmatter(text: str):
    """Return (frontmatter_str, body_str) using only the first ---...--- block."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            fm = "\n".join(lines[1:i])
            body = "\n".join(lines[i + 1:])
            return fm, body
    return None, text


def parse_frontmatter(fm: str):
    if HAVE_YAML:
        return yaml.safe_load(fm)
    # Minimal fallback: top-level "key:" detection only.
    data = {}
    for line in fm.splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):", line)
        if m:
            data[m.group(1)] = True
    return data


def validate_skill(skill_dir: Path):
    """Return (errors, warnings) lists for one skill."""
    errors: list[str] = []
    warnings: list[str] = []
    name = skill_dir.name
    skill_file = skill_dir / "SKILL.md"

    if not skill_file.is_file():
        return [f"SKILL.md not found"], warnings

    text = skill_file.read_text(encoding="utf-8")
    fm_str, body = split_frontmatter(text)
    if fm_str is None:
        return ["no YAML frontmatter (--- block) at top of file"], warnings

    try:
        fm = parse_frontmatter(fm_str)
    except Exception as exc:  # noqa: BLE001
        return [f"frontmatter is not valid YAML: {exc}"], warnings

    if not isinstance(fm, dict):
        return ["frontmatter is not a YAML mapping"], warnings

    # --- name ---
    fm_name = fm.get("name")
    if not fm_name or not isinstance(fm_name, str):
        errors.append("missing or empty 'name'")
    else:
        if not NAME_RE.match(fm_name):
            errors.append(f"'name' ({fm_name!r}) must be lowercase alphanumeric + single hyphens")
        if len(fm_name) > 64:
            errors.append(f"'name' exceeds 64 chars ({len(fm_name)})")
        if fm_name != name:
            errors.append(f"'name' ({fm_name!r}) does not match directory name ({name!r})")
        low = fm_name.lower()
        for word in RESERVED_WORDS:
            if word in low:
                errors.append(f"'name' contains reserved word {word!r}")
        if XML_TAG_RE.search(fm_name):
            errors.append("'name' contains XML tags")

    # --- description ---
    desc = fm.get("description")
    if not desc or not isinstance(desc, str):
        errors.append("missing or empty 'description'")
    else:
        if len(desc) > 1024:
            errors.append(f"'description' exceeds 1024 chars ({len(desc)})")
        if XML_TAG_RE.search(desc):
            errors.append("'description' contains XML tags")
        if FIRST_PERSON_RE.search(desc):
            warnings.append("'description' uses first-person voice (prefer third person)")

    # --- top-level keys allowlist ---
    for key in fm:
        if key not in ALLOWED_TOP_LEVEL_KEYS:
            errors.append(
                f"disallowed top-level frontmatter key {key!r} "
                f"(allowed: {', '.join(sorted(ALLOWED_TOP_LEVEL_KEYS))}; "
                f"move extras into 'metadata')"
            )

    # --- body line budget ---
    body_lines = body.splitlines()
    if len(body_lines) > 500:
        errors.append(f"body exceeds 500 lines ({len(body_lines)})")

    # --- self-containment ---
    if "../.." in body:
        errors.append("body contains '../..' path escape (must be self-contained)")
    for token in PATH_TOKEN_RE.findall(body):
        if token.startswith("../"):
            # Already flagged by the '../..' check above; skip resolution.
            continue
        target = skill_dir / token
        if not target.exists():
            errors.append(f"link target {token!r} does not resolve inside the skill folder")

    # --- evals.json shape ---
    evals_file = skill_dir / "evals" / "evals.json"
    if evals_file.is_file():
        try:
            data = json.loads(evals_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"evals/evals.json is invalid JSON: {exc}")
        else:
            if not isinstance(data, dict) or "evals" not in data or "skill_name" not in data:
                errors.append("evals/evals.json missing 'skill_name' or 'evals'")
            elif not isinstance(data["evals"], list) or not data["evals"]:
                errors.append("evals/evals.json 'evals' must be a non-empty list")
            else:
                for idx, ev in enumerate(data["evals"]):
                    missing = [k for k in ("id", "prompt", "expected_output", "assertions") if k not in ev]
                    if missing:
                        errors.append(f"evals/evals.json eval #{idx} missing keys: {missing}")
                        break

    return errors, warnings


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: skills dir not found: {SKILLS_DIR}", file=sys.stderr)
        return 2

    total_errors = 0
    total_warnings = 0
    checked = 0

    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if not skill_dir.is_dir() or skill_dir.name == "_template":
            continue
        checked += 1
        errors, warnings = validate_skill(skill_dir)
        if errors:
            total_errors += len(errors)
            print(f"FAIL [{skill_dir.name}]")
            for e in errors:
                print(f"    error: {e}")
        for w in warnings:
            total_warnings += 1
            print(f"WARN [{skill_dir.name}]: {w}")

    print()
    if not HAVE_YAML:
        print("NOTE: PyYAML not installed; used minimal frontmatter fallback.")
    if total_errors:
        print(f"VALIDATION FAILED: {total_errors} error(s) across {checked} skill(s), "
              f"{total_warnings} warning(s).")
        return 1
    print(f"ALL CHECKS PASSED: {checked} skill(s) validated, {total_warnings} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
