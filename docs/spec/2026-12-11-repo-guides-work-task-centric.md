# repo-guides 5.0.0: task-centric `work` profile
Status: Draft

## Goal

The `work` base tracks work the way `ops` does: tasks are the core, and a project is a page of
context that tasks refer to. A project's files may sit in several places, and the base only lists
them; it never writes its records into a work folder, and no pointer files are placed there. New
projects can start inside the base and graduate to their real work folder once that folder exists.

T31. Source: the owner's first Windows run of the 4.4.0 `work` profile (audit
`docs/audit/2026-12-11-repo-guides-work-windows-field-report.md`) and the owner's answers of
2026-12-11.

## Non-goals

- Running repo-guides inside a graduated project's folder: a graduated project stays in the
  base, unlike a nest project that fledges (procedures §Fledge) (owner, 2026-12-11).
- Scanning the disk for project files: the base lists only paths the owner names (unchanged from
  4.3.0).
- Changes to `dev`, `ops`, `nest`, or core rules.
- The parked phase 3 skills (`local-resources`, `office-automation`, `outlook-ops`).

## Why the 4.x shape fails

- `projects/<id>/README.md` holds one `Location:`, but a real project's files are spread across a
  shared drive, a OneDrive folder, a mail folder, and a Teams channel.
- The pointer file (`AGENTS.md` importing the base) writes into the work folder. That folder is
  often shared or synced, which exposes the base path and puts agent files where colleagues see
  them. The `@` import with Windows paths is still unproven (work.md `## Open`).
- Each project keeps its own backlog and log, so the owner's work across projects has no single
  queue; `NOW.md` then has to link rows spread across many backlogs.

## Terms

Proposed glossary changes (`docs/reference/glossary.md`).

- **Project page** (new): `docs/reference/projects/<id>.md`, the living page for one project:
  type, status, goal, stakeholders, the file locations the owner named, current state, and a list
  of its decisions linking the task records that made them.
- **Task record** (new): `docs/plan/YYYY-MM-DD-kebab.md` in `work`, for work that spans sessions
  or has a deliverable: evaluation, steps, execution log, with an ops-style `Status:`.
- **Incubating project** (new): a project with no work folder yet, kept in `projects/<id>/`
  until it graduates.
- **Graduate** (new): moving an incubating project's files to its real work folder, its
  `README.md` becoming the project page (procedures §Graduate).
- **External project**, **Pointer file**, **Adopt** (retired): kept as entries marked retired in
  5.0.0, for old records that use them.
- **Linked repo** (kept, narrowed): a file location on a project page that is itself a guide
  repo; its progress stays in that repo, and the base's tasks only link it.

## Decisions

Owner, 2026-12-11.

| # | Question | Answer |
|---|---|---|
| D1 | Where project context lives | `docs/reference/projects/<id>.md`: goal, stakeholders, several file locations, current state |
| D2 | What a task is | Small work is a BACKLOG row. Work that spans sessions or has a deliverable gets a task record `docs/plan/YYYY-MM-DD-kebab.md` (evaluation, steps, execution log; ops-style Status) |
| D3 | Events outside any task | `docs/log/YYYY-MM-DD-kebab.md` |
| D4 | Where project decisions go | Written in the task record that made them, and listed on the project page |
| D5 | New projects without a work folder | Incubate in `projects/<id>/`; §Graduate moves the files to the work folder on approval, turns the README into the project page, and sends the incubator folder to the trash. A graduated project does not run repo-guides |
| D6 | How many backlogs | One `docs/plan/BACKLOG.md` with a Project column, plus optional `docs/plan/<ROLL-UP>.md` |
| D7 | Version | MAJOR 5.0.0 with `migrations/v4-to-v5.md`. wensdev ADR 0020 supersedes ADR 0018 decision 2. `work.project-index` and `work.ask-location` are retired; their replacements get new IDs. Pointer files and §Adopt are removed |
| D8 | Migration depth | The only existing base holds just the skeleton, so the migration can be short |

