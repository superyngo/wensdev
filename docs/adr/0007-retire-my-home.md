# 0007 — Retire `my-home`; the life base becomes the one assistant entry point

Date: 2026-12-09

## Context

`my-home` (spec `docs/spec/2026-11-20-my-home-skill.md`) made the OS home agent-managed: a
`~/Docs` notebook with its own INBOX, TODO, MAP, and weekly round, steward guidance in
`~/AGENTS.md`, and a whitelisted git repo at `~`. It was piloted on macmini on 2026-11-20.

By 2026-12-08 the owner had three inboxes (`~/Docs/INBOX.md`, `~/life/INBOX.md`, and
`~/life/service-inbox/`), two weekly rounds, and two places that indexed the same repos and
drives. The notebook saw one journal entry after init. Meanwhile `~/life` had grown into the
place every cross-cutting task actually went: it indexes the repos and file stores, holds the
service inbox, and keeps the shared `bin/`. Its name no longer described that role (BACKLOG T10).

## Decision

1. **`my-home` is removed** from `skills/`, the skill tables, and the plugin description. The
   macmini home files it installed were moved to the OS trash on 2026-12-09, after their facts
   were lifted: the home map and steward safety rules into the life base
   (`docs/reference/home-map.md`, its `CLAUDE.md`), and the untracked "no backup" finding into
   macmini-ops BACKLOG B24.
2. **One entry point, not a global one.** The life base is the owner's convenient front door
   for anything cross-cutting; it is not loaded by every session. Other repos keep their own
   entry points.
3. The base is renamed `~/life` → `~/wenest` and gains an `incubator/` for projects not yet
   ready to be their own repo, with guidance for when to spin one out ("fledge"). That is the
   base's own decision (its ADR 0004). The `repo-docs` profile follows later, as a generic
   `nest` profile, once the new layout has run a while (BACKLOG T10).

## Alternatives rejected

- **Keep `my-home` and fold the life base into `~/Docs`.** The life base is a `repo-docs` repo
  with areas, ADRs, and a changelog; `~/Docs` deliberately took none of those rules. Merging
  would rebuild the life base inside a weaker container.
- **Keep both, split by scope** (home files in `~/Docs`, everything else in the life base). The
  split was the source of the duplicate inboxes and rounds; home-file chores are a handful of
  rules, which fit in one `CLAUDE.md`.

## Consequences

- The spec stays as a frozen record, marked `Retired`. The skill's files stay in git history;
  two pieces are flagged for reuse: the template-version marker with hunk-by-hunk `update`
  (BACKLOG T4) and the table of how each agent treats a session started at `~` (BACKLOG T10).
  The latter is unverified for current agent versions and must be re-checked before it is
  taught.
- `~` is no longer a git repo, so the `git clean` / `reset --hard` guard for `$HOME` is moot.
- The agm source clone (`~/.local/share/agm/source/wensdev`) picked up this commit on its own,
  and the `~/.omp` and `~/.claude` skill links were gone with it; the one dangling link left,
  `~/.local/share/agm/skills/my-home`, was moved to the OS trash.
