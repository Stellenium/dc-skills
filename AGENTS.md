# AGENTS.md

Guidance for AI agents working in this repository.

## What this repo is

**Stellenium DC Skills** — a library of 50 portable [Agent Skills](https://agentskills.io) for
AI/HPC data center development, authored to the open `SKILL.md` standard. Each skill folder under
`plugin/skills/<name>/` is self-contained (`SKILL.md` + bundled `references/`, `scripts/`,
`evals/`) and runs unchanged across Claude surfaces and other agent tools.

## Using the skills

Each skill describes a structured, domain-expert workflow that produces a real deliverable
(feasibility reports, power models, financial models, RFPs, …). To run one, read its
`plugin/skills/<name>/SKILL.md` and follow its phases. Skills declare what they consume and
produce via `metadata.inputs` / `metadata.outputs`; `dc-project-wizard` recommends an order.
Tools that auto-discover skills will surface them directly; tools that only read `AGENTS.md` can
treat `plugin/skills/` as the skill catalog.

## Developing in this repo

The library has tooling that must stay green — see `CONTRIBUTING.md` for the full loop. In short:

- Shared references have a single source in `plugin/references/`; per-skill copies are generated
  by `plugin/scripts/sync-references.py`. **Never edit the generated copies.**
- Keep skills self-contained: no `../..` path escapes; reference/script links resolve inside the
  skill folder.
- After any change, run `python3 plugin/scripts/sync-references.py` then
  `python3 plugin/scripts/validate-skills.py`.

## Project-specific guidance

`plugin/CLAUDE.md` documents the frontmatter schema, the canonical section spine, the
self-contained-references architecture, and distribution.
