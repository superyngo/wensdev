# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted; Done keeps the 10 most recent rows and older ones move verbatim to
[BACKLOG-done.md](BACKLOG-done.md). Evidence is file + symbol, never a line number. `Verified`
is the date the row was last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T35 | 2026-12-16 | 2026-12-16 | P3 | §Update restamps every template marker, but a `task-record` copy is a Working record; once landed it is frozen (`docs.freeze`), so restamping or adding template text there breaks the freeze | `skills/repo-guides/references/procedures.md` §Update steps 4–5 and checklist "every marker carries `@` that version"; `references/templates.md` `task-record`; wensdev `scripts/check_structure.py --guide-repo .` reports "behind" for a marker quoted in the frozen `docs/spec/2026-12-11-repo-guides-work-task-centric.md` | S | §Update names which markers sit in records and skips landed ones; checklist and `--guide-repo` agree |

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
| T34 | An adopting repo's reading order cost ~81 KB per cold start on wensdev, ~70% history | repo-guides 5.1.0: `fcf6450` plan, `1e0f14c` `docs.backlog-archive` + `docs.changelog-window` + `context` v4, `83d5011` `scripts/budget.py`, `069091c` `docs.summary-line`; wensdev updated in `chore(guide): update wensdev to repo-guides 5.1.0` (cold-start read 88.0 K → 33.5 K, `budget.py` flags none) |
| T33 | Claude Code, omp and Codex had no native install for the repo, and the pinned `plugin.json` `0.1.0` would have frozen any plugin install | ADR 0022: `.claude-plugin/marketplace.json` (one `wensdev` plugin, source `./`), `plugin.json` without `version`, `README.md` install/update table. Checked 2026-12-15: `claude plugin validate .` passes with 10 `wensdev:` skills; installs from GitHub with an isolated config for Claude Code, omp (`--profile`) and Codex (`CODEX_HOME`) |
| T32 | The skills had no documented install path for agents other than the owner's, and an installer would also ship the retired `repo-docs` | ADR 0021: `README.md` `## Install` documents `npx skills add superyngo/wensdev` with agent ids and directories; `repo-docs` moved to `retired/repo-docs/`. Checked 2026-12-15: `npx skills add . --list` lists 10 skills; a `-g` install into a temp `HOME` lands in each agent directory |
| T31 | The `work` profile centered on `projects/<id>/` with one `Location:` and pointer files in work folders, while real work files sit in many places | repo-guides 5.0.0; ADR 0020; plan `2026-12-11-repo-guides-5.0.0.md` |
| T30 | The first Windows run of the `work` profile hit `python3`/fixed-minor failures in the skeleton command, OneDrive KFM ambiguity in `work.base-local`, sandbox-denied survey items, leftover placeholders, and PS 5.1 encoding defaults | repo-guides 4.5.0; audit `docs/audit/2026-12-11-repo-guides-work-windows-field-report.md` |
| T29 | No profile fits general project work on a company machine, and repo-guides assumes git, a known toolset, and no installed skills | repo-guides 4.2.0 (VCS-optional core, survey, skill install), 4.3.0 (`work` profile), 4.4.0 (`work` MUSTs hold against user-level instructions, ADR 0019); plans `docs/plan/2026-12-10-repo-guides-4.{2,3,4}.0.md`. Acceptance narrowed by the owner 2026-12-10: spec §Phase 3 skills parked (Watching) |
| T25 | `repo-docs` still loaded as a live guide after the last repo left it | ADR 0014: retired, files kept read-only for old `repo-docs <n>` citations; `repo-docs` 1.1.0, `slow-down` 1.0.2, `wens-dev-principles` 2.0.2; removal of `skills/repo-docs/` waits for the owner to name it |
| T27 | `--guide-repo` on wensdev reported template markers quoted as examples (`templates.md`, `skill-anatomy.md`) as behind | `scripts/check_structure.py` `check_guide_repo` skips the skill's `templates.md` and inline-code spans; wensdev 0 notes, all 24 migrated repos plus wenest, macmini-ops, wens-tui-lab still OK |
| T28 | The dev profile had no `docs/tmp/` sweep cadence for repos that cut no releases | ADR 0013, `repo-guides` 4.1.0 (monthly fallback); house-listings and sshdr `Overrides: docs.tmp`; wenskills monthly |
| T24 | 24 repos in `~/repos` declared `Profile:` without `Guide: repo-guides` (still on the frozen `repo-docs`) | [`2026-12-10-migrate-repo-docs-repos.md`](2026-12-10-migrate-repo-docs-repos.md) §Result: 23 repo commits `docs: adopt repo-guides 4.0.0` plus wensdev's `AGENTS.md`; new ADRs bento 0011, wenlinks 0003, sshdr 0012; `house-listings` → `dev`; all 24 `--guide-repo` OK |
