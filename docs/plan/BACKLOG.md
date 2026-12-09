# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted. Evidence is file + symbol, never a line number. `Verified` is the date the row was
last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T1 | 2026-10-12 | 2026-10-12 | P3 | `tui-components` specs have no runnable examples (phase P1) | `docs/spec/2026-10-12-tui-components-skill.md` §Later phases | M | A separate repo runs one example per Specified component plus a gallery; each spec's Acceptance links to its example |
| T2 | 2026-10-12 | 2026-10-12 | P3 | No reusable crate extracted from the examples (phase P2) | same spec | L | Crate publishes theme roles, overlay stack, frame hit map, popup geometry; examples depend on it |
| T3 | 2026-10-12 | 2026-10-12 | P3 | Catalog rows still `Mapped`, not `Specified` (phase P3) | `skills/tui-components/references/catalog.md` | L | Toast, tabs, breadcrumb, tooltip, command palette, key-hint bar, table, checkbox/radio/toggle, progress/spinner each have a spec |
| T4 | 2026-11-12 | 2026-12-09 | P3 | `repo-guides` has `init`, `audit`, `update` entry points (1.1.0, ADR 0009; `update` follows the retired `my-home` design: markers, hunks the owner accepts or skips) but no `archive` entry point and no skeleton script, so `init` is done by hand | `docs/spec/2026-11-12-repo-docs-skill.md` §Later phases; `skills/repo-docs/references/layout-and-lifecycle.md` §Repo initialization; `skills/my-home/references/templates.md` and `SKILL.md` §update in git history (removed by the ADR 0007 commit) | M | An `archive` entry point exists; an idempotent script (create-if-absent) lays down the skeleton and the init checklist passes on an empty repo |
| T13 | 2026-12-09 | 2026-12-09 | P3 | `wens-dev-principles` principles are numbered and "may be renumbered" (glossary **Domain**), so a renumber silently repoints citations; 20 files in `~/repos` + `~/wenest` cite `wens-dev-principles <domain> <n>`, some to the former `docs` domain. Owner 2026-12-09: a separate item; external citations are fixed later by agents, not a constraint | glossary **Domain**; `rg 'wens-dev-principles [a-z]+ ?[0-9]+' ~/repos ~/wenest` | M | Principles carry stable IDs with a Retired table (as `repo-guides`), a MAJOR bump ships a number-to-ID migration file |
| T14 | 2026-12-09 | 2026-12-09 | P3 | No tool lists which wensdev artifacts in a target repo are behind: `--guide-repo` checks only `repo-guides` pins | `scripts/check_structure.py` `check_guide_repo`; ADR 0009 §Artifact markers | M | A checker mode scans a target repo's artifact markers and reports each one behind the skill's current `v<N>` or missing `@` |
| T15 | 2026-12-09 | 2026-12-09 | P3 | `create-release-workflow` `SKILL.md` (291 lines) inlines `release.yml` snippets, against the skill-anatomy rule that a router inlines no large artifact | `skills/create-release-workflow/SKILL.md` §VirusTotal Scan, §Version Consistency Gate; `docs/reference/skill-anatomy.md` §Body | M | The snippets live in `references/`; `SKILL.md` routes to them |

## Pending verification

| ID | Landed | Commit | Verify how | Acceptance |
|---|---|---|---|---|

## Awaiting external

| ID | Waiting on | Since | Next check | Acceptance |
|---|---|---|---|---|

## Watching

| Item | Why not now | Trigger | Re-read |
|---|---|---|---|
| `tui-components/references/ecosystem.md` versions | Checked 2026-10-12 against ratatui 0.30 | ratatui 0.31 or 1.0 release | 2026-10-12 |

## Done

