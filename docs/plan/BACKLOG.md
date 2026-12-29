# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted; Done keeps the 10 most recent rows and older ones move verbatim to
[BACKLOG-done.md](BACKLOG-done.md). Evidence is file + symbol, never a line number. `Verified`
is the date the row was last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T81 | 2026-12-29 | 2026-12-29 | P2 | Neither `harvest-lessons` nor `repo-guides` asks for lessons without local environment details; only secrets, and company data in `work`, are excluded | `skills/harvest-lessons/SKILL.md` §Lesson; `skills/repo-guides/references/procedures.md` §Route a finding | S | Both say it, public repo names and examples exempt, per plan [2026-12-29-deidentify-and-line-endings.md](2026-12-29-deidentify-and-line-endings.md) |
| T82 | 2026-12-29 | 2026-12-29 | P2 | `repo-guides` does not say that a scripted edit keeps a file's line endings, and `skeleton.py` turns a CRLF `.gitignore` into LF when it appends | `procedures.md` §Update; `skills/repo-guides/scripts/skeleton.py` `gi.write_text` | S | §Update has the check; existing bytes of `.gitignore` survive; same plan |
| T83 | 2026-12-29 | 2026-12-29 | P2 | This public repo names two of the owner's Windows hosts | `docs/reference/README.md` §Windows hosts for checks | S | Names stand beside the host index only; same plan |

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
| T80 | `repo-guides` had no home for a message to later agents that git cannot hold | `repo-guides` 5.11.0, procedures §Route a finding, per plan [2026-12-29-inbox-triage-2.md](2026-12-29-inbox-triage-2.md); verified 2026-12-29: `check_structure.py` OK, also with `--guide-repo .` |
| T79 | `taganize-design` required two views, saved only the query text, and its `path.escape` probe missed interface code that cuts a path at `/` | `taganize-design` 3.0.0 per plan [2026-12-29-inbox-triage-2.md](2026-12-29-inbox-triage-2.md); one view is required by owner decision; verified 2026-12-29: self-test and `check_structure.py` OK, new text read against wenmarks `docs/spec/2026-12-29-single-view.md` |
| T78 | `repo-guides` core did not say where work another repo owns goes | `repo-guides` 5.10.0, `conduct.route-work`, [ADR 0026](../adr/0026-work-goes-to-the-repo-that-owns-it.md), per plan [2026-12-29-repo-guides-5.10.0.md](2026-12-29-repo-guides-5.10.0.md); verified 2026-12-29: `check_structure.py` OK, old and new rules compared by a second agent, four cases read against the text |
| T75 | `repo-guides` `init` left missing shell tools unmentioned, and the `Requires` of the document skills were incomplete | `repo-guides` 5.9.0 (`3384a00`), [ADR 0025](../adr/0025-init-offers-missing-tools.md), per plan [2026-12-29-repo-guides-5.9.0.md](2026-12-29-repo-guides-5.9.0.md); verified 2026-12-29 on ezpad: all six Windows checks hold, in a session with administrator rights |
| T77 | `rust-crossplatform-app` advises `%~dp0` without saying that it fails for a target on another drive | `rust-crossplatform-app` 1.3.1 per plan [2026-12-29-inbox-triage.md](2026-12-29-inbox-triage.md); verified 2026-12-29: `check_structure.py` OK, text only, compared with the fix in wenget `e149ae6`; not run on a Windows host |
| T76 | `wens-dev-principles` has no rule for commands that change one app folder at the same time | `wens-dev-principles` 2.7.0, `cli.one-writer`, per plan [2026-12-29-inbox-triage.md](2026-12-29-inbox-triage.md); verified 2026-12-29: `check_structure.py` OK, index and count agree, a closed but not unlocked `flock` refused 40 of 40 times on macOS while a child held it, 0 of 40 after an unlock |
| T74 | `repo-guides` `nest` reached other repos only through index rows | `repo-guides` 5.8.0, [ADR 0024](../adr/0024-a-nest-links-repos-and-never-holds-them.md), per plan [2026-12-27-nest-repo-links.md](2026-12-27-nest-repo-links.md); verified 2026-12-27: `check_structure.py` OK, `--guide-repo` OK on a scratch nest with working and broken links, every case of §Link a repo walked there with the target unchanged after unlinking, an independent agent compared old and new rules and its required fixes are in; adopted the same day by the owner's nest: five links, each resolves and has its index row |
| T73 | `repo-guides` had no rule for conditions lost when a rules document is shortened, nor for the license and source of adapted code and text | `repo-guides` 5.7.0, `docs.rewrite-compare` and `docs.adapted-source`, from [rewriting-rules.md](../note/rewriting-rules.md) and [copied-sources.md](../note/copied-sources.md); verified 2026-12-26: `check_structure.py` OK, also with `--guide-repo .`; an independent agent read both rules against the lessons and the other rules, and its two required wording fixes are in; its second reading found nothing required, and its two optional points are 5.7.1; not yet used in another repo |
| T72 | `budget.py` flagged a correct link in a reading order when its text is a file name in backticks | `repo-guides` 5.6.2; verified 2026-12-26: the flag is gone on ffmpeg_toolkit and wenskills as they were before their wording change, a missing file is still flagged, and the output for 26 other repos is unchanged |
| T71 | `ui-design` carried code and text from `waterblower/opencut`, which has no license | `ui-design` 1.3.0 per plan [2026-12-26-ui-design-independent-scaffold.md](2026-12-26-ui-design-independent-scaffold.md); verified 2026-12-26: old and new builds give the same pages, including all 26 of `wenmarks`; the plan lists what still matches upstream |
