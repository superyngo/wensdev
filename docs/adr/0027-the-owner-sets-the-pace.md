# 0027 — The owner sets the pace, and it expires

Date: 2026-12-30

## Context

`repo-guides` had no home for how an owner wants work done in a repo when it is not a decision (when to pause, how to
report). It also asked at one fixed rate: every change waited, however busy the owner was, and a push or a deployment could never
be authorized in advance. The owner asked for preferences that can change at any time, and for a pace that can be
switched by situation, up to "go to the end without asking" (T84).

## Decision

1. **Preferences are dated lines in the instruction file**, under `## Working preferences` (`docs.working-preferences`). They
   never relax a rule.
2. **`conduct.pace` has three values:** `normal`, `direct` (no mock-up, no wait for plan approval; a bug-fix report still
   waits), `run` (align once, then no questions until one named goal is done).
3. **Only the owner sets a pace, and it ends by itself:** with the task, or on a date. A line without a date means `normal`.
4. **A pace covers only in-repo changes git undoes.** A push of the current branch or a deployment is listed under
   `## Authorized without asking`, or named when the pace is set.
5. **Both are core**, for every profile. `ops.remote-gate` and the `work` MUST rules hold at any pace.

## Alternatives rejected

- **A gitignored preferences file.** It is absent from clones and worktrees, has no history, and needs a backup before each edit.
- **A pace with no end.** A forgotten one leaves the agent unasked for weeks, and nobody notices until something is wrong.
- **The agent choosing the pace.** A guess that the owner is busy is not consent.
- **More than three values.** Each needs its own list of what still waits, and nobody would remember them.
- **`direct` also fixing bugs unasked.** A fix for a misjudged cause is the work most often thrown away (owner, 2026-12-30).
- **Adding preferences to `conduct.record-now`.** That tightens a MUST, which is a new ID and a MAJOR version.

## Consequences

- `repo-guides` 5.13.0; other repos get it from their own `update`, and stay at `normal` with nothing new authorized.
- A repo with `VCS: none` has no pace.
- User-level instructions that demand approval still win over a pace written in a repo (ADR 0012).
- Mock-ups skipped under a pace fall behind the code; each time leaves a backlog row.
