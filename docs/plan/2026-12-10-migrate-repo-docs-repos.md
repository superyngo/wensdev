# Plan: migrate the repo-docs repos to repo-guides (T24)

Status: Shipped (2026-12-10)

Backlog row: T24. Map: `skills/repo-guides/references/migrations/from-repo-docs.md`. Target
version: repo-guides 4.0.0, instructions template v6.

## Scope

24 repos in `~/repos` with a `Profile:` line and no `Guide: repo-guides` line (survey
2026-12-10; all on `main`, none behind its remote; `confyg` has one unrelated modified file,
`web/vite.config.ts`, left untouched).

| Group | Repos | Instruction file today | Work |
|---|---|---|---|
| A: none | 1min-daily, bkp, cate, confyg, ffmpeg_toolkit, wappman, wast, wenanlin, wensdev (dev); pg-shared (ops) | none | New `AGENTS.md` from the template, `CLAUDE.md` = `@AGENTS.md` |
| B: short conduct list | agm, bento, house-listings, tagy, wenfo, wenskills (dev); wenlinks (ops) | 13–48 lines | Rewrite as an index; each line → a pinned ID, dropped as covered by the profile, or one `## This repo` line |
| C: long guide | confy, QCut, sshi, wedi, wenget, wenv (dev) | 94–333 lines | As B; commands, architecture and code style move to `docs/reference/development.md` (or the existing reference file that covers them), indexed in `docs/reference/README.md` |
| D: fork | sshdr (dev) | 349 lines, mostly upstream herdr text | See decision D2 |

Per repo, one commit: `CONTEXT.md` gets `Guide: repo-guides 4.0.0` and exactly one `Profile:`
(`house-listings` → `dev`, owner 2026-12-10), its `repo-docs` mentions re-cited by ID; `AGENTS.md`
v6; `CLAUDE.md`; a `CHANGELOG.md` entry under `### 2026-12-10`. Frozen records keep their
`repo-docs <n>` citations.

## Decisions (owner 2026-12-10: all as recommended)

- D1: group C facts → `docs/reference/development.md` (recommended), or kept in `AGENTS.md`
  (needs an ADR per repo against `docs.instruction-index`).
- D2: sshdr keeps the herdr sections verbatim below the index, with an sshdr ADR deviating from
  `docs.instruction-index` so upstream syncs stay clean (recommended); or herdr text moves to
  `docs/reference/`; or sshdr stays out of T24.
- D3: bento's test-only pre-approval (Owner 2026-10-14) touches code, which the authorization list
  cannot cover (`dev.plan-before-code`): a bento ADR keeps it (recommended), or it is dropped.
- D4: wenlinks on `ops` gets `ops.remote-gate`, which gates even read-only API calls (GitHub,
  YouTube, Karakeep): a wenlinks ADR exempts read-only calls, writes stay under its ADR 0002
  (recommended); or the strict gate applies.
- D5: execution in parallel batches by subagents, each owning its repos; integration and checks
  here. Commits stay local; pushing the 17 repos with a remote waits for the owner.

## Done when

- `check_structure.py --guide-repo <repo>` reports OK for all 24.
- No `~/repos/*/CONTEXT.md` with `Profile:` lacks `Guide: repo-guides`.
- Each repo has one migration commit with its changelog entry; wensdev BACKLOG T24 → Done, T25
  unblocked, this plan → Shipped.

## Result (2026-12-10)

All 24 report `OK` under `--guide-repo`; no `~/repos/*/CONTEXT.md` with `Profile:` lacks `Guide:`.
Commits, each `docs: adopt repo-guides 4.0.0`, local only: 1min-daily `bc33135`, bkp `81626eb`, cate `d18bd5a`, confyg `9036189`, ffmpeg_toolkit `ad7b7d2`, wappman `aee53cb`, wast `4ece436`, wenanlin `77b41f3`, pg-shared `78d9db9`, agm `674ee20`, bento `a25a982`, house-listings `8778c02`, tagy `786386a`, wenfo `00ae218`, wenskills `3f83e8e`, wenlinks `25860ca`, confy `47ad015`, QCut `f32fb17`, sshi `2aa847b`, wedi `210cf02`, wenget `ce39238`, wenv `c2d8278`, sshdr `12f4206b`; wensdev's own in the
commit that ships this plan.

- New ADRs: bento 0011 (test-only changes, deviates from `dev.plan-before-code` and
  `conduct.approve-change`), wenlinks 0003 (read-only API calls, deviates from `ops.remote-gate`),
  sshdr 0012 (herdr text verbatim, deviates from `docs.instruction-index`; 0002 §2 superseded).
- Existing language ADRs became `Overrides: docs.language` lines: 1min-daily, ffmpeg_toolkit,
  wappman, wenanlin, wenfo, wenskills, QCut, sshdr; sshdr also `Overrides: docs.changelog`.
- Facts moved out of `AGENTS.md`: `docs/reference/development.md` in bento, house-listings, tagy,
  confy, QCut, sshi, wedi, wenget, wenv; wenget also `code-style.md` and `releasing.md`; agm's one
  convention went to its existing `architecture.md`.
- Living pointers repaired in the same commits: confy `ARCHITECTURE.md`, `CONTEXT.md`, BACKLOG
  Watching intro; sshi `tui.md`; wenget `CONTEXT.md` tmp row; house-listings `CONTEXT.md` tmp row
  (no longer says `ops` cadence).

## Left for the owner (not fixed, outside T24)

- Stale pointers in product files: sshi `src/cli.rs` doc comment cites `AGENTS.md` §"TUI
  contributor rules" and `.github/copilot-instructions.md` says conventions live in `AGENTS.md`;
  confy `crates/confy-core/src/model/yaml/edit/tests.rs` comment cites an `AGENTS.md` section.
- Stale facts carried verbatim into reference files: wenv (`thiserror` named though removed,
  import rules the code breaks, README's missing `tests/integration.rs`); wedi (`fn load_file`
  example does not compile, unused `assert_cmd`/`predicates`); sshi (rollback via merge commit on
  a mostly linear `main`); wenget (`vX.X.X` vs `X.Y.Z`, step `5b`).
- wenv `docs/reference/PENDING_STATE_MACHINE.md` is zh-TW with no `Overrides: docs.language`
  (wenv BACKLOG B1 plans an English rewrite).
- wenlinks ADR 0003 covers API calls, not reading through a browser UI.
- bento `docs/adr/README.md` still notes ADR 0010's appended amendments.
- During the QCut migration a `uv run` recreated `QCut/.venv` (gitignored); it was rebuilt on
  Python 3.13 and `uv sync --frozen --dry-run` reports no changes.
- Leftover scratch: wensdev `docs/tmp/sshdr-scratch/` (gitignored) and `/tmp/wedi-AGENTS-old.md`.
