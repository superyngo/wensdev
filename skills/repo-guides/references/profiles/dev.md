# Profile: dev

## Applies when

The repo ships software: there is code, a build, and releases or versions.

## Layout

| Folder | Class | Holds |
|---|---|---|
| `reference/` | Living canonical | Glossary and one contract per subsystem or surface |
| `spec/` | Working record | Design written before implementation |
| `plan/` | Working record | Task-by-task plans derived from a spec |
| `plan/BACKLOG.md` | Living tracker | The one open-work tracker |
| `debug/` | Working record | Investigation handoffs with repro scripts |
| `audit/` | Working record | Sweeps and verification runs |
| `note/` | Living canonical | Toolchain or platform behavior that keeps being rediscovered (optional) |

## Conduct

| ID | Grade | Rule | Leaves | Tightens |
|---|---|---|---|---|
| `dev.plan-before-code` | MUST | Before writing code, present the plan (files, approach, checks) and wait for approval | Working record | `conduct.approve-change` |
| `dev.bugfix-gate` | MUST | A bug fix starts with diagnosis and a report (symptom, layer, hypothesis, evidence, planned fix, verification), then waits for approval | Working record | `conduct.approve-change` |
| `dev.verify-real` | MUST | "Fixed" or "done" is claimed only after checking the built artifact or running app; green unit tests are not enough | Working record | — |
| `dev.engineering` | SHOULD | Follow `wens-dev-principles` for UI, CLI, debugging, performance, and multi-agent work | none | — |

## Cadences

- tmp sweep: after each release is cut.
- Changelog archiving: on the first release of a new major series.

## Decision scope

- **Never an ADR:** build commands, CI step order, lint settings, dev-tool choice, a workaround.
- **ADR:** stack and core dependencies once code builds on them, persisted formats, public APIs
  and CLI contracts, security boundaries, the doc system. In exploration, a choice expected to
  change is a `reference/` line or a Watching row instead.

## Changelog & commits

Released sections are `## [vX.Y.Z] - YYYY-MM-DD`; commit prefixes follow Conventional Commits.
Never archive the series the next tag belongs to: release CI greps the root file.
