# Templates

Copy these; the strings are exact. Keep each marker line and stamp it with this skill's
`metadata.version` (`<!-- repo-guides template context v5 @5.9.0 -->`); `<version>` below is the
same value. The stamp is the baseline `update` starts from.

## Root `CONTEXT.md`

```markdown
<!-- repo-guides template context v5 -->
# CONTEXT

Entry point for all documentation. Root files (`README.md`, `CHANGELOG.md`, `LICENSE`) stay at
the root; everything else lives under `docs/` or the profile's layout.

Guide: repo-guides <version>
Profile: dev
VCS: git
Backup: <destination and method, or none — reason; only when the repo has no remote>

| Folder | Holds | Canonical? | Lifecycle |
|---|---|---|---|
| [`docs/reference/`](docs/reference/README.md) | Current state: glossary, per-subsystem contracts | Yes | Living canonical |
| [`docs/adr/`](docs/adr/README.md) | Decisions expensive to reverse | No, historical | Decision |
| [`docs/spec/`](docs/spec/README.md) | Designs before implementation | No, historical | Working record |
| [`docs/plan/`](docs/plan/README.md) | Plans derived from a spec | No, historical | Working record |
| [`docs/plan/BACKLOG.md`](docs/plan/BACKLOG.md) | The one tracker of open work | No, live state | Living tracker |
| [`docs/debug/`](docs/debug/README.md) | Investigations with repro material | No, historical | Working record |
| [`docs/audit/`](docs/audit/README.md) | Sweeps and verification runs | No, historical | Working record |
| [`docs/note/`](docs/note/README.md) | Topic knowledge true beyond this repo | Yes, for what it states | Living canonical |
| [`docs/memo/`](docs/memo/README.md) | The human's notes | No | Human-owned |
| `docs/tmp/` | Scratch; `<agent>-scratch/` gitignored (git); `snapshots/` task snapshots | No | Scratch |

## Skills

Read the matching skill's `SKILL.md` when what the owner says matches a row.

### Repo skills

| Skill | Owner says (examples) | Runs on its own when |
|---|---|---|

### Development skills

| Skill | Checked against | Date | Covers here |
|---|---|---|---|

### Installed skills

| Skill | Source (repo, path, pinned ref) | Installed | License | Requires |
|---|---|---|---|---|

## Reading order

1. [`docs/reference/glossary.md`](docs/reference/glossary.md)
2. [`docs/reference/README.md`](docs/reference/README.md)
3. [`docs/adr/README.md`](docs/adr/README.md)
4. `CHANGELOG.md`: the three most recent `### YYYY-MM-DD` days, then
   [`docs/plan/BACKLOG.md`](docs/plan/BACKLOG.md) above `## Done`
```

Under a profile that maps the layout, replace the working-record rows with the profile's
Layout rows. `VCS:` comes from the survey (`docs.vcs`). Drop the `Backup:` line when the repo has
a remote (`docs.backup-destination`); `skeleton.py` leaves it to §Initialize Backup. A skill row links `.agents/skills/<name>/SKILL.md`
(`docs.repo-skills`, `docs.skill-source`). A Development skills row names a skill the agent already has and
may link longer guidance in `docs/reference/` (`docs.skill-baseline`).

## Workstation (`docs/reference/workstation.md`)

```markdown
<!-- repo-guides template workstation v2 -->
# Workstation

What each host offers, from procedures §Survey (`docs.workstation`), after any install the owner made
then. Paths use environment variables. Re-survey a section when a tool it lists turns out wrong. A
tool the owner turned down reads `declined YYYY-MM-DD` in the last column, beside its fallback.
A row the host's survey has no command for is left out.

## <host label> — surveyed YYYY-MM-DD

| Item | Found | Version | Path | Fallback or note |
|---|---|---|---|---|
| OS | | | | |
| Shell | | | | |
| git | | | | |
| python | | | | |
| uv | | | | |
| node / bun / deno | | | | |
| Script hosts | | | | |
| rg / fd / jq / yq | | | | |
| sed | | | | |
| gh (`dev`) | | | | |
| pandoc / pdftoppm / LibreOffice (`work`) | | | | |
| Package sources | | | | |
| Office | | | | |
| Mail client | | | | |
| Browsers (bookmark stores) | | | | |
| Sync folders | | | | Documents synced? |
```

## Host index (`~/.config/repo-guides/index.md`)

```markdown
<!-- repo-guides template host-index v1 -->
# Host index

