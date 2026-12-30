<!-- repo-guides template instructions v10 @5.13.0 -->
# AGENTS — wensdev

Start at [CONTEXT.md](CONTEXT.md). Guide: repo-guides 5.13.0, Profile: dev.
Follow the conduct of that profile (`repo-guides` skill, references/profiles/dev.md).
User-level instructions win a contradiction with this file, except for `conduct.no-destroy`,
`conduct.no-secrets`, `conduct.backup-outside-git`, `ops.remote-gate`,
`work.send-gate`, `work.data-boundary`, `work.classify-first`, `work.approved-software`, and `work.endpoint-safe`: there the stricter applies.

## Pinned MUST rules

- `conduct.record-now` — write findings, decisions, follow-ups to their file in the same turn.
- `conduct.align-done` — state facts, unknowns, what done looks like and how it is checked; confirm understanding before execution (pure questions exempt; the pace `direct` skips it, `run` asks it once at the start).
- `conduct.approve-change` — every change waits for explicit approval, except records `conduct.record-now` requires, kinds listed under `## Authorized without asking`, and in-repo changes git undoes under a current pace the owner set (`conduct.pace`; none with `VCS: none`; never a deletion, a secret, a tag, or a release); an approved plan covers only its listed steps.
- `conduct.scratch-not-evidence` — committed docs never cite gitignored scratch (with `VCS: none`, no doc outside `docs/tmp/` cites `docs/tmp/`).
- `conduct.no-destroy` — no permanent deletion unless the owner names it; trash or archive.
- `conduct.verify-real` — claim done only after checking the real result, not an exit code.
- `conduct.no-secrets` — no secret written or printed; never guess one; ask the owner.
- `conduct.backup-outside-git` — back up anything git does not track before changing it.
- `conduct.task-commit` — each task ends with its changelog entry, docs, and one commit before the next (with `VCS: none`, the changelog entry and a task snapshot).
- `conduct.service-inbox` — if the repo has or reads a service inbox, triage it at session start, before other work.
- `dev.plan-before-code` — before writing code, present the plan (files, approach, checks) and wait for approval, unless a pace the owner set lifts the wait (`conduct.pace`).
- `dev.bugfix-report` — a bug fix starts with a diagnosis report that ends the turn and waits for approval; no fix is exempt; only the pace `run` lifts the wait, with the report written down first (`conduct.pace`).

## This repo

- Host or cross-repo facts this repo lacks: `~/.config/repo-guides/index.md`, if it exists (`docs.host-index`).
- Each skill under `skills/<name>/` travels as a self-contained unit with its own docs ([ADR 0001](docs/adr/0001-skills-carry-their-own-docs-payload.md)).
- A skill change bumps that skill's `metadata.version` and adds a line to its own `CHANGELOG.md` ([ADR 0009](docs/adr/0009-skills-carry-a-version-and-capabilities.md)).
- A `repo-guides` release edits this repo only; every other repo runs its own `update` from its own session (owner 2026-12-26).
- Skill rules never rest on how a skill is deployed or on user-level instructions ([ADR 0012](docs/adr/0012-skills-ignore-deployment-and-user-level-instructions.md)).
- `uv run --no-python-downloads scripts/check_structure.py` passes before each commit ([docs/reference/README.md](docs/reference/README.md)).

## Authorized without asking

- Sending work to the repo that owns it (`conduct.route-work`): the inbox line, or the backlog row and its commit there, never a push (owner 2026-12-29).
