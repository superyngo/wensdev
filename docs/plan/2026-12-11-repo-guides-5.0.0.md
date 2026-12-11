# Plan: repo-guides 5.0.0: task-centric `work` profile (T31)

Status: Shipped (2026-12-11)

Spec: [`../spec/2026-12-11-repo-guides-work-task-centric.md`](../spec/2026-12-11-repo-guides-work-task-centric.md)
(Approved 2026-12-11, open questions Q1–Q5 decided). Backlog row: T31. Target: `repo-guides`
4.5.0 → 5.0.0 (MAJOR: the `work` layout changes and two rule IDs retire).

## Scope

In, in this order:

1. **`references/profiles/work.md`**: Applies when; Layout table as in spec §Layout; the
   external project / linked repo paragraph becomes one paragraph on file references (a linked
   repo is a `## Files` row, Q3); Conduct: remove `work.project-index` and `work.ask-location`
   rows, add `work.task-home` and `work.file-refs`, reword `work.mail-summary` and
   `work.retrospective`; add a `Retired:` line naming the two old IDs and their replacements;
   Cadences: the location check becomes the file-reference check; Decision scope: project choices
   go to the task record's `## Decisions` and the project page; Mistakes: drop the pointer line,
   add "a record written in a work folder"; Open: drop the `@` import and fledging points, add
   "how graduation works with a shared or synced destination" as unproven.
2. **`references/templates.md`**: `project-page` v1 replaces `project-readme` v1 (Status
   `Incubating | Active | Closed`, Q1); new `task-record` v1 (`Project:`, `Status:`,
   `## Evaluation`, `## Steps`, `## Decisions`, `## Execution log`, Q2); the `pointer` template is
   removed; the Backlog template notes the `Project` column for `work`.
3. **`references/procedures.md`**: §New project rewritten; §Graduate added after it; §Adopt
   removed; §Initialize steps 5–6 and the `work` lines updated; §Documentation audit's location
   check becomes the file-reference check (reported, never fixed silently).
4. **`scripts/skeleton.py` `work_files`**: `docs/plan/BACKLOG.md` with the `Project` column,
   `docs/reference/projects/README.md`, `docs/log/README.md`, `projects/README.md` explaining
   incubation; `.gitignore` gains `projects/*/files/`. `NOW.md` keeps `## Recurring` (Q4).
5. **`references/migrations/v4-to-v5.md`**: for a `work` base: run §Update; move
   `projects/README.md` to `docs/reference/projects/README.md`; split each `projects/<id>/` that
   holds records into a project page, BACKLOG rows, task records, and logs; report pointer files
   for the owner to remove (never removed by the agent). Other profiles: version bump only.
6. **`SKILL.md`**: `metadata.version` 5.0.0, any text describing the work profile, pointer, or
   Adopt; **`CHANGELOG.md`** `## [5.0.0]` with `### Artifacts` (template markers changed).
7. **wensdev `scripts/check_structure.py --guide-repo`**: drop the `Location:` check; for
   `Profile: work`, each `docs/reference/projects/*.md` other than `README.md`, and each
   `projects/*/README.md`, has a `Type:` line and a `Status:` of `Incubating`, `Active`, or
   `Closed` (Q5). Check the retired-ID list if the script reads one.
8. **wensdev ADR 0020** (supersedes ADR 0018 decision 2) and its `docs/adr/README.md` row.
9. **wensdev `docs/reference/glossary.md`**: add Project page, Task record, Incubating project,
   Graduate; mark External project, Pointer file, Adopt retired (5.0.0); narrow Linked repo and
   Base.
10. **wensdev records**: root `CHANGELOG.md`; BACKLOG T31 to Done; spec and plan status lines and
    README rows; `docs/plan/README.md` row.

Out:

- wensdev's own `Guide:` stays at 4.4.0 → its `update` (to 5.0.0, version bump only for `dev`)
  is a separate task the owner approves after this ships.
- The one real `work` base on the company machine: it runs `migrations/v4-to-v5.md` there; this
  plan only writes the migration.
- Other guide repos: `--guide-repo` reports them behind a MAJOR; each migrates at its own
  `update`.

## Commits

One commit for steps 1–10 (`conduct.task-commit`):
`feat(repo-guides)!: 5.0.0 task-centric work profile (T31)`.

## Checks

- `uv run --no-python-downloads scripts/check_structure.py` → OK; rule count 87 → 87 (two
  retired, two added); `work.project-index` and `work.ask-location` absent from rule tables.
- `rg -n "pointer|Adopt|project-index|ask-location|Location:" skills/repo-guides` hits only the
  changelog, the migrations, and the retired line.
- `skeleton.py --profile work --vcs git` on an empty temp folder: the 5.0.0 paths exist,
  `.gitignore` has `projects/*/files/`, `NOW.md` has `## Recurring`; a second run creates 0;
  `--guide-repo` OK. `--profile dev` and `ops` unchanged apart from the version markers.
- `--guide-repo` negative case: a project page without `Status:` fails with a message naming the
  file.
- Dry run on that temp base, following the new procedures by hand: §New project with a work
  folder (page under `docs/reference/projects/`), without one (incubator), then §Graduate of the
  incubator into another temp folder: files at the destination, page moved, `projects/<id>/` in
  the trash, nothing agent-written in the destination.
- A reviewer agent on the diff before the commit.

## Results

Shipped 2026-12-11 as one commit.

- `check_structure.py` OK, rules 87; the two retired IDs only in SKILL.md §Retired.
- `skeleton.py` into fresh temp folders: `work` created 27 files (`docs/log/`,
  `docs/reference/projects/README.md`, incubation `projects/README.md`, BACKLOG `Project` column in
  all five tables, `.gitignore` `projects/*/files/`, `NOW.md` `## Recurring`), `dev` and `ops` 17
  each; `--guide-repo` OK on all three; a second `work` run created 0.
- Dry run on the temp `work` base: a page with a work folder and an incubator both pass
  `--guide-repo`; a page without `Status:` fails naming the file; §Graduate copied the files
  (hashes equal), moved the page to `docs/reference/projects/`, and moved `projects/<id>/` aside
  (a temp trash folder stood in for the OS trash); the destination holds only the moved file.
- Reviewer agent: no blocking bug. Fixed before the commit: the migration now keeps 4.x linked repos
  (index rows without a folder) as project pages, and moves `decisions/` files to `docs/log/`
  before the folder is trashed; the task record puts `Status:` on line 2 and uses the core values
  `Shipped (YYYY-MM-DD)` / `Abandoned` instead of the spec's `Done` / `Dropped`.
- Follow-ups: wensdev's own `update` to 5.0.0 (owner approval); the company `work` base runs
  `migrations/v4-to-v5.md` there.
