# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted; Done keeps the 10 most recent rows and older ones move verbatim to
[BACKLOG-done.md](BACKLOG-done.md). Evidence is file + symbol, never a line number. `Verified`
is the date the row was last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T62 | 2026-12-26 | 2026-12-26 | P2 | `wens-dev-principles` has no rule for tests that reach real user files, copy times, undo after a save, where backups go, a database opened by several processes, or a late check of the output path | `references/files/principles.md`, `references/cli/principles.md`, `references/debug/principles.md` | M | 2.6.0 per plan [2026-12-26-inbox-triage.md](2026-12-26-inbox-triage.md) |
| T63 | 2026-12-26 | 2026-12-26 | P3 | `rust-crossplatform-app` does not cover driving Windows shells from another program; its Windows part loads for every platform | `references/platform-practices.md` §Windows | S | 1.3.0 per plan; `references/windows.md` holds the old and new text |
| T64 | 2026-12-26 | 2026-12-26 | P2 | The audit of `create-release-workflow` passes a manual publish that builds another commit than its tag | `references/audit-and-update.md` §Audit, the publish job item | S | 1.5.3 per plan; the item fails such a workflow |
| T65 | 2026-12-26 | 2026-12-26 | P3 | `git-workflow` does not check for parts of a change left out of a commit | `SKILL.md` §Commit | S | 1.3.2 per plan |

## Pending verification

| ID | Landed | Commit | Verify how | Acceptance |
|---|---|---|---|---|
| T60 | 2026-12-25 | The commit that adds this row | Pack a project's app with `pack-msix` v1 in its release workflow, then submit it to the Store with `publish-msstore` v4, first with `dry_run` | The build step passes on `windows-latest`; the app's window opens after install; the dry run signs in and submits nothing; the Store accepts the package |
| T53 | 2026-12-25 | The commit that adds this row | Run a generated `release` v5 by `workflow_dispatch`, then a tagged release, one project private | Every leg builds with read-only permissions; the publish job creates the release |
| T52 | 2026-12-25 | The commit that adds this row | Register both trusted publishers for a real extension, then run `publish-vscode` v3 through a `publish-gate` v2; run one artifact store workflow with a `run_id` of another run | Both stores show the new version with no publishing secret set; the artifact is found |
| T48 | 2026-12-23 | The commit that adds this row | Run a generated `release.yml` by `workflow_dispatch`; run `publish-chrome` v4 with `publish: false` on a real item | The dry run builds every target; the Chrome upload succeeds through API v2 |

## Awaiting external

| ID | Waiting on | Since | Next check | Acceptance |
|---|---|---|---|---|

## Watching

| Item | Why not now | Trigger | Re-read |
|---|---|---|---|
| `tui-components/references/ecosystem.md` versions | Checked 2026-10-12 against ratatui 0.30; latest stable is still 0.30.2 on 2026-12-09, 0.31 unreleased | ratatui 0.31 or 1.0 release | 2026-12-09 |
| T22 lab overlay stack: `wens-tui-kit` has no overlay stack; the lab keeps one `Option<Overlay>` slot (wens-tui-lab `src/app.rs` `App::overlay`, `Overlay`), split out of T2 | No overlay nests yet (contracts C3: a `Vec` only when nesting is real); owner 2026-12-10: TUI work is not being pushed now | An overlay opens over another (e.g. a menu item opening a confirm that Esc returns from); then the kit gains the stack, Esc peels one layer, focus returns to the opener | 2026-12-10 |

## Done

