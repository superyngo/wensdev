# 0015 — repo-guides core works without a VCS

Date: 2026-12-10

## Context

Every repo-guides rule assumed git: a task ends in a commit, scratch is gitignored, and git is the
undo that lets the owner authorize kinds of change in advance. A company work machine may not
allow git, or the repo may have to sit in a synced folder where a live `.git` is corrupted by
concurrent sync. Such a repo could not comply with repo-guides at all. Spec
`docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` decisions 4, 5, 26, 27 (T29).

## Decision

1. **VCS is optional in every profile.** `CONTEXT.md` carries `VCS: git` or `VCS: none` from the
   survey (`docs.vcs`); an absent line means git.
2. **Rule IDs are kept.** Each git-worded rule gains a `VCS: none` variant in place
   (`conduct.task-commit`, `conduct.scratch-not-evidence`, `conduct.backup-outside-git`,
   `docs.tmp`, `docs.service-inbox`, `docs.authorization-list`, class `Outside git`). A compliant
   git repo stays compliant, so the release is MINOR (repo-guides 4.2.0).
3. **With `VCS: none`, the undo is the task snapshot:** a copy of each document a task changes,
   made before its first change, under `docs/tmp/snapshots/`. The task's unit is its changelog
   entry. Snapshots skip `Outside git` material, are Backup for 30 days after the task's
   changelog entry, then Stale, and leave as one batch on one approval.
4. **No authorization list without git:** nothing is undone by git, so
   `## Authorized without asking` stays absent.

## Alternatives rejected

- **Require git.** Excludes machines where it is not allowed.
- **New rule IDs for the variants.** The rules keep their meaning for git repos; new IDs would
  force every repo to re-pin for no change in behavior.
- **Snapshots as plain Backup class.** Never stale by age, so they pile up and need approval one
  by one.

## Consequences

- An agent reads `VCS:` before any git step.
- `scripts/skeleton.py --vcs none` writes no `.gitignore`; `check_structure.py --guide-repo`
  accepts only `git` or `none`.
