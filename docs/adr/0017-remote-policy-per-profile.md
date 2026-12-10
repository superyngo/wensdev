# 0017 — Remote policy is set per profile

Date: 2026-12-10

## Context

Whether a repo has a remote was never stated. dev repos push to GitHub; ops and nest repos hold
host facts and personal records that should not leave the machine. A repo with no remote keeps
its history on one disk, which a lost or reimaged machine loses with the files. Spec
`docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` decisions 6, 7, 24 (T29).

## Decision

1. **Each profile states its remote policy as a SHOULD:** `dev.remote` (has a remote it pushes to;
   pushing still waits for approval), `ops.no-remote`, `nest.no-remote` (no remote is added).
   A standing deviation is an `Overrides:` line.
2. **A repo with no remote names a backup destination** in `CONTEXT.md` `Backup:`, or
   `Backup: none — <reason>` (`docs.backup-destination`). With git it backs up by copy or
   `git bundle`; its live `.git` never sits in a synced folder.

## Alternatives rejected

- **A core rule.** dev differs from ops and nest, and a profile cannot relax core.
- **"Git means no backup is needed."** Git history on the same disk is lost with the files.
- **A synced `.git`.** Concurrent sync corrupts the repository.

## Consequences

- Repos that differ pick this up at their next `update`: wenlinks (ops, has a remote) takes an
  `Overrides: ops.no-remote` line or drops the remote; wenest, macmini-ops, and pg-shared add a
  `Backup:` line.
