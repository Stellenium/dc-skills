# CLAUDE.md

This file provides guidance when working with code in this repository.

## Project Overview

**Stellenium DC Skills** — 50 portable, open-standard Agent Skills for AI/HPC data center
development, plus 11 shared reference data files and a project wizard, covering predevelopment
through operations handoff. Skills are authored to the open [`SKILL.md` standard](https://agentskills.io):
each skill folder is self-contained and runs unchanged across Claude surfaces (Claude Code,
Cowork, claude.ai/API upload, plugin/marketplace) and other agent tools that adopt the standard.

## Repository Structure

- `.claude-plugin/plugin.json` — plugin manifest (name, version, description, author)
- `skills/<name>/SKILL.md` — one directory per skill with YAML frontmatter + Markdown body
- `skills/<name>/references/` — per-skill copies of any shared references the skill uses
  (generated from `references/`) plus any authored skill-local references
- `skills/<name>/scripts/` — optional Python/Bash helpers for compute-heavy skills
- `skills/<name>/evals/evals.json` — test cases for the skill
- `references/` — **canonical source** for the 11 shared reference data files (edit here)
- `scripts/validate-skills.py` — open-spec conformance validator (run in CI)
- `scripts/sync-references.py` — copies canonical references into each skill folder
- `SKILL-TEMPLATE.md` — authoring template for new skills

## Self-Contained References Architecture

To stay portable, no skill may point outside its own folder (the open spec requires relative
paths one level deep; `../../` escapes break claude.ai zip-upload, API upload, and non-Claude
tools). The pattern:

- The 11 shared references have a **single source of truth** in `references/`.
- `scripts/sync-references.py` scans each `SKILL.md` for `references/<file>` links and copies any
  matching canonical file into `skills/<name>/references/<file>`, prefixed with a
  `<!-- GENERATED ... -->` marker. **Do not edit the generated copies** — edit the source in
  `references/` and re-run the sync.
- Authored skill-local references (e.g. `eng-cooling-design/references/cooling-technologies.md`)
  are not in the canonical set and are left untouched by the sync.

**Edit loop:** edit content → `python3 scripts/sync-references.py` → `python3 scripts/validate-skills.py`.
See `../CONTRIBUTING.md`.

## Naming Conventions

Skills use category prefixes: `predev-`, `eng-`, `comp-`, `proc-`, `fin-`, `bd-`. The wizard is
`dc-project-wizard`. The `name` in frontmatter must match the directory name.

## Skill Design Principles

- **Progressive discovery**: Phase 1 (critical questions) → Phase 2 (context refinement). Consume
  upstream skill output when available (declared via `metadata.inputs`/`metadata.outputs`).
- **Brownfield awareness**: shared skills branch on greenfield/brownfield; dedicated brownfield
  skills exist for conversion, density upgrade, capacity planning.
- **Facility type coverage**: relevant skills handle traditional, hyperscale, sovereign, colo,
  modular/prefab, and edge through discovery branching.
- **Effort tagging**: `metadata.effort: high` on the 12 compute-heavy, script-bearing skills.

## Canonical Section Spine

```
(frontmatter) → # Title + overview → ## What I Need from Upstream (if any, before Phase 1)
→ ## Phase 1: Critical Discovery → ## Phase 2: Context Refinement → (domain analysis sections)
→ ## Output → ## Gotchas → ## Disclaimer (fin-*, comp-*, and any skill producing
jurisdiction-specific legal/regulatory guidance) → ## Evaluations
```

`dc-project-wizard` is an intentional orchestrator outlier and does not follow this spine.

## SKILL.md Frontmatter Schema

Top-level frontmatter is kept minimal per the open spec; everything else lives under `metadata`.

| Key | Required | Usage |
|-----|----------|-------|
| `name` | Yes | 1-64 chars, lowercase alphanumeric + single hyphens, must match directory name. No reserved words (`anthropic`/`claude`). |
| `description` | Yes | ≤1024 chars, third-person. Include "Use when..." and "Trigger with..." phrases for discovery, plus key outputs. |
| `metadata` | No | Key→value map (see below). |
| `license` | No | SPDX identifier if set per-skill. |

`metadata` keys used in this library:

| Key | Usage |
|-----|-------|
| `version` | Skill version (currently `"1.1"`). |
| `category` | `predev` \| `eng` \| `comp` \| `proc` \| `fin` \| `bd` \| `wizard`. |
| `effort` | `high` for script-bearing skills; omit otherwise. |
| `inputs` | Upstream artifact-type names consumed (drives wizard chaining/provenance). |
| `outputs` | Artifact-type names produced. |
| `argument-hint` | Optional single-argument hint (e.g. `"<IT-load-MW>"`). |

## Distribution

Self-contained, open-standard skills install across surfaces (see `../README.md` for commands):

- **Claude plugin/marketplace** (Claude Code, Cowork) — install the whole library.
- **Manual skills folder** — copy a skill into `~/.claude/skills/` or `.claude/skills/`.
- **claude.ai / API upload** — zip a self-contained skill folder and upload.
- **Other agents** — drop folders into `.agents/skills/` or `.github/skills/`.

## Validation

CI (`.github/workflows/validate.yml`) runs `scripts/validate-skills.py` (frontmatter +
self-containment + spec rules), a references drift-check (`sync-references.py` then
`git diff --exit-code`), `py_compile` over all skill scripts, and JSON-lint of every
`evals.json`. The legacy `scripts/validate-all.sh` is a shim that calls the Python validator.
