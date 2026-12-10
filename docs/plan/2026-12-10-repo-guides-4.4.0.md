# Plan: repo-guides 4.4.0 — `work` safety rules hold against user-level instructions (T29 close-out)

Status: Shipped (2026-12-10)

Spec: [`../spec/2026-12-10-repo-guides-work-profile-and-skills.md`](../spec/2026-12-10-repo-guides-work-profile-and-skills.md)
(Approved). Backlog row: T29. Target: `repo-guides` 4.3.0 → 4.4.0 (MINOR: a template change
`update` can carry; no repo declares `Profile: work` yet, so no migration file).

## Owner decisions (2026-12-10)

- The five `work` MUST rules join the stricter-applies list: a user-level instruction cannot
  loosen `work.send-gate`, `work.data-boundary`, `work.classify-first`,
  `work.approved-software`, or `work.endpoint-safe`. Raised by the 4.3.0 review
  ([4.3.0 plan](2026-12-10-repo-guides-4.3.0.md) §Results).
- Spec §Phase 3 (`local-resources`, `office-automation`, `outlook-ops`) is parked; finish
  `repo-guides` first.

## Scope

In:
1. `SKILL.md` §Layers: the exception list adds the five `work` MUST IDs.
2. `references/templates.md` `instructions` v6 → v7: the same list in the precedence line, and
   the two pinned one-liners deferred from 4.2.0 gain their `VCS: none` reading
   (`conduct.scratch-not-evidence`, `conduct.task-commit`), worded from `core/conduct.md`.
3. `skeleton.py`: nothing to change if it keeps reading the precedence line and pins verbatim
   from the template; checked by a fresh `work` and `dev` skeleton.
4. ADR 0019 (amends ADR 0012 decision 3; ADRs are never edited) and its `docs/adr/README.md` row.
5. `skills/repo-guides/CHANGELOG.md` 4.4.0, root `CHANGELOG.md`, `metadata.version` 4.4.0.
6. wensdev itself runs `update` to 4.4.0: `CONTEXT.md` `Guide:` (4.1.0 → 4.4.0), `AGENTS.md`
   re-pinned at `instructions` v7. Closes the 4.2.0 plan's wensdev follow-up.
7. BACKLOG: T29's acceptance narrows to the `repo-guides` phases and moves to Done; the three
   skills become a Watching row (trigger: the owner resumes them), each still needing its own
   spec.

Out:
- The 29 other guide repos stay at `instructions` v6; `--guide-repo` reports them as a note
  (behind, same MAJOR), and each takes v7 at its next `update`.
- Windows commands and `@` imports with Windows paths: they need the company machine; they stay
  in `survey.md` "unverified" and `profiles/work.md` `## Open`.

## Open (owner decided 2026-12-10: recommended)

1. **Shape of the precedence line.** Recommended: append the five IDs to the one shared list,
   as `ops.remote-gate` already is in every profile's file (one sentence, same in every repo).
   Alternative: the line names the three core safety rules plus only the repo's own profile's
   (`skeleton.py` fills it per profile); shorter files, but the template line varies by profile
   and `update` must rewrite it per repo.

## Checks

- `uv run --python 3.14 python3 scripts/check_structure.py` → OK.
- `skeleton.py --profile work` and `--profile dev` into fresh dirs: `AGENTS.md` carries the v7
  marker, the new precedence line and suffixes; `--guide-repo` OK; a second run creates 0.
- `--guide-repo` on wensdev: no note for its own Guide or `instructions` marker; on the 29 repos:
  OK, with v6 behind notes only.
- A reviewer agent on the diff (`dev.diff-review`).
