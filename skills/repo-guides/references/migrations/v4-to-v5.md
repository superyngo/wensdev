# Migrating from 4.x to 5.0.0

5.0.0 makes the `work` profile task-centric (wensdev ADR 0020): one BACKLOG holds all tasks, a
project is a page under `docs/reference/projects/`, and nothing is written in a work folder.
`work.project-index` and `work.ask-location` retire into `work.task-home` and `work.file-refs`
(both SHOULD, so no pin changes). Other profiles change nothing but the version.

## Every profile

1. `CONTEXT.md` gets `Guide: repo-guides 5.0.0`; restamp each template marker's `@<version>`.

## work

2. For each row of the 4.x `projects/README.md` with no `projects/<id>/` folder (a linked repo),
   create `docs/reference/projects/<id>.md` from the `project-page` template with its `Location`
   as one `## Files` row (Notes: linked repo), before that column is dropped.
3. Move `projects/README.md` to `docs/reference/projects/README.md`, as the index
   `| Id | Title | Type | Status |`; write the new `projects/README.md` (incubation only, shape in
   `skeleton.py` `work_files`). Add `docs/log/README.md` and a `Project` column after `ID`/`Item`
   in every table of `docs/plan/BACKLOG.md`.
4. For each `projects/<id>/` (a skeleton-only base has none, so skip to step 6):
   - `README.md` becomes `docs/reference/projects/<id>.md` from the `project-page` template:
     drop `Location:`, list that location (and every other one the owner names) in `## Files`,
     `Status: Active` (or `Closed`; `Incubating` if it stays in `projects/<id>/` with its
     `files/`).
   - `BACKLOG.md` rows move to `docs/plan/BACKLOG.md` with this Project id.
   - `log/` entries move to `docs/log/`, each gaining a `Project:` line.
   - Each `decisions/` file moves to `docs/log/` (gaining a `Project:` line) and gets a row in the
     page's `## Decisions` linking it.
   - Only once nothing is left in it, the emptied folder goes to the OS trash (`conduct.no-destroy`).
5. Pointer files (`AGENTS.md` and `CLAUDE.md` written by the 4.x §Adopt in a work folder): list
   each with its path and report it for the owner to remove. The agent never removes them itself.
6. An `Overrides:` line naming `work.project-index` or `work.ask-location` now names
   `work.task-home` or `work.file-refs`.

## Check

`uv run --no-python-downloads scripts/check_structure.py --guide-repo <repo>` in the skills repo:
OK, every project page has `Type:` and `Status:`. Changelog entry and one commit.