| ID | Finding | Closed by |
|---|---|---|
| T18 | The `repo-guides` conduct guidance has not been evaluated as a whole: core `conduct.*` (6 rules) and the profile rules grew piece by piece (ops mapped from one repo's `AGENTS.md`, nest from the life profile's five rules), and live instruction files carry conduct the skill does not model, e.g. wenest `CLAUDE.md` (confirmations at face value, home-file rules) and the owner's global prompt (bug-fix gate, scratch paths). Owner 2026-12-09: evaluate and optimize the conduct guidance as a whole. Includes former T10 points: (9) home files — wenest `CLAUDE.md` carries the my-home steward's rules (plan + reverse script above ~20 files or anything synced, `old → new` log entries, `.bak-YYYYMMDD` before overwrite, OS trash after approval, hands-off and look-only lists) and `docs/reference/home-map.md`, no `nest.*` rule covers them; (10) conduct outside the profile — owner confirmations taken at face value, re-verification proposed with its cost before running. Partly done by `repo-guides` 2.0.0: `conduct.verify-real`, `conduct.no-secrets`, `conduct.backup-outside-git` (covers (9)'s `.bak` rule), `conduct.read-only-first` moved to core from `dev`/`ops`/`nest` | [audit](../audit/2026-12-09-conduct-rules.md) F1–F12 all landed as `repo-guides` 3.0.0 (wensdev 3.0.0 commit; wenest and macmini-ops re-pinned) |
| T5 | `tui-components` description was 703 characters, over the 550 limit | Already fixed by `51f8808` (2026-11-22, trimmed to 426); the row stayed open until re-verified 2026-12-09: `scripts/check_structure.py` reports no description failure |
| T20 | Which instruction files each agent tool loads was unverified, and T11 and the `repo-guides` instruction template depended on it | [`docs/reference/instruction-file-loading.md`](../reference/instruction-file-loading.md): matrix for Claude Code 2.1.340 and omp 19.4.9 with reproduction steps (both expand `CLAUDE.md` = `@AGENTS.md`; a separate `CLAUDE.md` or a link hides `AGENTS.md` in both; an ancestor `CLAUDE.md` hides an `AGENTS.md`-only repo from Claude Code only; `.agents/skills/` reaches omp only); `repo-guides` 2.0.1 template prose cites it. Codex and Gemini CLI not installed, unverified; sessions started in `~` dropped from scope (owner 2026-12-09: `my-home` retired) |
| T11 | Agent instruction files were not standardized across `~/repos/*` and `~/wenest` (`CLAUDE.md` only, both, or reversed) | `docs.instruction-file` (ADR 0010); 2026-12-09 each repo: `AGENTS.md` holds the instructions, `CLAUDE.md` is `@AGENTS.md` — wenest `a671c85`; agm `d17c23a`, wedi `77dd92b`, wenget `927905b`, wenv `9449118` (link-only `CLAUDE.md` fixed), QCut `a2557cc` (content moved from `CLAUDE.md`); confy `4bcac3b`, tagy `ec0b4c5`, wenlinks `4c2c499`, wenskills `b8d22e5` (with the `wenswiki-notes` path), wenswiki `db95f80`; macmini-ops `2b1fec5` adopts repo-guides 2.0.0 `ops` (its ADR 0007, `check_structure.py --guide-repo` OK). Already compliant: bento, house-listings, wenfo; sshdr, sshi (`AGENTS.md` only). Frozen records keep their `CLAUDE.md` mentions; agm's `GEMINI.md` and wensdev itself (no instruction file) were not in scope |
| T10 | The `repo-guides` `nest` profile did not model what `~/wenest` runs (service inbox, `bin/`, `incubator/`, repo skills), and `~/wenest` still declared the repo-docs `life` profile | `818fcf9` repo-guides 2.0.0 (ADR 0011); `~/wenest` `a671c85` adopts it (wenest ADR 0006: `AGENTS.md`, `INBOX.md` retired, `bin/` → `scripts/`); `~/repos/1min-daily` `f8eda1c` caller path; `~/repos/macmini-ops` unchanged (its inbox path stands; mapping to `ops.service-inbox` comes with its T11 move). Checked 2026-12-09: `check_structure.py --guide-repo ~/wenest` OK; `~/wenest/scripts/inbox-add` executable at the 1min-daily path |
| T16 | Three hygiene defects: two Done rows with ID T11, the glossary **Grade** entry read "a **Rule** or a **Rule**", and the `repo-docs` / `repo-guides` frontmatter was not strict YAML (unquoted `: ` in `description`) | `fix(skills)` commit on 2026-12-09: the `repo-guides` Done row renumbered T19 with a note; glossary entry reads once; both descriptions quoted (`repo-guides` 1.1.2, `repo-docs` 1.0.1), each frontmatter parses with `yaml.safe_load` |
| T17 | `repo-guides` §Update took template changes with `git log -p -S 'template <name> v<N+1>'`, which matches only the commits that add or remove that marker (`v<N+1>` in, then `v<N+2>` in): a repo three or more versions behind (v1 against v4) missed the later steps | `fix(repo-guides)` 1.1.1 commit on 2026-12-09: cumulative `git diff <v<N+1> commit>^ HEAD`; reproduced and verified in `docs/tmp/claude-scratch/t17-skill/` (old form at v1→v4 drops `d`, new form at v0–v3 yields every step), and run on the real skill via `~/.claude/skills/repo-guides` |
| T12 | Batch 2 of the skill versions and capabilities plan: `create-release-workflow` and `publishing-platform-stores` had no `audit`/`update`, `ui-design` no `update`, the guide skills `rust-crossplatform-app`, `tui-components`, `wens-dev-principles` no `audit` | `feat(create-release-workflow)` `7c38fba`, `feat(publishing-platform-stores)` `df59e1c`, `feat(ui-design)` `c0f0a8c`, and the `feat(skills)` C7 commit on 2026-12-09; all at 1.1.0, `check_structure.py` green |
| T19 | No skill paired a repo's layout with an agent conduct baseline (closed as T11, an ID the open T11 already held; renumbered 2026-12-09 by T16 — CHANGELOG and the repo-guides spec cite it as T11) | `feat(repo-guides)` commit on 2026-12-09: `skills/repo-guides/` (52 rules, 3 profiles), `check_structure.py` rule checks and `--guide-repo`; operations repo `AGENTS.md` mapped line by line (adoption is that repo's OPS-23) |
| T6 | `ui-design` and `repo-docs` were not linked into `~/.omp/agent/skills/` | Linked outside git by agm on 2026-11-12 (symlinks to `skills/ui-design`, `skills/repo-docs`); row closed in the repo-docs wave B commit; verified 2026-11-20 with `ls -l ~/.omp/agent/skills` |
| T8 | `docs/adr/README.md` had no row for ADR 0005 | `a7ae438` (`docs(adr): index ADR 0005`) |
| T7 | No `.gitignore`, so `docs/tmp/claude-scratch/` was untracked rather than ignored | `d784aea` added `.gitignore` (`docs/tmp/*-scratch/`); verified 2026-11-19 with `git check-ignore` |
| T9 | `~/life` had not adopted the `life` profile | `~/life` `1f94d62` (Profile line, ADR 0002, NOW rewrite, `areas/digital-security/`, tmp sweep); `~/repos/macmini-ops` `59b4ee5` (ezpad XML) |
