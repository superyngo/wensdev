# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted; Done keeps the 10 most recent rows and older ones move verbatim to
[BACKLOG-done.md](BACKLOG-done.md). Evidence is file + symbol, never a line number. `Verified`
is the date the row was last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T85 | 2026-12-31 | 2026-12-31 | P2 | `taganize-design` cannot tell a flat attribute from a first segment of the tree, and a name used at several places can only be renamed one node at a time | `path.segments`, `op.node-rows-only`; owner's idea of 2026-12-31 | L | 4.0.0 per [plan](2026-12-31-taganize-design-4.0.0.md), awaiting approval |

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
| T84 | `repo-guides` had no home for the owner's working preferences and asked at one fixed rate | `repo-guides` 5.13.0, `docs.working-preferences` and `conduct.pace`, [ADR 0027](../adr/0027-the-owner-sets-the-pace.md), per plan [2026-12-30-repo-guides-5.13.0.md](2026-12-30-repo-guides-5.13.0.md); verified 2026-12-30: `check_structure.py` OK, also with `--guide-repo .`; agents without context read four pace settings as intended |
| T83 | This public repo named two of the owner's Windows hosts in its reference docs | `docs/reference/README.md` points to the host index, which has a row for a file beside it, per plan [2026-12-29-deidentify-and-line-endings.md](2026-12-29-deidentify-and-line-endings.md); landed plans and Done rows unchanged; verified 2026-12-29: no host name left in `docs/reference/` |
| T82 | `repo-guides` did not say that a scripted edit keeps a file's line endings, and `skeleton.py` turned a CRLF `.gitignore` into LF when it appended | `repo-guides` 5.12.0 per plan [2026-12-29-deidentify-and-line-endings.md](2026-12-29-deidentify-and-line-endings.md): procedures §Update, `skeleton.py`; verified 2026-12-29 on macOS: four kinds of `.gitignore` keep their bytes, a second run changes nothing |
| T81 | Neither `harvest-lessons` nor `repo-guides` asked for lessons without local environment details | `harvest-lessons` 1.2.0 §Lesson and `repo-guides` 5.12.0 §Route a finding per plan [2026-12-29-deidentify-and-line-endings.md](2026-12-29-deidentify-and-line-endings.md); verified 2026-12-29: `check_structure.py` OK, also with `--guide-repo .` |
| T80 | `repo-guides` had no home for a message to later agents that git cannot hold | `repo-guides` 5.11.0, procedures §Route a finding, per plan [2026-12-29-inbox-triage-2.md](2026-12-29-inbox-triage-2.md); verified 2026-12-29: `check_structure.py` OK, also with `--guide-repo .` |
| T79 | `taganize-design` required two views, saved only the query text, and its `path.escape` probe missed interface code that cuts a path at `/` | `taganize-design` 3.0.0 per plan [2026-12-29-inbox-triage-2.md](2026-12-29-inbox-triage-2.md); one view is required by owner decision; verified 2026-12-29: self-test and `check_structure.py` OK, new text read against wenmarks `docs/spec/2026-12-29-single-view.md` |
| T78 | `repo-guides` core did not say where work another repo owns goes | `repo-guides` 5.10.0, `conduct.route-work`, [ADR 0026](../adr/0026-work-goes-to-the-repo-that-owns-it.md), per plan [2026-12-29-repo-guides-5.10.0.md](2026-12-29-repo-guides-5.10.0.md); verified 2026-12-29: `check_structure.py` OK, old and new rules compared by a second agent, four cases read against the text |
| T75 | `repo-guides` `init` left missing shell tools unmentioned, and the `Requires` of the document skills were incomplete | `repo-guides` 5.9.0 (`3384a00`), [ADR 0025](../adr/0025-init-offers-missing-tools.md), per plan [2026-12-29-repo-guides-5.9.0.md](2026-12-29-repo-guides-5.9.0.md); verified 2026-12-29 on ezpad: all six Windows checks hold, in a session with administrator rights |
| T77 | `rust-crossplatform-app` advises `%~dp0` without saying that it fails for a target on another drive | `rust-crossplatform-app` 1.3.1 per plan [2026-12-29-inbox-triage.md](2026-12-29-inbox-triage.md); verified 2026-12-29: `check_structure.py` OK, text only, compared with the fix in wenget `e149ae6`; not run on a Windows host |
| T76 | `wens-dev-principles` has no rule for commands that change one app folder at the same time | `wens-dev-principles` 2.7.0, `cli.one-writer`, per plan [2026-12-29-inbox-triage.md](2026-12-29-inbox-triage.md); verified 2026-12-29: `check_structure.py` OK, index and count agree, a closed but not unlocked `flock` refused 40 of 40 times on macOS while a child held it, 0 of 40 after an unlock |