Which file on this host owns each kind of fact (`repo-guides` `docs.host-index`). A row names the
owner itself, never another index. Outside every repo: back up before editing.

| Need | Owner file |
|---|---|
| This host: tools and versions | <repo path>/docs/reference/workstation.md |
```

Paths may start with `~`. A row is added only for a fact a second repo needs.

## Project page (`work`: `docs/reference/projects/<id>.md`, or `projects/<id>/README.md` while incubating)

```markdown
<!-- repo-guides template project-page v1 -->
# <Project title>

Type: <playbook, e.g. research-report>
Status: Active

## Goal

## Stakeholders

| Role | Interest |
|---|---|

## Files

| What | Where | Notes |
|---|---|---|

## Current state

## Decisions

| Date | Decision | Record |
|---|---|---|
```

`Status:` is `Incubating`, `Active`, or `Closed`. `## Files` holds each location the owner names
(`work.file-refs`): a real absolute path (with its environment-variable form where it helps), a
mail folder, a chat channel, a linked repo, or `projects/<id>/files/` while incubating; Notes say
whether it is shared or synced. Open tasks are not listed here: they are the BACKLOG rows whose
Project is this id (`docs.one-home`). `## Decisions` links the task record that made each one.

## Task record (`work`: `docs/plan/YYYY-MM-DD-kebab.md`)

```markdown
<!-- repo-guides template task-record v2 -->
# <Task title>
Status: Draft
Summary: <one sentence: the goal; rewritten to the outcome when it lands>

Project: <id, or base>

## Evaluation

What is asked, by whom, by when; options and the chosen approach.

## Steps

1. <step>

## Decisions

| Date | Decision | Why |
|---|---|---|

## Execution log

| Date | Done | Output (location, version) |
|---|---|---|
```

`Status:` (line 2, §Status line) goes `Draft` → `In progress` (the first step runs) →
`Shipped (YYYY-MM-DD)` or `Abandoned`, frozen after
(`work.task-home`). A deliverable sent names its version and hash in the execution log.

## Playbook (`work`: `docs/reference/playbooks/<type>.md`)

```markdown
<!-- repo-guides template playbook v1 -->
# Playbook: <type>

When a project of this type runs. Lessons from retrospectives edit the stage they belong to
(`work.retrospective`); no client names or figures (`work.portable-knowledge`).

## Stages

1. <stage>

## Checklist

## Deliverables

## Pitfalls

## Domain notes
```

Seed stages, filled into `## Stages` at init and refined by real projects:

| Type | Stages |
|---|---|
| `research-report` | Question and scope; Sources; Analysis; Draft; Review; Deliver |
| `event-plan` | Goal and audience; Budget and venue; Program and speakers; Invitations; Run of show; Follow-up |
| `product-design` | Problem and users; Requirements; Concepts; Prototype and review; Specification; Handoff |

## Security summary (`work`: `docs/reference/security.md`)

```markdown
<!-- repo-guides template security v1 -->
# Security

Company policy as it binds this base. Each line links its source; the owner fills this at init,
before any install (`work.approved-software`).

## Sources

## Data classes and labels

| Label | May go to | Never to |
|---|---|---|

## Approved tools

## Approved services

## Approved remotes

## Standing deletions

none
```

## Agent instruction file (`AGENTS.md`)

```markdown
<!-- repo-guides template instructions v10 -->
# AGENTS

Start at [CONTEXT.md](CONTEXT.md). Guide: repo-guides <version>, Profile: ops.
Follow the conduct of that profile (`repo-guides` skill, references/profiles/ops.md).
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
- <every MUST row of the profile's Conduct table, same form>

## This repo

- Host or cross-repo facts this repo lacks: `~/.config/repo-guides/index.md`, if it exists (`docs.host-index`).
- <repo rule, one line, linking docs/reference/… or docs/adr/…>
- Overrides: docs.language — <reason>
```

Facts (hosts, owners, commands) are never restated here; link `docs/reference/`.

Two optional sections follow `## This repo`, each only once the owner has something for it, one line per item:

