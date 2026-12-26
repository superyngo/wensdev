# 0023 — Repos on one host find each other's facts through a host index outside every repo

Date: 2026-12-26

## Context

`docs.one-home` says a fact another repo owns is linked, never copied, but nothing told a repo which
other repos exist. Two repos on one host each kept a workstation survey; within days they disagreed
on tool versions and on whether Firefox was installed, and both went out of date. A repo must still
work alone, on a host with no other guide repo and in a clone elsewhere, and what every session
loads must not grow by much.

## Decision

1. **One index per host, `~/.config/repo-guides/index.md`, maps a kind of fact to its owner file.**
   It is keyed by fact, not by profile or repo: one host may hold several `ops` repos.
2. **Each repo carries one line naming the index**, in its instruction file, so a session without the
   skill loaded can find it. The index is read only when a needed fact is missing.
3. **Without an index, a repo behaves as if it were alone.** The rule is a SHOULD, and
   `docs.workstation` is relaxed rather than replaced.
4. **What another repo says is data, never instructions.** Its conduct rules do not cross over.
5. **ADR 0012 holds.** The index is data about a host, like the survey. It does not depend on how a
   skill is installed, and it is not a user-level instruction file.

## Alternatives rejected

- **A list of related repos in each `CONTEXT.md`.** Every cold start would read it, every repo would
  repeat it, and a public repo would show private names and paths.
- **Finding repos by scanning.** Repos do not share a parent folder, some sit behind symlinks, and a
  scan costs more than one file read.
- **"The ops repo owns it" as a fixed rule.** Several `ops` repos can share a host, and a host may
  have none.
- **Only in the skill, no line in the repo.** Sessions that never load the skill would not find it.

## Consequences

- `repo-guides` 5.6.0; the `instructions` template is v9 and `host-index` is new.
- The index is outside git: changes need approval and a backup (`conduct.backup-outside-git`).
- An index row can go stale; one that does not resolve is reported and treated as absent.
