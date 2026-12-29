# Service inbox

Pointers to experience from other projects that may change a skill, and other messages to this
repo, waiting for triage. Capture queue: only this README is tracked, everything else here is
gitignored, because this repo is public and the source projects may be private. It therefore
exists on one machine only; the lessons themselves live in their source project.

## Writing

One line per message in `SERVICE-INBOX.md`, added after the owner approves it:

`- YYYY-MM-DD [<source project>] <file path and lesson numbers> → <target skill>: <what it asks>`

- Write the lessons in the source project (its `docs/note/`), each with a `Proposed` line. Send
  the pointer, never a copy. Once the line is in, the lesson's line becomes `Sent (YYYY-MM-DD)`, so
  it is not sent again after triage removes the line here.
- The `harvest-lessons` skill runs this from the source project.
- Never write secrets.

## Triage

At session start, before other work, if `SERVICE-INBOX.md` holds any line:

1. List the lines to the owner and evaluate the lessons at their source.
2. Open a row in [`docs/plan/BACKLOG.md`](../docs/plan/BACKLOG.md) for what is taken in. Tracked
   files describe a private project anonymously, and hold no concrete detail of a local environment
   (host, user or account names, machine paths, addresses) taken from a lesson: state it generically.
   Names of public repos and made-up examples may stay (owner, 2026-12-29).
3. Remove the line once every lesson it names is filed or declined.
4. Propose the outcome for each lesson (`Absorbed` or `Declined`, replacing `Sent`) to the source
   project; its note changes only with the owner's approval.

### Consolidate, never only append

Every triage also reviews the skills it touches (owner, 2026-12-25). The plan shown to the owner covers:

- **Keep the best, retire the rest.** Weigh each lesson against the rules already there: merge what
  overlaps, correct what is wrong, and retire what is out of date or superseded, whether it stands in
  the skill or in the inbox. Name each retirement and its reason.
- **Signal over noise.** Each skill touched ends with the same signal-to-noise ratio or a better one. A
  lesson earns its place by changing what an agent does; prefer sharpening a rule to adding one.
- **Load only what the task needs.** `SKILL.md` stays a router; what only some tasks need goes to
  `references/`, linked from the step that needs it
  ([skill-anatomy.md](../docs/reference/skill-anatomy.md)).
- **Restructure when needed.** If a skill has outgrown its scope or its parts load for different tasks,
  propose reorganizing or splitting it.
