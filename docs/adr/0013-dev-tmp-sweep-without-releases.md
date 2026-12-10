# 0013 — A dev repo that cuts no releases sweeps `docs/tmp/` monthly

Date: 2026-12-10

## Context

`docs.tmp` sweeps at the profile's cadence, and the dev profile's cadence was "after each release
is cut". A dev repo that cuts no releases had no cadence at all. The T24 migration found five
such repos, each with its own line in `CONTEXT.md`: wensdev and bento monthly, house-listings
weekly, sshdr at each upstream sync, wenskills "periodically" (BACKLOG T28).

## Decision

- The dev profile names a fallback: a repo that cuts no releases sweeps at its first session of
  each month. `repo-guides` 4.1.0 (MINOR: a new default, no rule ID changes).
- A repo that wants a different cadence states it with an `Overrides: docs.tmp` line and its
  reason. house-listings (weekly) and sshdr (each upstream sync) do so; wenskills adopts the
  monthly default.

## Alternatives rejected

- **Leave each repo's own line, no Overrides.** The cadence would stay outside the guide, and the
  deviation would not show in the instruction file.
- **Weekly fallback (as `ops`).** A dev repo without releases has less scratch churn than a
  running system; monthly matches the two repos that already chose one.
