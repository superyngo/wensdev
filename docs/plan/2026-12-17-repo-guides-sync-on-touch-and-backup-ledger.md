# Plan: repo-guides 5.2.0 — sync on touch and backup ledger (T38)

Status: Shipped (2026-12-17)
Summary: two core SHOULD rules: `conduct.sync-on-touch` keeps this repo's record of another
location current as tasks touch it, and `conduct.backup-ledger` gives pre-change backups a place,
a record line, and a cleanup at the tmp sweep; nest, work, and ops each gain a paragraph.

Backlog row: T38. Owner decisions 2026-12-17:

- A: the core need is updating this repo's own record; sending a fact or request to another
  location when the case calls for it.
- B: the rule sits in core, so every profile (dev included) gets it.
- C: every write outside the repo is asked each time; no advance authorization.
- D: pre-change backup retention is handled in the same release.

## Findings

- `docs.one-home` avoids copies, but progress words in index rows are copies: wenest
  `areas/dev/README.md` called tagy "docs-only so far" after tagy-core reached M20 (2026-12-10).
- `conduct.report-conflict` covers two files of one repo, not a repo and another location.
- `conduct.backup-outside-git` asks for a backup and its path only; §Sweep tmp covered backups
  under `docs/tmp/` alone, so backups beside a config or on an ops host were never revisited.
- Constraints kept: `conduct.approve-change`, `ops.remote-gate` (read-only connections too),
  `work.file-refs` and `work.data-boundary`.

## Steps

1. core/conduct.md: SHOULD `conduct.sync-on-touch` and SHOULD `conduct.backup-ledger`, each
   with a Why line. A changed MUST text was rejected: it would make the release MAJOR.
2. procedures §Sweep tmp: inventory, classify, execute, and checklist cover `Pre-change backup:`
   lines (a new key: `Backup:` is the `docs.backup-destination` line); each sweep records what it
   settled.
3. profiles: nest (index rows hold stable facts; weekly rewrite checks them with local reads),
   work (requests only to a linked repo's inbox), ops (no connection to sync; remote backups only
   inside an approved session).
4. SKILL.md 5.2.0 with router rows; skill and root changelogs; this plan; BACKLOG T38.

## Checks

- `scripts/check_structure.py` passes; skeletons for nest, ops, work pass `--guide-repo`.
- Reviewer agent on the diff: no blocker; S1–S8 and N1–N3 applied (remote backups moved, not
  deleted; `Pre-change backup:` key; sweep settles each path once; record falls back to the
  changelog entry; declined sync items dropped; living records only; no overwrite of a backup;
  work inbox write named as the one exception; nest check is a cadence task).

Out of scope: re-pinning adopting repos to 5.2.0, and fixing the wenest tagy row.
