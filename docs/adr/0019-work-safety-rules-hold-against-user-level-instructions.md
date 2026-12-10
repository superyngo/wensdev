# 0019 — The `work` MUST rules hold against user-level instructions

Date: 2026-12-10

## Context

ADR 0012 decision 3 lets user-level instructions win a contradiction with a repo's guide, except
for the safety rules `conduct.no-destroy`, `conduct.no-secrets`, `conduct.backup-outside-git`,
and `ops.remote-gate`, where the stricter applies. `repo-guides` 4.3.0 added the `work` profile,
whose five MUST rules guard an employer's data and machine: `work.send-gate`,
`work.data-boundary`, `work.classify-first`, `work.approved-software`, `work.endpoint-safe`.
The 4.3.0 review found that a looser personal prompt could switch them off.

## Decision

The five `work` MUST rules join the stricter-applies list. This amends ADR 0012 decision 3; the
rest of ADR 0012 stands. The list stays one shared sentence in every repo's `AGENTS.md`
(`instructions` template v7), as `ops.remote-gate` already is in non-ops repos.

## Alternatives rejected

- **Leave the list as it was.** A personal prompt could send mail, move company data, or install
  software that the company's policy forbids, without anyone choosing to.
- **A per-profile list** (core three plus the repo's own profile's rules). Shorter files, but the
  template line would vary by profile, and `skeleton.py` and `update` would rewrite it per repo.

## Consequences

- `repo-guides` 4.4.0: `SKILL.md` §Layers and the `instructions` template v7.
- Repos at v6 show a behind note in `--guide-repo` and take v7 at their next `update`.
