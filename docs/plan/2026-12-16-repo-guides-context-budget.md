# Plan: repo-guides 5.1.0: context budget (T34)

Status: Shipped (2026-12-16)
Summary: repo-guides 5.1.0 moves old Done rows and changelog days out of the reading order, adds `budget.py` and the `Summary:` line; wensdev's cold-start read fell from 88.0 K to 33.5 K.

Backlog row: T34. Target: `repo-guides` 5.0.0 → 5.1.0 (MINOR: three new SHOULD rules, one
clarified rule, template changes, one new script). Owner decisions 2026-12-16: one `BACKLOG-done.md`
file, thresholds 10 Done rows / 90 days / 3 days read, and **one version 5.1.0 across three commits**
(tasks 1–3; tasks 2 and 3 extend the 5.1.0 skill changelog entry instead of bumping again).

## Why

Measured on wensdev (repo-guides 5.0.0, dev) on 2026-12-16, the `CONTEXT.md` reading order costs
~81 KB (~20k tokens) per cold start, and ~70% of it is history no task needs to start:

| File | Bytes | Live part |
|---|---|---|
| `CONTEXT.md` | 4.4 K | all |
| `docs/reference/glossary.md` | 11.8 K | all |
| `docs/reference/README.md` | 0.9 K | all |
| `docs/adr/README.md` | 6.0 K | most |
| `CHANGELOG.md` | 42.4 K | three latest days ≈ 8.1 K; one `## [Unreleased]` with 22 days |
| `docs/plan/BACKLOG.md` | 15.7 K | above `## Done` ≈ 1.6 K; Done holds 32 rows (14.0 K) |

Causes in the guide: `docs.backlog` never moves Done rows out; a dev repo that cuts no releases can
never archive its changelog; the reading-order template lists whole files; a record cannot be judged
without opening it.

## Scope

In, in this order, one commit each:

1. **Archive rules and reading order** (bumps 5.0.0 → 5.1.0).
   - `references/core/docs.md`: `docs.backlog` clarified (moving Done rows under
     `docs.backlog-archive` is not deleting; same ID); new SHOULD `docs.backlog-archive` (Done keeps
     the 10 most recent rows; at task close older rows move verbatim, order kept, to
     `plan/BACKLOG-done.md`); new SHOULD `docs.changelog-window` (a repo that cuts no releases keeps
     90 days of `### YYYY-MM-DD` under `## [Unreleased]`; at the tmp sweep older days move verbatim to
     `reference/changelog/YYYY.md`).
   - `references/core/classes.md`: Living tracker home adds `plan/BACKLOG-done.md`.
   - `references/templates.md`: `context` v3 → v4, reading-order item names the live parts (three
     most recent days, BACKLOG above `## Done`), order-agnostic because the guide fixes no day order;
     plan folder README prose names `BACKLOG-done.md`.
   - `references/procedures.md` §Task close, §Sweep tmp, §Archive the changelog; profiles `dev`
     and `ops` changelog lines; `scripts/skeleton.py` reading-order text; `SKILL.md`.
2. **Budget report.** New `scripts/budget.py <repo>` (stdlib, read-only): per reading-order file the
   full and read bytes and ~tokens, the cold-start total, and flags (Done rows > 10, Unreleased days
   older than 90 days in a changelog without a release heading, unresolved reading-order link).
   §Documentation audit runs it; each flag is a defect.
3. **Summary line.** New SHOULD `docs.summary-line`: line 3 of a Working record is `Summary:`, one
   sentence: the goal while unlanded, the outcome when it lands, then frozen. Landed records are never
   backfilled (`docs.freeze`). `task-record` v1 → v2; §Lifecycle check lists unlanded records without one.
4. **Dogfood.** Update wensdev to 5.1.0 (§Update), move Done rows beyond 10 to
   `docs/plan/BACKLOG-done.md`, move changelog days before 2026-09-17 to
   `docs/reference/changelog/2026.md`; run `budget.py` before and after.

Each task: skill `CHANGELOG.md` (`### Artifacts` when a template changes), root `CHANGELOG.md`,
glossary entries for new terms, `uv run --no-python-downloads scripts/check_structure.py` passes.

Out: glossary read in full, trimming folder README `## Landed` tables, `.ignore` for archive dirs
(tool support unverified), moving the `SKILL.md` Retired table, tags or a JSON index, an
index-vs-`Status:` drift check.

## Acceptance

- Fresh skeletons (`dev`, `ops`, `work`; git and `VCS: none`) carry the v4 reading order, pass
  `check_structure.py --guide-repo`, and a second run creates nothing; `budget.py` flags nothing on them
  and does not fail on a repo without `CHANGELOG.md` or a reading order.
- On wensdev after task 4: cold-start read ≤ 35 KB (from ~81 KB), `budget.py` flags nothing,
  `check_structure.py` and `--guide-repo .` pass.

## Result

`budget.py` on wensdev, 2026-12-16: before the update (after tasks 1–3, CONTEXT still v3-style)
87,982 bytes read (~22.0k tokens), flags: 3 changelog days past the window, 32 Done rows; after task 4
33,515 bytes (~8.4k tokens, −62%), no flags. `CHANGELOG.md` read 43.0 K → 3.0 K (days 2026-09-02,
09-09, 09-16 moved to `docs/reference/changelog/2026.md`); `BACKLOG.md` read 16.8 K → 2.4 K (23 Done
rows moved to `BACKLOG-done.md`). The glossary (13.7 K) is now the largest read, out of scope here.
Found on the way: T35 (§Update restamps markers inside frozen records).
