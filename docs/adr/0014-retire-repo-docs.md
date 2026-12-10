# 0014 — `repo-docs` is retired

Date: 2026-12-10

## Context

ADR 0008 froze `repo-docs` beside its successor `repo-guides` and let repos move when their owner
chose. T24 moved the last 24 repos in `~/repos`; with wenest, macmini-ops and wens-tui-lab already
on `repo-guides`, no repo declares or follows `repo-docs` any more. The skill still loads as a
live guide, though: its description invites agents to use it for any documentation question, and
`CONTEXT.md`, `README.md`, `slow-down` and `wens-dev-principles` still name it as serving
unmigrated repos.

Frozen records across many repos still cite `repo-docs <n>` principle numbers. Those citations must
stay resolvable.

## Decision

1. **`repo-docs` is retired.** No repo uses it and none may adopt it; new and existing repos use
   `repo-guides`.
2. **Its files stay, read-only, as the reference for old citations.** The description says it is
   retired and that it is read only to resolve a `repo-docs <n>` citation; its `guide`
   capability serves only that lookup. [from-repo-docs.md](../../skills/repo-guides/references/migrations/from-repo-docs.md)
   stays as the map from principle numbers to `repo-guides` rule IDs.
3. **Removing `skills/repo-docs/` is a separate step** that waits until the owner names that
   removal explicitly. Once removed, `from-repo-docs.md` alone resolves old citations.
4. **Live pointers say "retired", not "frozen, still serving"**: `CONTEXT.md`, `README.md`,
   `slow-down`, `wens-dev-principles`. Historical ADRs, specs, plans and changelogs are frozen
   records and are left as written.

## Alternatives rejected

- **Remove the skill now.** Permanent deletion needs the owner to name it, and the files are the
  only full text behind `repo-docs <n>` citations until `from-repo-docs.md` is judged sufficient.
- **Leave it frozen as is.** Its description keeps triggering it as a live guide, so agents could
  apply a superseded layout.

## Consequences

- An agent that meets a `repo-docs <n>` citation reads `from-repo-docs.md` first, the frozen
  skill text second.
- BACKLOG gains no new row: the removal is an owner decision, recorded here, not scheduled work.
