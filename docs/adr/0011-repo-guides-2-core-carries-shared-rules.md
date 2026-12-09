# 0011 — repo-guides 2.0.0: core carries the rules every profile shares

Date: 2026-12-09

## Context

`repo-guides` 1.x grew its profiles one at a time. `ops` came from one repo's `AGENTS.md` and
`nest` from the `repo-docs` `life` profile. The same rule ended up in several profiles: "verify the
real result" in `dev` and `ops`; "no secrets" in `ops` and `nest`; "back up first" in `ops` and
in wenest's home-file rules. `dev` had no rule about secrets at all. BACKLOG T10 also needed new
`nest` rules from `~/wenest`: a service inbox, reusable tools, and repo skills. The owner asked to
make core robust before settling the profiles. Reviewing the profiles side by side turned up
these rules as shared.

## Decision

1. Core conduct gains four rules: `conduct.verify-real`, `conduct.no-secrets`, and
   `conduct.backup-outside-git` (all MUST), plus `conduct.read-only-first` (SHOULD). The six
   profile rules they replace are retired, each naming its successor.
2. Core docs gains four rules:
   - `docs.tools` (SHOULD): every profile keeps its tools in root `scripts/`. A profile without
     a build uses only what the host OS provides.
   - `docs.repo-skills` (CONSIDER): repo routines live in `.agents/skills/`, indexed in
     `CONTEXT.md`.
   - `docs.service-inbox` (CONSIDER): the shape of a machine intake queue.
   - `docs.one-home` (SHOULD): a fact has one home; other places link to it.
3. `ops.service-inbox` and `nest.service-inbox` are MUST. Each profile can use the inbox on its
   own. A repo may read another repo's inbox if it names that inbox in its `CONTEXT.md`.
4. `nest` retires `INBOX.md`; `service-inbox/` is its one intake. `incubator/` gets the fledge
   procedure.
5. This is MAJOR (2.0.0) and ships `migrations/v1-to-v2.md`. No repo declared
   `Guide: repo-guides` when it landed.

## Alternatives rejected

- **Keep the duplicates in the profiles.** The same rule would drift in wording across
  profiles, and `dev` would stay without a secrets rule.
- **Session-start triage as a core MUST.** Every `dev` repo would have to pin a rule that never
  applies to it.
- **`bin/` for `ops`/`nest`, `scripts/` for `dev`.** It would need no moves. The owner chose one
  folder name, so an agent finds tools in the same place in any repo.
- **Shell or standard library only for no-build profiles.** Too strict for hosts that ship more.
  The owner chose "what the host OS provides".

## Consequences

- Rule count 53 → 57. The `instructions` template goes to v3, adding three pins.
- `~/wenest` migrates from `repo-docs` `life` to 2.0.0: `bin/` → `scripts/`, `INBOX.md` retired.
  `~/repos/1min-daily` updates its `inbox-add` path. `~/repos/macmini-ops` maps its inbox line
  to `ops.service-inbox` when it adopts the guide (BACKLOG T11).
- BACKLOG T18 still reviews the remaining conduct points: confirmations at face value, and the
  rest of the home-file rules.
