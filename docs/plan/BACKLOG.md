# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted; Done keeps the 10 most recent rows and older ones move verbatim to
[BACKLOG-done.md](BACKLOG-done.md). Evidence is file + symbol, never a line number. `Verified`
is the date the row was last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T37 | 2026-12-17 | 2026-12-17 | P2 | repo-guides nest profile says when a project leaves `incubator/` but not when it enters; its Layout row lists "evaluation" under `areas/<area>/log/`, so an agent filed a new-project evaluation in the base's dev area instead of `incubator/` | `skills/repo-guides/references/profiles/nest.md` Layout table (`areas/<area>/log/` row, `incubator/<name>/` row) and §Fledging; wenest `incubator/README.md` §When to fledge only; case: wenest `6148fd8` (evaluation in `areas/dev/log/`), later moved to `~/repos/wenmarks` (wenest `caa3498`) | S | nest profile states that a new project idea starts in `incubator/<name>/` from its first note, evaluation included, and that work on an existing repo is recorded in that repo; the `areas/<area>/log/` row no longer reads as covering project evaluations; after the release, wenest re-pins and updates `incubator/README.md`, its `CLAUDE.md` "This repo" bullet, and `areas/dev/README.md` (index and reading notes only) |

## Pending verification

| ID | Landed | Commit | Verify how | Acceptance |
|---|---|---|---|---|

## Awaiting external

| ID | Waiting on | Since | Next check | Acceptance |
|---|---|---|---|---|

## Watching

| Item | Why not now | Trigger | Re-read |
|---|---|---|---|
| T29 phase 3 skills `local-resources`, `office-automation`, `outlook-ops` (spec `docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` §Phase 3) | Owner 2026-12-10: finish repo-guides first | The owner resumes them; each needs its own spec | 2026-12-10 |
| `tui-components/references/ecosystem.md` versions | Checked 2026-10-12 against ratatui 0.30; latest stable is still 0.30.2 on 2026-12-09, 0.31 unreleased | ratatui 0.31 or 1.0 release | 2026-12-09 |
| T22 lab overlay stack: `wens-tui-kit` has no overlay stack; the lab keeps one `Option<Overlay>` slot (wens-tui-lab `src/app.rs` `App::overlay`, `Overlay`), split out of T2 | No overlay nests yet (contracts C3: a `Vec` only when nesting is real); owner 2026-12-10: TUI work is not being pushed now | An overlay opens over another (e.g. a menu item opening a confirm that Esc returns from); then the kit gains the stack, Esc peels one layer, focus returns to the opener | 2026-12-10 |

## Done

| ID | Finding | Closed by |
|---|---|---|
| T36 | Tag-pool design concept (resources classified only by path tags; tree, flat, and derived views) was approved (D1–D12) and checked by a script-level proof of concept, but not yet extracted into a skill | `taganize-design` 1.0.0 per plan `2026-12-16-taganize-design-skill.md`: `b2d6384` skill (31 rule IDs, references, `scripts/taganize.py` `selftest` + `audit`), `751e628` pointers (ui-design 1.1.1, tui-components 1.4.1, wens-dev-principles 2.0.3), `f8e28e7` design-first framing; verified 2026-12-16: `selftest` passes and `audit` on the real export reproduces the spec's PoC numbers; spec and plan Shipped |
| T35 | §Update restamped every template marker, landed `task-record` copies included (breaks `docs.freeze`); `--guide-repo` and `--artifacts` also read quoted examples, a skill's own files, and landed records as stale copies | repo-guides 5.1.1 (procedures §Update baseline and checklist); `scripts/check_structure.py` `live`, `own_source`, `frozen`; verified 2026-12-16 on a temp work repo (6 cases) and 26 adopting repos, where only wensdev's false notes went away |
| T34 | An adopting repo's reading order cost ~81 KB per cold start on wensdev, ~70% history | repo-guides 5.1.0: `fcf6450` plan, `1e0f14c` `docs.backlog-archive` + `docs.changelog-window` + `context` v4, `83d5011` `scripts/budget.py`, `069091c` `docs.summary-line`; wensdev updated in `chore(guide): update wensdev to repo-guides 5.1.0` (cold-start read 88.0 K → 33.5 K, `budget.py` flags none) |
| T33 | Claude Code, omp and Codex had no native install for the repo, and the pinned `plugin.json` `0.1.0` would have frozen any plugin install | ADR 0022: `.claude-plugin/marketplace.json` (one `wensdev` plugin, source `./`), `plugin.json` without `version`, `README.md` install/update table. Checked 2026-12-15: `claude plugin validate .` passes with 10 `wensdev:` skills; installs from GitHub with an isolated config for Claude Code, omp (`--profile`) and Codex (`CODEX_HOME`) |
| T32 | The skills had no documented install path for agents other than the owner's, and an installer would also ship the retired `repo-docs` | ADR 0021: `README.md` `## Install` documents `npx skills add superyngo/wensdev` with agent ids and directories; `repo-docs` moved to `retired/repo-docs/`. Checked 2026-12-15: `npx skills add . --list` lists 10 skills; a `-g` install into a temp `HOME` lands in each agent directory |
| T31 | The `work` profile centered on `projects/<id>/` with one `Location:` and pointer files in work folders, while real work files sit in many places | repo-guides 5.0.0; ADR 0020; plan `2026-12-11-repo-guides-5.0.0.md` |
| T30 | The first Windows run of the `work` profile hit `python3`/fixed-minor failures in the skeleton command, OneDrive KFM ambiguity in `work.base-local`, sandbox-denied survey items, leftover placeholders, and PS 5.1 encoding defaults | repo-guides 4.5.0; audit `docs/audit/2026-12-11-repo-guides-work-windows-field-report.md` |
| T29 | No profile fits general project work on a company machine, and repo-guides assumes git, a known toolset, and no installed skills | repo-guides 4.2.0 (VCS-optional core, survey, skill install), 4.3.0 (`work` profile), 4.4.0 (`work` MUSTs hold against user-level instructions, ADR 0019); plans `docs/plan/2026-12-10-repo-guides-4.{2,3,4}.0.md`. Acceptance narrowed by the owner 2026-12-10: spec §Phase 3 skills parked (Watching) |
| T25 | `repo-docs` still loaded as a live guide after the last repo left it | ADR 0014: retired, files kept read-only for old `repo-docs <n>` citations; `repo-docs` 1.1.0, `slow-down` 1.0.2, `wens-dev-principles` 2.0.2; removal of `skills/repo-docs/` waits for the owner to name it |
| T27 | `--guide-repo` on wensdev reported template markers quoted as examples (`templates.md`, `skill-anatomy.md`) as behind | `scripts/check_structure.py` `check_guide_repo` skips the skill's `templates.md` and inline-code spans; wensdev 0 notes, all 24 migrated repos plus wenest, macmini-ops, wens-tui-lab still OK |
