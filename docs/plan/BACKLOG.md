# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted; Done keeps the 10 most recent rows and older ones move verbatim to
[BACKLOG-done.md](BACKLOG-done.md). Evidence is file + symbol, never a line number. `Verified`
is the date the row was last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T43 | 2026-12-23 | 2026-12-23 | P2 | `wens-dev-principles` has no domain for a client that keeps a local copy of remote data (retries, older copies, deletions, first load) | `skills/wens-dev-principles/SKILL.md` §Domains; plan [2026-12-23-wens-dev-principles-2.2.0.md](2026-12-23-wens-dev-principles-2.2.0.md), awaiting approval | M | 2.2.0 ships the `sync` domain and the plan's checks pass |

## Pending verification

| ID | Landed | Commit | Verify how | Acceptance |
|---|---|---|---|---|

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
| T42 | `wens-dev-principles` 2.1.0 told lists to keep the cursor highlighted after an explicit clear (in use it read as a selection that could not be cleared) and to drop the selection on every data refresh, against `ui.confirm-destructive` | `wens-dev-principles` 2.1.1: `references/ui/list-selection-model.md` §4, §Edge cases, tests 6–8; exception in `ui.focus-visible`; verified 2026-12-23: `check_structure.py` OK |
| T41 | Generic layout lessons from a tag-organizer implementation had no home in `wens-dev-principles` (panes, truncation, empty-space click, tree double-click, deep indentation) | `wens-dev-principles` 2.1.0 (`ui.panes-adjustable`, `ui.truncate-not-push`, selection and tree items) and `tui-components` 1.5.0 (split-panes collapse, reset, persistence) per plan [2026-12-21-wens-dev-principles-2.1.0.md](2026-12-21-wens-dev-principles-2.1.0.md); verified 2026-12-21: `check_structure.py` OK |
| T40 | Field lessons from one bookmark manager built on taganize-design (folder habits in the tree, node links that flattened, one word on two operations, undo) had no home in the skill | `taganize-design` 2.2.0 per plan [2026-12-21-taganize-design-2.2.0.md](2026-12-21-taganize-design-2.2.0.md): `references/interface.md`, `op.node-link`, `view.child-rows`, `op.undo`, `op.mixed-selection` (42 rule IDs), `Pool.do`/`undo`/`batch`/`node_view`; verified 2026-12-21: `selftest` passes on three seeds, `check_structure.py` OK |
| T39 | No skill covered how to name tags (one name per concept, no dimension or relation in a name, dimensions as parallel tagging prompts) | `tagname-design` 1.0.0 per plan [2026-12-18-tagname-design-skill.md](2026-12-18-tagname-design-skill.md): `34c67bb` skill (18 rule IDs, references, `scripts/tagname.py` `audit` + `selftest`), `59175ad` registration; verified 2026-12-18: `selftest` 25/25, `check_structure.py` OK, `audit` on the wenlinks tag and folder names reproduces the spec's evidence; spec and plan Shipped |
| T38 | repo-guides had no rule for a record of another location going stale (seen: wenest `areas/dev` tagy row "docs-only so far" after tagy-core M20) and no location, record, or cleanup for pre-change backups | repo-guides 5.2.0: `conduct.sync-on-touch`, `conduct.backup-ledger`; plan [2026-12-17-repo-guides-sync-on-touch-and-backup-ledger.md](2026-12-17-repo-guides-sync-on-touch-and-backup-ledger.md) |
| T29 phase 3 | Skills `local-resources`, `office-automation`, `outlook-ops` (spec `docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` §Phase 3) were waiting to be built | Dropped by owner 2026-12-17: existing classic-Outlook and Office COM MCP servers and Anthropic's docx/xlsx/pptx skills cover the last two (install per `work.approved-software`); `local-resources`' index format folded into the work profile, `repo-guides` 5.1.3 |
| T37 | repo-guides nest profile said when a project leaves `incubator/` but not when it enters; its `log/` row listed "evaluation", so a new-project evaluation landed in wenest `areas/dev/log/` | `repo-guides` 5.1.2: `profiles/nest.md` §Incubating and Layout rows; wenest `760ea3b` (re-pin, incubator README "When to start here", AGENTS.md rule, `areas/dev/README.md` index only) |
| T36 | Tag-pool design concept (resources classified only by path tags; tree, flat, and derived views) was approved (D1–D12) and checked by a script-level proof of concept, but not yet extracted into a skill | `taganize-design` 1.0.0 per plan `2026-12-16-taganize-design-skill.md`: `b2d6384` skill (31 rule IDs, references, `scripts/taganize.py` `selftest` + `audit`), `751e628` pointers (ui-design 1.1.1, tui-components 1.4.1, wens-dev-principles 2.0.3), `f8e28e7` design-first framing; verified 2026-12-16: `selftest` passes and `audit` on the real export reproduces the spec's PoC numbers; spec and plan Shipped |
| T35 | §Update restamped every template marker, landed `task-record` copies included (breaks `docs.freeze`); `--guide-repo` and `--artifacts` also read quoted examples, a skill's own files, and landed records as stale copies | repo-guides 5.1.1 (procedures §Update baseline and checklist); `scripts/check_structure.py` `live`, `own_source`, `frozen`; verified 2026-12-16 on a temp work repo (6 cases) and 26 adopting repos, where only wensdev's false notes went away |
| T34 | An adopting repo's reading order cost ~81 KB per cold start on wensdev, ~70% history | repo-guides 5.1.0: `fcf6450` plan, `1e0f14c` `docs.backlog-archive` + `docs.changelog-window` + `context` v4, `83d5011` `scripts/budget.py`, `069091c` `docs.summary-line`; wensdev updated in `chore(guide): update wensdev to repo-guides 5.1.0` (cold-start read 88.0 K → 33.5 K, `budget.py` flags none) |