| ID | Finding | Closed by |
|---|---|---|
| T61 | The `publish-msstore` template takes `tag` but never compares it with the package, so a wrong `run_id` is published; it has no `dry_run`, which the skill asks for; the alias text mentions `uap11:Subsystem` but the example leaves it out | `publishing-platform-stores` 1.6.0, artifact `publish-msstore` v4, per plan [2026-12-25-msstore-publish-checks.md](2026-12-25-msstore-publish-checks.md); version check run 2026-12-25 on Windows 10 with a real package |
| T60 | No skill says how to build an MSIX package from a Tauri app; the Microsoft Store reference starts from a finished `.msix` | `publishing-platform-stores` 1.5.0, artifact `pack-msix` v1, per plan [2026-12-25-msix-packaging-reference.md](2026-12-25-msix-packaging-reference.md); verified 2026-12-25 on Windows 10: packed, installed, started, updated, alias run |
| T59 | `publishing-platform-stores` repeats its core pattern in §Common Mistakes, has no gate template, and pins actions by tag | `publishing-platform-stores` 1.4.0 and 1.4.1, artifact `publish-gate` v2 per plan [2026-12-25-slim-release-skills.md](2026-12-25-slim-release-skills.md); verified 2026-12-25: `check_structure.py` OK, `actionlint` on changed skeletons, independent comparison of old and new text; no real release or store run |
| T58 | `create-release-workflow` loads audit, update and debug for every use; retagging has no commit ID, and the dry run is not described | `create-release-workflow` 1.5.0 and 1.5.1, artifact `release` v5 per plan [2026-12-25-slim-release-skills.md](2026-12-25-slim-release-skills.md); verified 2026-12-25: `check_structure.py` OK, `actionlint` on changed skeletons, independent comparison of old and new text; no real release or store run |
| T57 | `git-workflow` loads every mode for a plain commit; its release mode merges before it fetches, and the rebase then drops the merge commit | `git-workflow` 1.3.0 and 1.3.1 per plan [2026-12-25-slim-release-skills.md](2026-12-25-slim-release-skills.md); verified 2026-12-25: `check_structure.py` OK, `actionlint` on changed skeletons, independent comparison of old and new text; no real release or store run |
| T56 | Platform traps, key chords in dialogs and colour roles are missing from `rust-crossplatform-app`, `tui-components` and `ui-design` | `rust-crossplatform-app` 1.2.0, `tui-components` 1.6.0, `ui-design` 1.2.0 per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md) §Other skills; 14 inbox lines removed, lesson states set in the five source projects; verified 2026-12-25: the chord helper compiles and passes six modifier cases, the scaffold builds, contrast computed, `check_structure.py` OK |
| T55 | Lessons on user-owned files, failed lookups, sync recovery and test design have no home in `wens-dev-principles`; three of its rules contradict the owner's own tools | `wens-dev-principles` 2.5.0 per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md): new `files` domain (6 IDs) and 13 IDs in `cli`, `ui`, `sync`, `debug`; R15–R17 relaxed; verified 2026-12-25: index and body grades agree for all 101 IDs, every cited ID exists, `check_structure.py` OK |
| T54 | `git-workflow` commits with `git add -A`, pushes all tags, tags in the same step as the commit, and writes an unchecked privacy claim | `git-workflow` 1.2.0 per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md) R11–R14; verified 2026-12-25: `check_structure.py` OK, text only |
| T53 | `create-release-workflow` asks for workflow-wide write permissions, mutable pins, no test job, and gnu builds whose glibc floor moves with `ubuntu-latest` | `create-release-workflow` 1.4.0 (`references/permissions-and-pins.md`, artifact `release` v4) per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md) R7–R10; verified 2026-12-25: skeleton passes `actionlint`, an aarch64 build on Ubuntu 22.04 needs glibc 2.34 and starts on Debian 12, the check step rejects binaries that need 2.39; not yet run in a real release |
| T52 | `publishing-platform-stores` teaches a Marketplace PAT that stops on 2027-01-27, downloads artifacts of another run without a token, and has out-of-date Obsidian, Edge and Firefox steps | `publishing-platform-stores` 1.3.0 per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md) R1–R6; verified 2026-12-25: all 12 workflow snippets parse and pass `actionlint` (one project-defined input aside), `check_structure.py` OK; not run against a store, see Pending verification |