## Layout (`profiles/work.md`)

| Path | Class | Holds | Change |
|---|---|---|---|
| `NOW.md` | Living tracker | This week's focus (≤ 10 rows linking BACKLOG rows), `Week of`, deadlines ahead, `## Recurring` | Links one BACKLOG |
| `service-inbox/` | Capture queue | As in 4.x | — |
| `docs/plan/BACKLOG.md` | Living tracker | Open, Awaiting external, Watching, Done; a `Project` column (`base` for work on the base itself) | New home of all tasks |
| `docs/plan/YYYY-MM-DD-kebab.md` | Working record | Task record: `Project:`, `Status:`, `## Evaluation`, `## Steps`, `## Decisions`, `## Execution log` | New |
| `docs/plan/<ROLL-UP>.md` | Living tracker | Optional undated roll-up linking BACKLOG rows and records (e.g. one per project or per quarter) | New, as in ops |
| `docs/log/YYYY-MM-DD-kebab.md` | Event log | An event outside any task: meeting, mail decision, a deliverable sent outside a task, a project-close retrospective; `Project:` line | Moved from `projects/<id>/log/` |
| `docs/reference/projects/README.md` | Living canonical | Index: id, title, type, status, incubating or not | Replaces `projects/README.md` |
| `docs/reference/projects/<id>.md` | Living canonical | Project page (template `project-page`) | Replaces `projects/<id>/README.md` |
| `projects/<id>/README.md` | Living canonical | Incubating project only: the project page draft, same template | Narrowed |
| `projects/<id>/files/` | Outside git | Incubating project only: its working files | Narrowed |
| playbooks, resources, `security.md`, `docs/note/<domain>/` | Living canonical | As in 4.x | — |

Removed: `projects/<id>/BACKLOG.md`, `projects/<id>/log/`, `projects/<id>/decisions/`, pointer
files in work folders.

Status values of a task record (ops-style): `Draft` → `In progress` (the first step runs) →
`Done` or `Dropped`, frozen after. The execution log names date, what was done, and where the
output went (file location and version); a deliverable sent names its version and hash, as the
4.x log did.

## Project page (template `project-page` v1, replaces `project-readme`)

```markdown
<!-- repo-guides template project-page v1 -->
# <Project title>

Type: <playbook, e.g. research-report>
Status: Incubating | Active | Closed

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

`## Files` rows hold real absolute paths (with an environment-variable form where it helps),
mail folders, chat channels, or `projects/<id>/files/` while incubating. Notes name sharing or
sync on that location. Open tasks are not listed here: they are the BACKLOG rows whose Project
is this id (`docs.one-home`).

## Conduct

Retired (IDs never reused):

- `work.project-index`: replaced by `work.task-home`.
- `work.ask-location`: replaced by `work.file-refs`.

New and changed:

| ID | Grade | Rule | Leaves |
|---|---|---|---|
| `work.task-home` | SHOULD | All work is a BACKLOG row naming its project; work that spans sessions or has a deliverable gets a task record. Progress, decisions, and logs are written in the base, never in a work folder | Living tracker, Working record |
| `work.file-refs` | SHOULD | A project page lists each file location the owner names; the agent never scans for them. Nothing is written in a work folder except the files a task produces there; a new work folder is created only on approval | Living canonical |
| `work.mail-summary` (changed) | SHOULD | "attachments go to the project's files location" → "to a location the project page lists, or `projects/<id>/files/` while incubating" | Event log |
| `work.retrospective` (changed) | SHOULD | A project closes with a retrospective log in `docs/log/`; its lessons edit the playbook step and the domain note | Event log, Living canonical |

The five MUST rules do not change, so `AGENTS.md` pins stay the same.

## Procedures

- **§New project** (rewritten): ask the type (a playbook) and whether a work folder exists.
  - With one, create `docs/reference/projects/<id>.md` with the folders the owner names in
    `## Files`.
  - Without one, create `projects/<id>/README.md` (same template, `Status: Incubating`) and
    `projects/<id>/files/`.
  - Either way, add the index row and a first BACKLOG row.
