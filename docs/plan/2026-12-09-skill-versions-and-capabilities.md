# Plan: skill versions and capabilities

Status: In progress — batch 1 (C1–C3) approved 2026-12-09; batch 2 (C4–C7) is BACKLOG T12

Decision: [ADR 0009](../adr/0009-skills-carry-a-version-and-capabilities.md). Contract details:
[`../reference/skill-anatomy.md`](../reference/skill-anatomy.md).

## Owner answers (2026-12-09)

- `update` means: repo A was set up with a skill's `init`; after that skill changes, the owner
  runs the skill's `update` in A to align A with the new guidance.
- Versions use semver. Each artifact has its own `v<N>`, and `SKILL.md` carries the main
  version.
- The target repo records the full skill version (`@<x.y.z>` on markers, and the `Guide:` line).
- Artifact markers use integer `v<N>`.
- History lives in a skill-local `CHANGELOG.md`, which has no `[Unreleased]` section.
- Every skill starts at `1.0.0`.
- `plugin.json` stays as it is, and there are no releases.
- `workflow` is a capability. Knowledge skills declare `guide`.
- wens-dev-principles stable IDs are a separate item. Fixing external citations is out of scope.
- Each skill with `update` carries its own update procedure.
- The rollout is two batches.

## Capability map

| Skill | Baseline (C2, 1.0.0) | Added later |
|---|---|---|
| repo-guides | init audit guide | update (C3) |
| create-release-workflow | init debug | audit update (C4) |
| publishing-platform-stores | init | audit update (C5) |
| ui-design | init workflow guide | update (C6) |
| git-workflow | init workflow | — |
| rust-crossplatform-app | guide | audit (C7) |
| tui-components | guide | audit (C7) |
| wens-dev-principles | guide | audit (C7) |
| vscode-dev-experience-pack | debug | — |
| slow-down | guide | — |
| repo-docs (frozen) | guide | — (metadata only, no content change) |

## Batch 1

Every commit adds a repo CHANGELOG entry, updates the affected docs, and leaves the checker
green.

- **C1 — docs.**
  - Write ADR 0009.
  - Update `skill-anatomy.md` and the glossary.
  - Add this plan.
  - Add BACKLOG rows for batch 2 and for the out-of-scope items.
- **C2 — checker and baseline.**
  - `check_structure.py` parses `metadata` and checks:
    - semver format;
    - the capability set and rules;
    - the Capabilities table;
    - that the skill changelog head equals the version;
    - that a migration exists for each MAJOR ≥ 2;
    - the source marker format;
    - that `update` implies at least one marker.
  - All 11 skills get `metadata` at 1.0.0, a Capabilities table, and a `CHANGELOG.md`.
  - The README skill list shows each skill's capabilities.
- **C3 — repo-guides 1.1.0.**
  - Add §Update to `procedures.md`.
  - Stamp `@` on markers when writing.
  - Change the `Guide:` line to semver.
  - Rewrite §Citation and versioning for semver.
  - Set `argument-hint: [init|audit|update]`.
  - Make the checker's `--guide-repo` read the semver `Guide:` line.

## Batch 2 (BACKLOG T12)

- **C4 — create-release-workflow:** add a header marker to the generated `release.yml`, plus
  §Audit and §Update.
- **C5 — publishing-platform-stores:** add a marker to each store's job, plus §Audit and
  §Update.
- **C6 — ui-design:** add markers to the scaffold files, plus §Update.
- **C7 — rust-crossplatform-app, tui-components, wens-dev-principles:** add §Audit to each.

## Verification

- **Every commit:**
  - `uv run --python 3.14 python3 scripts/check_structure.py` is green.
  - The negative cases fail: bad semver, unknown capability, `update` without `init`, table
    mismatch, and changelog mismatch.
- **C2:**
  - agm's `skill_preload_chars` count is unaffected by `metadata`.
  - The skills are still listed in a fresh Claude Code session and a fresh omp session.
- **C3:** a scratch target repo in old format is brought current by following §Update. Hunks
  are offered, markers are restamped, and `--guide-repo` is green.
