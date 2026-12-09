# Migrating from 2.x to 3.0.0

3.0.0 raises the task-close rule to MUST, merges the profile service-inbox rules into core, and
tightens the `dev` bug-fix gate. A 2.x repo fails `--guide-repo` until these steps are done.

## Every profile

1. Instruction file (`AGENTS.md`), `## Pinned MUST rules`: add
   - `` `conduct.task-commit` `` — each task ends with its changelog entry, docs, and one commit before the next.
   - `` `conduct.service-inbox` `` — if the repo has or reads a service inbox, triage it at session start, before other work.
2. Remove the pins of retired IDs (SKILL.md §Retired): `ops.service-inbox`, `nest.service-inbox`,
   `dev.bugfix-gate`; an `Overrides:` line naming `conduct.task-close` now names
   `conduct.task-commit`.
3. Reword the pins of `conduct.align-first`, `conduct.approve-change`, and `conduct.no-destroy`
   as in the instruction template (optional: the IDs are unchanged).
4. A repo with `AGENTS.md` and no `CLAUDE.md` adds `CLAUDE.md` as the single line `@AGENTS.md`.
5. A repo rule that restates a new SHOULD (`conduct.owner-word`) cites the ID instead.
6. Restamp the instruction file's marker `instructions v4 @3.0.0`; `CONTEXT.md` gets
   `Guide: repo-guides 3.0.0`.

## dev

7. Replace the pin `` `dev.bugfix-gate` `` with `` `dev.bugfix-report` `` — a bug-fix report ends
   the turn and waits for approval; no fix is exempt.

## Check

`uv run --python 3.14 python3 scripts/check_structure.py --guide-repo <repo>` in the skills
repo: no `not pinned`, no `cites unknown rule`. Changelog entry and one commit.