- **§Graduate** (new, `work` only): runs when the owner names the work folder.
  1. List what moves (`projects/<id>/files/` content) and where to, and wait for approval
     (`work.file-refs`; the destination may be shared or synced, so name that).
  2. Move the files and check the copy, as `work.operate-on-copy` asks.
  3. Move `README.md` to `docs/reference/projects/<id>.md`, set `Status: Active`, and replace
     the `files/` row in `## Files` with the work folder.
  4. Move `projects/<id>/` to the OS trash (`conduct.no-destroy`); update the index row.
  5. Write nothing in the work folder except the moved files: no `AGENTS.md`, `CONTEXT.md`, or
     pointer; repo-guides is not run there.
  6. Log the graduation in `docs/log/` (source, destination, file count).
  - Checklist: every file is at its destination or the owner dropped it; no record is left in
    `projects/<id>/`; the work folder holds no agent files.
- **§Adopt**: removed. An existing project is recorded through §New project with its folders
  listed in `## Files`.
- **§Initialize** steps 5–6 and the location check in §Documentation audit: the monthly check
  becomes "every path in a project page's `## Files` still exists (where this host can reach
  it)", reported, never fixed silently.

## Artifacts

- `profiles/work.md`: Applies when, Layout, Conduct, Cadences (file-reference check), Decision
  scope (project choices → task record `## Decisions`, listed on the project page), Mistakes
  (drop the pointer line; add "a record written in a work folder"), Open (drop the `@` import
  and fledging points; add the graduation questions below).
- `templates.md`: `project-page` v1 replaces `project-readme` v1; `pointer` removed; a
  `task-record` template if the ops plan shape is not enough (Open Q2).
- `skeleton.py` `work_files`: `docs/plan/BACKLOG.md` with the Project column,
  `docs/reference/projects/README.md`, `docs/log/`, `projects/README.md` explaining incubation;
  `.gitignore` `projects/*/files/`.
- `procedures.md`: as above.
- `SKILL.md`: version 5.0.0; descriptions of the work profile.
- `CHANGELOG.md`: `## [5.0.0]`, MAJOR.
- `migrations/v4-to-v5.md`: for a skeleton-only base, run §Update; move `projects/README.md`
  to `docs/reference/projects/README.md`; any `projects/<id>/` with records is split into a
  project page, BACKLOG rows, task records, and logs; delete no pointer file without the owner
  naming it (it is reported for the owner to remove).
- wensdev: ADR 0020 (supersedes ADR 0018 decision 2); glossary changes above; `check_structure.py
  --guide-repo` drops the `Location:` check and checks that each project page has `Type:` and
  `Status:` lines.

## Acceptance

- `skeleton.py --profile work` on an empty folder lays down the 5.0.0 layout; a second run
  creates nothing; `check_structure.py --guide-repo` passes on it.
- `check_structure.py` passes; the two retired IDs are absent from the rule tables and listed as
  retired.
- No live reference text under `skills/repo-guides/` mentions pointer files, §Adopt,
  `work.project-index`, or `work.ask-location`, except the changelog, the migrations, and the
  retired list.
- A dry run on a temp base: §New project with and without a work folder, then §Graduate,
  leaves the files in the destination, the page under `docs/reference/projects/`, and
  `projects/<id>/` in the trash.

## Open

To settle before the plan:

- Q1. Project page status values: `Incubating | Active | Closed`, or reuse a core Status set?
- Q2. Task record: reuse the ops plan shape as written in profiles/ops.md, or add a
  `task-record` template?
- Q3. Linked repo: keep it as a `## Files` row (a guide repo whose progress stays there), or
  drop the term too?
- Q4. Where `## Recurring` lives: stay in `NOW.md`, or move to BACKLOG as in ops?
- Q5. `check_structure.py --guide-repo`: is a `Type:`/`Status:` check on project pages enough,
  given that `## Files` paths belong to another host and cannot be checked here?
