# 0020 — The `work` profile is task-centric

Date: 2026-12-11

## Context

The first Windows run of the 4.4.0 `work` profile (audit
`docs/audit/2026-12-11-repo-guides-work-windows-field-report.md`) showed that a project's files sit
in several places (shared drive, OneDrive, mail folders, chat channels), not one `Location:`; that
a pointer file writes into folders that are often shared or synced; and that per-project backlogs
leave the owner's work across projects without one queue. Spec
`docs/spec/2026-12-11-repo-guides-work-task-centric.md` (T31), owner decisions D1–D8 and Q1–Q5.

## Decision

Supersedes 0018 decision 2's project shape; its one-base, linked-repo, and five-MUST parts stand.

1. **Tasks are the core.** One `docs/plan/BACKLOG.md` with a `Project` column; work that spans
   sessions or has a deliverable gets a task record `docs/plan/YYYY-MM-DD-kebab.md`; events outside
   any task go to `docs/log/`. Project decisions are written in the task record and listed on the
   project page.
2. **A project is a page** `docs/reference/projects/<id>.md` listing every file location the owner
   names. The base writes no record and no agent file in a work folder; pointer files and §Adopt
   are removed.
3. **New projects incubate** in `projects/<id>/` and graduate to their work folder on approval
   (procedures §Graduate). A graduated project does not run repo-guides, unlike a nest project that
   fledges.
4. **repo-guides 5.0.0 (MAJOR)** with `migrations/v4-to-v5.md`: `work.project-index` →
   `work.task-home`, `work.ask-location` → `work.file-refs`.

## Alternatives rejected

- **Keep `projects/<id>/` with several `Location:` lines.** It keeps one backlog per project, the
  problem the owner raised.
- **Keep pointer files, opt-in.** They still expose the base path in shared folders, and the `@`
  import with Windows paths stays unproven.

## Consequences

- The one real `work` base holds only the skeleton, so its migration is short.
- `check_structure.py --guide-repo` checks project pages for `Type:` and `Status:` instead of
  `Location:`; `## Files` paths belong to another host and are checked only by the monthly
  file-reference check there.
