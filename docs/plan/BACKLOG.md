# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted; Done keeps the 10 most recent rows and older ones move verbatim to
[BACKLOG-done.md](BACKLOG-done.md). Evidence is file + symbol, never a line number. `Verified`
is the date the row was last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T41 | 2026-12-21 | 2026-12-21 | P3 | Generic layout lessons from a tag-organizer implementation have no home in `wens-dev-principles`: resizable and collapsible panes, long text truncating without pushing the layout (dialogs, chips), a click on empty list space clearing the selection, double-click on a tree row expanding it, tags never squeezing out a row's title, indentation growing at every depth | `wens-dev-principles` `ui.resize-aware` covers window resize only; `pointer-ui-gotchas.md` item 19 covers truncation CSS only; taganize-design 2.2.0 `references/interface.md` §Field evidence points there | S | Each lesson is a rule or guidance in `wens-dev-principles` with a version bump, or recorded as declined |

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
| T40 | Field lessons from one bookmark manager built on taganize-design (folder habits in the tree, node links that flattened, one word on two operations, undo) had no home in the skill | `taganize-design` 2.2.0 per plan [2026-12-21-taganize-design-2.2.0.md](2026-12-21-taganize-design-2.2.0.md): `references/interface.md`, `op.node-link`, `view.child-rows`, `op.undo`, `op.mixed-selection` (42 rule IDs), `Pool.do`/`undo`/`batch`/`node_view`; verified 2026-12-21: `selftest` passes on three seeds, `check_structure.py` OK |
| T39 | No skill covered how to name tags (one name per concept, no dimension or relation in a name, dimensions as parallel tagging prompts) | `tagname-design` 1.0.0 per plan [2026-12-18-tagname-design-skill.md](2026-12-18-tagname-design-skill.md): `34c67bb` skill (18 rule IDs, references, `scripts/tagname.py` `audit` + `selftest`), `59175ad` registration; verified 2026-12-18: `selftest` 25/25, `check_structure.py` OK, `audit` on the wenlinks tag and folder names reproduces the spec's evidence; spec and plan Shipped |
| T38 | repo-guides had no rule for a record of another location going stale (seen: wenest `areas/dev` tagy row "docs-only so far" after tagy-core M20) and no location, record, or cleanup for pre-change backups | repo-guides 5.2.0: `conduct.sync-on-touch`, `conduct.backup-ledger`; plan [2026-12-17-repo-guides-sync-on-touch-and-backup-ledger.md](2026-12-17-repo-guides-sync-on-touch-and-backup-ledger.md) |
| T29 phase 3 | Skills `local-resources`, `office-automation`, `outlook-ops` (spec `docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` §Phase 3) were waiting to be built | Dropped by owner 2026-12-17: existing classic-Outlook and Office COM MCP servers and Anthropic's docx/xlsx/pptx skills cover the last two (install per `work.approved-software`); `local-resources`' index format folded into the work profile, `repo-guides` 5.1.3 |
| T37 | repo-guides nest profile said when a project leaves `incubator/` but not when it enters; its `log/` row listed "evaluation", so a new-project evaluation landed in wenest `areas/dev/log/` | `repo-guides` 5.1.2: `profiles/nest.md` §Incubating and Layout rows; wenest `760ea3b` (re-pin, incubator README "When to start here", AGENTS.md rule, `areas/dev/README.md` index only) |
| T36 | Tag-pool design concept (resources classified only by path tags; tree, flat, and derived views) was approved (D1–D12) and checked by a script-level proof of concept, but not yet extracted into a skill | `taganize-design` 1.0.0 per plan `2026-12-16-taganize-design-skill.md`: `b2d6384` skill (31 rule IDs, references, `scripts/taganize.py` `selftest` + `audit`), `751e628` pointers (ui-design 1.1.1, tui-components 1.4.1, wens-dev-principles 2.0.3), `f8e28e7` design-first framing; verified 2026-12-16: `selftest` passes and `audit` on the real export reproduces the spec's PoC numbers; spec and plan Shipped |
| T35 | §Update restamped every template marker, landed `task-record` copies included (breaks `docs.freeze`); `--guide-repo` and `--artifacts` also read quoted examples, a skill's own files, and landed records as stale copies | repo-guides 5.1.1 (procedures §Update baseline and checklist); `scripts/check_structure.py` `live`, `own_source`, `frozen`; verified 2026-12-16 on a temp work repo (6 cases) and 26 adopting repos, where only wensdev's false notes went away |
| T34 | An adopting repo's reading order cost ~81 KB per cold start on wensdev, ~70% history | repo-guides 5.1.0: `fcf6450` plan, `1e0f14c` `docs.backlog-archive` + `docs.changelog-window` + `context` v4, `83d5011` `scripts/budget.py`, `069091c` `docs.summary-line`; wensdev updated in `chore(guide): update wensdev to repo-guides 5.1.0` (cold-start read 88.0 K → 33.5 K, `budget.py` flags none) |
| T33 | Claude Code, omp and Codex had no native install for the repo, and the pinned `plugin.json` `0.1.0` would have frozen any plugin install | ADR 0022: `.claude-plugin/marketplace.json` (one `wensdev` plugin, source `./`), `plugin.json` without `version`, `README.md` install/update table. Checked 2026-12-15: `claude plugin validate .` passes with 10 `wensdev:` skills; installs from GitHub with an isolated config for Claude Code, omp (`--profile`) and Codex (`CODEX_HOME`) |
| T32 | The skills had no documented install path for agents other than the owner's, and an installer would also ship the retired `repo-docs` | ADR 0021: `README.md` `## Install` documents `npx skills add superyngo/wensdev` with agent ids and directories; `repo-docs` moved to `retired/repo-docs/`. Checked 2026-12-15: `npx skills add . --list` lists 10 skills; a `-g` install into a temp `HOME` lands in each agent directory |
