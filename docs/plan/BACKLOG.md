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
| T4 | 2026-11-12 | 2026-12-09 | P3 | `repo-guides` (successor to `repo-docs`) has template markers (`<!-- repo-guides template <name> v<N> -->`) but no command-shaped entry points or skeleton script. Reusable design from the retired `my-home` (ADR 0007): each template carries a `<!-- … template vN -->` marker, and `update` shows the change from the file's version to now as hunks the owner accepts or skips, so owner edits survive | `docs/spec/2026-11-12-repo-docs-skill.md` §Later phases; `skills/repo-docs/references/layout-and-lifecycle.md` §Repo initialization; `skills/my-home/references/templates.md` and `SKILL.md` §update in git history (removed by the ADR 0007 commit) | M | `init`, `audit`, `archive` entry points exist; an idempotent script (create-if-absent) lays down the skeleton and the init checklist passes on an empty repo |
| T5 | 2026-11-12 | 2026-11-20 | P2 | `tui-components` description is 703 characters, over the 550 limit | `skills/tui-components/SKILL.md` frontmatter; `scripts/check_structure.py` `DESC_LIMIT` | S | `scripts/check_structure.py` reports no description failure |
| T10 | 2026-12-08 | 2026-12-09 | P2 | Designed in the `repo-guides` `nest` profile (its `## Open` lists the points; was the `repo-docs` life profile). It does not yet model what `~/life` added on 2026-12-08 (life ADR 0003: `service-inbox/` + `bin/inbox-add`). Open design points: (1) **ownership** — is a machine-written intake a life-profile feature or available to any repo (ops repos raise alerts too)? `~/life` centralizes it as the owner's attention point; (2) **triggers** — the profile only has calendar cadences (weekly NOW, monthly tmp sweep); `~/life` added "every session start" and a cross-repo trigger (macmini-ops `CLAUDE.md` checks `~/life/service-inbox/`); (3) **tracked or not** — the Capture queue class does not say; the machine-written queue is outside git (paths, tokens, transient), the owner's `INBOX.md` is tracked; (4) **duplicates** — the same failure arrives daily; merge at write time or at triage; (5) **code** — the profile says "has no code"; `~/life` now has a central `bin/` with a `Called by` index; (6) **three inboxes** — `~/Docs/INBOX.md` (my-home), `~/life/INBOX.md`, `~/life/service-inbox/`; the first two are both owner capture at different scopes. (7) **repo skills** — wenest ADR 0005 (2026-12-09) adds hidden project skills in `.agents/skills/`, called by plain words through a CONTEXT.md §Skills index; the profile has no slot for them. Naming: the machine intake holds exceptions that need a person (alert + log path), not logs. Owner direction (2026-12-08, not decided): the life positioning is too loose; consider converging the name and concept on "the agent's central entry point as an all-round assistant" — relation to my-home (`~/Docs`) and to life ADR 0001 §1 (no global agent file) to settle. **Decided 2026-12-09 (owner):** (a) `my-home` retired, `~/Docs` and `~/AGENTS.md` removed (ADR 0007) — point 6 resolved, home-file rules live in the base; (b) no global entry: the base is a convenient front door, not loaded by every session; other repos keep their own entry points; (c) only indexes for other repos, plus an `incubator/` for projects not yet ready to be repos, with guidance for when the agent proposes spinning one out (fledge); (d) the base is renamed `~/life` → `~/wenest` (wen + nest); the profile becomes a generic `nest`; (e) the skill changes after the new layout has run a while. Also from `my-home`: its table of how each agent treats a session started at `~` (omp, Claude Code, Codex) and its note that a `~/CLAUDE.md` affects `AGENTS.md` loading — unverified for current versions, re-check before teaching | `skills/repo-docs/references/profiles/life.md`, `references/profiles/README.md` §Lifecycle classes; `skills/my-home/SKILL.md` (git history); `~/wenest` `docs/adr/0003-service-inbox-and-bin.md`, `service-inbox/README.md`, `bin/README.md`; `~/wenest` `docs/adr/0004-*.md`; ADR 0007; `skills/my-home/references/platforms.md` §Launch alias and `templates.md` in git history | M | Owner decides each point and the positioning; the life profile (and my-home if affected) states the outcome, built from `~/life` practice after it has run a while; `scripts/check_structure.py` passes |
| T11 | 2026-12-09 | 2026-12-09 | P1 | Agent instruction files are not standardized: the owner wants every repo moved from `CLAUDE.md` to `AGENTS.md` (owner: important). Survey 2026-12-09 of `~/repos/*` + `~/wenest`: only `CLAUDE.md` — confy, macmini-ops, tagy, wenlinks, wenskills, wenswiki, wenest; both — QCut, agm, bento, house-listings, wedi, wenfo, wenget, wenv; only `AGENTS.md` — sshdr, sshi. Open design points for the owner: what `CLAUDE.md` becomes (removed, symlink, or a one-line `@AGENTS.md` import for Claude Code); merging the both-files repos; whether `repo-docs` and skills that name `CLAUDE.md` (`writing-for-agents`, repo-docs templates) change in the same pass | `ls ~/repos/*/{CLAUDE,AGENTS}.md`; `skills/repo-docs/references/layout-and-lifecycle.md` (agent instruction file) | M | Every listed repo has `AGENTS.md` as its one instruction file, per the decided `CLAUDE.md` policy; repo-docs names `AGENTS.md`; each repo commit carries a CHANGELOG entry |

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
| T11 | No skill paired a repo's layout with an agent conduct baseline | `feat(repo-guides)` commit on 2026-12-09: `skills/repo-guides/` (52 rules, 3 profiles), `check_structure.py` rule checks and `--guide-repo`; operations repo `AGENTS.md` mapped line by line (adoption is that repo's OPS-23) |
| T6 | `ui-design` and `repo-docs` were not linked into `~/.omp/agent/skills/` | Linked outside git by agm on 2026-11-12 (symlinks to `skills/ui-design`, `skills/repo-docs`); row closed in the repo-docs wave B commit; verified 2026-11-20 with `ls -l ~/.omp/agent/skills` |
| T8 | `docs/adr/README.md` had no row for ADR 0005 | `a7ae438` (`docs(adr): index ADR 0005`) |
| T7 | No `.gitignore`, so `docs/tmp/claude-scratch/` was untracked rather than ignored | `d784aea` added `.gitignore` (`docs/tmp/*-scratch/`); verified 2026-11-19 with `git check-ignore` |
| T9 | `~/life` had not adopted the `life` profile | `~/life` `1f94d62` (Profile line, ADR 0002, NOW rewrite, `areas/digital-security/`, tmp sweep); `~/repos/macmini-ops` `59b4ee5` (ezpad XML) |