```markdown
## Working preferences

- Stop at the end of each plan section, so the owner can compact (owner YYYY-MM-DD).
- Pace: direct until YYYY-MM-DD (owner YYYY-MM-DD) — no mock-up, no confirmation and no wait for plan approval on in-repo changes git undoes; a bug fix still reports and waits; past the date, normal.

## Authorized without asking

- Pushing the current branch after a task's commit; never a force push, a tag push, or a release (owner YYYY-MM-DD).
- Deploying to the target the owner names for the task; none named, ask once (owner YYYY-MM-DD).
```

The lines are examples, never filled in for the owner (`docs.working-preferences`, `docs.authorization-list`). A pace
line says what it lifts, so an agent without this skill reads it right. For `run` it is:

```markdown
- Pace: run until YYYY-MM-DD (owner YYYY-MM-DD) — for <goal>: align once, then ask nothing about in-repo changes git undoes; choices take the option easiest to undo; anything else that needs approval waits; both are listed at the end; a bug in the way has its diagnosis written down, then is fixed; past the date or once done, normal.
```

`CLAUDE.md` is exactly one line, `@AGENTS.md` (`docs.instruction-file`). Claude Code and omp both
expand that import; both read a separate `CLAUDE.md` instead of `AGENTS.md` in the same folder, and
neither follows a markdown link. Claude Code also skips an `AGENTS.md`-only repo below any folder
holding a `CLAUDE.md`. Claude Code lists project skills only from `.claude/skills/`; repo-guides keeps repo and installed
skills in `.agents/skills/` and reaches every tool through the `CONTEXT.md` `## Skills` index
(`docs.repo-skills`, `docs.skill-source`). Tested per tool and
version: wensdev `docs/reference/instruction-file-loading.md`.

## Folder `README.md` (working-record folders)

```markdown
<!-- repo-guides template folder-readme v1 -->
# Specs

Design records written before implementation. Frozen once landed; current state lives in
[`../reference/`](../reference/README.md).

## In progress

- [2026-09-02-action-menu.md](2026-09-02-action-menu.md) — `Draft`

## Landed

| Date | Document | Status |
|---|---|---|
```

`plan/README.md` adds a line naming the living `BACKLOG.md` and its Done archive
`BACKLOG-done.md` (`docs.backlog-archive`). `adr/README.md` is a
`# | Decision | Status` table with `Proposed`, `Implemented (YYYY-MM-DD)`, `Superseded by NNNN`.
`memo/README.md` states: human-owned, not canonical, agents write only on request.
`note/README.md` is a `Note | Topic` table; every note ends with `## Cases`.
`scripts/README.md` is a `Tool | Purpose | Called by` table (`docs.tools`).

## Status line

Line 2 of every working record, right after the H1:

```markdown
# Centralized action menu
Status: Shipped (2026-08-30)
Summary: One menu component replaces the four per-screen menus; shortcuts unchanged.
```

Values: `Draft`, `Approved`, `In progress`, `Shipped (YYYY-MM-DD)` (spec, plan),
`Resolved (YYYY-MM-DD)` (debug, audit, backlog), `Superseded by <relative path>`, `Abandoned`.
No line means `In progress`.

`Summary:` follows it (`docs.summary-line`): one sentence, the goal while the record is unlanded,
rewritten to the outcome in the commit that lands it; then it freezes with the record. Records
that landed without one stay without one. Before opening records, scan a folder with
`rg '^(Status|Summary): ' docs/<folder>`.

## Glossary entry

```markdown
**Node**:
Any single element in the config tree.
_Avoid_: Entry, item.
```

`_Avoid_:` is mandatory (`_Avoid_: —` when empty); terms used inside a definition are bolded.

## Backlog

```markdown
<!-- repo-guides template backlog v1 -->
# Backlog
Status: In progress

## Open
| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|

## Pending verification
| Item | Closed by | Verifies when | Fallback |
|---|---|---|---|

## Awaiting external
| Item | Blocked on | Ready when |
|---|---|---|

## Watching
| Item | Why not now | Trigger | Re-read |
|---|---|---|---|

## Done
| ID | Finding | Closed by |
|---|---|---|
```

A profile may add a section for non-findings (ops `## Recurring`) and its own columns (nest;
`work` adds `Project` after `ID` in every table).
