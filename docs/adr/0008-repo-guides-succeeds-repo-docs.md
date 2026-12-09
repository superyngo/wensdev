# 0008 — `repo-guides` succeeds `repo-docs`: each profile ships layout and conduct together

Date: 2026-12-09

## Context

`repo-docs` (ADR 0003–0006) tells a repo where records live and how they age. It says nothing
about how an agent should behave in that repo: principle 3 sends conduct to the agent
instruction file and stops there. Each repo therefore wrote its own conduct from scratch. The
operations repo the `ops` profile was built from grew a 130-line `AGENTS.md` whose safety gates
(remote-action approval, per-command elevation, scope boundaries, security-tool avoidance) are
generic, and whose records (debug notes, playbooks, backlog rows) are exactly what the profile
lays out — but nothing ties a rule to the record it produces.

`repo-docs` also carries the cost of its history: principles are numbered, so a reorder repoints
citations in frozen records across repos (ADR 0003 kept a permanent alias for that reason);
the profile registry is restated in two files; and a new profile section means editing every
profile.

## Decision

1. **A new skill, `repo-guides`, beside `repo-docs`.** A repo opts in with a
   `Guide: repo-guides v<N>` line in `CONTEXT.md`. `repo-docs` is left as is, gains a pointer,
   and stops growing; repos move when their owner chooses.
2. **Each profile gives both layout and conduct, paired.** Every conduct rule names the record
   class it leaves; every record class lists the rules that write it.
3. **Index-style instruction files.** A target repo's `AGENTS.md` / `CLAUDE.md` is an index:
   entry point, `Guide:` and `Profile:`, "follow the profile conduct", then one line per
   repo-specific rule linking `docs/reference/` or an ADR. Facts never live in it.
4. **Built for extension.** Rules carry stable slug IDs (`docs.status-line`), never renumbered or
   reused; retired IDs map to successors. One profile registry. Profile sections are required or
   optional, and an absent optional section means "core applies". Templates carry a version
   marker. A breaking change bumps `v<N>` and ships a migration note.
5. **`dev` conduct stays brief** and links `wens-dev-principles` for debugging and agents.

## Alternatives rejected

- **Upgrade `repo-docs` in place.** Renaming numbered principles to slugs would repoint every
  `repo-docs <n>` citation in frozen records across many repos, the very cost ADR 0003 avoided.
- **Put conduct in `wens-dev-principles`.** Its domains are engineering practice; conduct that
  must match a repo's records belongs with the layout that defines them.
- **Keep conduct entirely per repo.** The duplication and drift this ADR starts from.

## Consequences

- Two skills cover repo documentation for a while; their descriptions state which repos each
  applies to (`Guide: repo-guides` or new repos vs. the rest).
- `repo-docs` BACKLOG items are retargeted: T4 (template markers) lands in `repo-guides` v1 as
  markers only; T10 (machine-written intake) is designed in `repo-guides`.
- `scripts/check_structure.py` gains a check for unique rule IDs and resolvable record pairings.
- Spec: [`docs/spec/2026-12-09-repo-guides-skill.md`](../spec/2026-12-09-repo-guides-skill.md).
