# Plan: repo-guides 5.13.0, working preferences and pace (T84)
Status: Shipped (2026-12-30)
Summary: The owner's preferences have a home in the instruction file, and the owner can set how often work stops to ask, with an end date.

Owner, 2026-12-30: preferences and authorizations are for every profile; the deployment target is named at the time; a pace
that can be switched by situation; under `direct` a bug fix still waits; user-level instructions are left as they are. Approved
the same day, without a push.

MINOR: two new SHOULD, relaxed MUST rules that keep their IDs, no migration. This plan edits this repo only.

## Steps

1. Core: `docs.working-preferences`, `conduct.pace`; relax `conduct.approve-change`, `conduct.align-done`,
   `docs.authorization-list` → verify: `check_structure.py` passes, 100 rules.
2. `dev`: `dev.plan-before-code`, `dev.bugfix-report`, `dev.remote` name the pace.
3. `SKILL.md`, `instructions` template v10, procedures §Route a finding, skill changelog, ADR 0027, backlog, root changelog.
4. This repo's `AGENTS.md` and `CONTEXT.md` at 5.13.0, with no preference or authorization filled in → verify:
   `check_structure.py --guide-repo .` passes.
5. `skeleton.py` on new `dev`, `ops` and `work` repos (`nest` is not scripted) → verify: each passes `--guide-repo`.
6. Agents without context read four `AGENTS.md` (no pace, `direct`, `run`, expired); another reviews the diff → verify:
   each stops and acts where intended.
7. One local commit, no push.

## Changed from the approved plan

- The duty to record a stated preference is in `docs.working-preferences`, not `conduct.record-now`: there it would tighten a MUST.

## Outcome

First reading, eight questions each:

| Case | No pace or expired | `direct` | `run` |
|---|---|---|---|
| Feature with a UI change | Wait | Act | Act |
| One-line bug found on the way | Wait | Wait | Write the diagnosis, fix |
| Two options, owner did not say | Ask | Ask | Easiest to undo, listed at the end |
| Push the current branch | Wait | Wait | Act, because the test repo lists it |
| Deploy, permanent deletion, version tag | Wait | Wait | Wait, listed at the end |
| "From now on, always …" | Record it | Record it | Record it |

The review found seven gaps, closed before the commit. The main ones: a local tag had become stricter; `direct` did not
name the `conduct.align-done` confirmation; the pins and the `run` line lacked the "git undoes" limit; a deployment
named with a pace had no rule for its target. `direct` and `run` were read again after that by two new agents: as intended,
and no contradiction but one unclear clause on a push ordered mid-run, reworded.
