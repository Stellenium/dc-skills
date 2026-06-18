# Contributing

Stellenium DC Skills are portable, open-standard [Agent Skills](https://agentskills.io). The
guiding rule: **every skill folder must stay self-contained** so it works unchanged across Claude
surfaces and other agent tools.

## The edit loop

```bash
# 1. Make your change (SKILL.md body, a script, or a reference)
# 2. Refresh the per-skill reference copies
python3 plugin/scripts/sync-references.py
# 3. Validate everything
python3 plugin/scripts/validate-skills.py
```

CI runs the same steps plus a drift-check (`sync-references.py` then `git diff --exit-code`),
`py_compile` on all skill scripts, and JSON-lint on every `evals.json`.

## Shared references — single source of truth

The 11 shared reference files live in `plugin/references/` (the **canonical, editable source**).
`plugin/scripts/sync-references.py` copies each one a skill links to into
`plugin/skills/<name>/references/<file>`, prefixed with a `<!-- GENERATED ... -->` marker.

- **To change a shared reference:** edit it in `plugin/references/`, then run the sync. Commit both
  the source and the regenerated copies.
- **Do not edit the generated copies** in `plugin/skills/*/references/` — the drift-check will
  fail, and your edit will be overwritten on the next sync.
- Authored skill-local references (files not in the canonical set) live only under the skill and
  are edited in place.

## Authoring or editing a skill

- Copy `plugin/SKILL-TEMPLATE.md` to `plugin/skills/<name>/SKILL.md` for new skills.
- Frontmatter is **`name` + `description` only** at the top level; put `version`, `category`,
  `effort`, `inputs`, `outputs`, and `argument-hint` under `metadata`. `name` must match the
  directory name.
- Reference shared files as `references/<FILE>` (one level deep). **Never** use `../..` paths —
  they break portability and fail validation.
- Follow the canonical section spine documented in `plugin/CLAUDE.md`. Keep the body under 500
  lines; move long content into `references/`.
- `fin-*`, `comp-*`, and any skill producing jurisdiction-specific legal/regulatory guidance must
  include a top-level `## Disclaimer` section.
- Add/maintain `evals/evals.json` with the documented shape (`skill_name`, `evals[]` with `id`,
  `prompt`, `expected_output`, `assertions[]`).

## Evals config

`plugin/evals/promptfooconfig.yaml` is generated. After changing any `evals.json`, regenerate it:

```bash
python3 plugin/evals/generate-config.py
```
