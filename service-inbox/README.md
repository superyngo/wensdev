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
   files describe a private project anonymously.
3. Remove the line once every lesson it names is filed or declined.
4. Propose the outcome for each lesson (`Absorbed` or `Declined`, replacing `Sent`) to the source
   project; its note changes only with the owner's approval.
