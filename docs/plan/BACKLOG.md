# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted; Done keeps the 10 most recent rows and older ones move verbatim to
[BACKLOG-done.md](BACKLOG-done.md). Evidence is file + symbol, never a line number. `Verified`
is the date the row was last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T49 | 2026-12-23 | 2026-12-23 | P3 | Prompt-audit points left for the owner: `slow-down` suggests a `to-spec` skill this repo does not have; `repo-guides` pins a `wens-dev-principles` commit older than 2.4.0; the `Guide:` example shows version 3.0.0; `skeleton.py` prints the owner's `~/wenest` path | `slow-down/SKILL.md`; `repo-guides/references/skills.md`; `repo-guides/SKILL.md`; `repo-guides/scripts/skeleton.py` | S | Each point is fixed or declined by the owner |

## Pending verification

| ID | Landed | Commit | Verify how | Acceptance |
|---|---|---|---|---|
| T48 | 2026-12-23 | The commit that adds this row | Run a generated `release.yml` by `workflow_dispatch`; run `publish-chrome` v2 with `publish: false` on a real item | The dry run builds every target; the Chrome upload succeeds through API v2 |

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
| T48 | A prompt audit of the 12 skills found stale facts and contradictions: dry runs that built nothing, a Chrome workflow on an ended API, two MUST rules that could not both be followed | Nine skill versions listed in the repo `CHANGELOG.md`, 2026-12-23; owner decisions: required records need no approval, short pty tests allowed, a separate reviewer only for large or high-risk diffs; `check_structure.py` OK; workflows not yet run, see Pending verification |
| T47 | A generated release workflow could show the commit message as the Release text on a green run, and `git tag -a -m` dropped `#` headings from the notes | `create-release-workflow` 1.2.0 (`references/release-notes.md`, artifact `release` v2) and `git-workflow` 1.1.0 per plan [2026-12-23-release-notes-from-tag.md](2026-12-23-release-notes-from-tag.md); verified 2026-12-23: the step run in simulated checkouts, `check_structure.py` OK; not yet run in a real release |
| T46 | Lessons on saved queries, rows that are no node, clean-up under a filter, sorting and backends that store only tag strings had no home in `taganize-design` | `taganize-design` 2.3.0 per plan [2026-12-23-taganize-design-2.3.0.md](2026-12-23-taganize-design-2.3.0.md): `view.saved-query`, `op.node-rows-only` (44 rule IDs), `references/hosted-backends.md`; verified 2026-12-23: `selftest` passes on three seeds, `check_structure.py` OK, read-only audit of the source client gave one finding |
| T45 | Lessons on typed text, unasked dialogs, key targets, redraws during a press, verification and writes that waited had no home in `wens-dev-principles` | `wens-dev-principles` 2.4.0 per plan [2026-12-23-wens-dev-principles-2.4.0.md](2026-12-23-wens-dev-principles-2.4.0.md): 11 new IDs and `references/ui/typed-text.md`; verified 2026-12-23: `check_structure.py` OK, ID and count check OK, read-only audit of the source client corrected three wordings |
| T44 | No principle required an error the user caused to say what is valid (choices, parameters, next step); `cli.args-degrade` covered only missing arguments, as SHOULD (owner 2026-12-23) | `wens-dev-principles` 2.3.0: `cli.error-shows-valid`, `ui.error-shows-valid` (MUST) |
| T43 | `wens-dev-principles` had no domain for a client that keeps a local copy of remote data (retries, older copies, deletions, first load) | `wens-dev-principles` 2.2.0: `references/sync/principles.md` (9 IDs), per plan [2026-12-23-wens-dev-principles-2.2.0.md](2026-12-23-wens-dev-principles-2.2.0.md); verified 2026-12-23: `check_structure.py` OK, read-only audit of the source client gave three findings |
| T42 | `wens-dev-principles` 2.1.0 told lists to keep the cursor highlighted after an explicit clear (in use it read as a selection that could not be cleared) and to drop the selection on every data refresh, against `ui.confirm-destructive` | `wens-dev-principles` 2.1.1: `references/ui/list-selection-model.md` §4, §Edge cases, tests 6–8; exception in `ui.focus-visible`; verified 2026-12-23: `check_structure.py` OK |
| T41 | Generic layout lessons from a tag-organizer implementation had no home in `wens-dev-principles` (panes, truncation, empty-space click, tree double-click, deep indentation) | `wens-dev-principles` 2.1.0 (`ui.panes-adjustable`, `ui.truncate-not-push`, selection and tree items) and `tui-components` 1.5.0 (split-panes collapse, reset, persistence) per plan [2026-12-21-wens-dev-principles-2.1.0.md](2026-12-21-wens-dev-principles-2.1.0.md); verified 2026-12-21: `check_structure.py` OK |
| T40 | Field lessons from one bookmark manager built on taganize-design (folder habits in the tree, node links that flattened, one word on two operations, undo) had no home in the skill | `taganize-design` 2.2.0 per plan [2026-12-21-taganize-design-2.2.0.md](2026-12-21-taganize-design-2.2.0.md): `references/interface.md`, `op.node-link`, `view.child-rows`, `op.undo`, `op.mixed-selection` (42 rule IDs), `Pool.do`/`undo`/`batch`/`node_view`; verified 2026-12-21: `selftest` passes on three seeds, `check_structure.py` OK |
| T39 | No skill covered how to name tags (one name per concept, no dimension or relation in a name, dimensions as parallel tagging prompts) | `tagname-design` 1.0.0 per plan [2026-12-18-tagname-design-skill.md](2026-12-18-tagname-design-skill.md): `34c67bb` skill (18 rule IDs, references, `scripts/tagname.py` `audit` + `selftest`), `59175ad` registration; verified 2026-12-18: `selftest` 25/25, `check_structure.py` OK, `audit` on the wenlinks tag and folder names reproduces the spec's evidence; spec and plan Shipped |
