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
| `service-inbox/` | Capture queue | Optional, at the repo root (`docs.service-inbox`): messages from services or other repos, and short-lived ones git cannot hold; gitignored except `README.md` where VCS is git |

## Conduct

| ID | Grade | Rule | Leaves | Tightens |
|---|---|---|---|---|
| `dev.plan-before-code` | MUST | Before writing code, present the plan (files, approach, checks) and wait for approval, unless a pace the owner set lifts the wait (`conduct.pace`) | Working record | `conduct.approve-change` |
| `dev.bugfix-report` | MUST | A bug fix starts with diagnosis and a report (symptom, layer, hypothesis, evidence, planned fix, verification); the report ends the turn, with no further investigation or code, and waits for approval; no fix is exempt, however obvious or small; only the pace `run` lifts the wait, and the report is then written down before the fix (`conduct.pace`) | Working record | `conduct.approve-change` |
| `dev.minimal-change` | SHOULD | Touch only what the request needs: no unasked feature, abstraction, refactor, or reformatting; unrelated dead code is mentioned, not deleted | none | — |
| `dev.sync-first` | SHOULD | Before starting, check `git status` and fetch; the branch is not behind its remote | none | — |
| `dev.diff-review` | SHOULD | Before calling a task done, its author reviews the diff against the spec or approved plan; a large or high-risk diff also goes to a separate reviewer agent when one is available | none | — |
| `dev.engineering` | SHOULD | Follow `wens-dev-principles` for UI, CLI, debugging, performance, and multi-agent work | none | — |
| `dev.remote` | SHOULD | The repo has a remote it pushes to; pushing still waits for approval, unless the instruction file lists it or the owner named it with the pace (`conduct.approve-change`) | none | — |

## Cadences

- tmp sweep: after each release is cut; a repo that cuts no releases sweeps at its first
  session of each month.
- Changelog archiving: on the first release of a new major series; a repo that cuts no releases
  moves days older than 90 days at its tmp sweep (`docs.changelog-window`).

## Decision scope

- **Never an ADR:** build commands, CI step order, lint settings, dev-tool choice, a workaround.
- **ADR:** stack and core dependencies once code builds on them, persisted formats, public APIs
  and CLI contracts, security boundaries, the doc system. In exploration, a choice expected to
  change is a `reference/` line or a Watching row instead.

## Changelog & commits

Released sections are `## [vX.Y.Z] - YYYY-MM-DD`; commit prefixes follow Conventional Commits.
Never archive the series the next tag belongs to: release CI greps the root file.
