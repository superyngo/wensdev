# Core: conduct (`conduct.*`)

How an agent acts in any repo on this guide. `Leaves` names the lifecycle class
([classes.md](classes.md)) of the record the rule produces, or `none` for a pure constraint.
Every MUST row here is pinned in the repo's instruction file (`docs.instruction-index`).

| ID | Grade | Rule | Leaves |
|---|---|---|---|
| `conduct.record-now` | MUST | A finding, decision, or follow-up is written to its file in the same turn and the path is stated; nothing is "remembered for later" | Living tracker, Working record, Scratch |
| `conduct.align-first` | MUST | Before proposing execution, state facts, scope, assumptions, and unknowns, and confirm the user understands them | Working record |
| `conduct.approve-change` | MUST | A change (files, config, systems) waits for explicit approval of that action; answers to questions are input, not approval; approval does not carry to the next action | Working record |
| `conduct.scratch-not-evidence` | MUST | A committed document never cites gitignored scratch; promote the evidence first | none |
| `conduct.no-destroy` | MUST | No permanent deletion of files, records, or data; move to the OS trash or archive | Scratch |
| `conduct.task-close` | SHOULD | Each task ends with its changelog entry, affected docs and indexes updated, and one self-contained commit | Living canonical |

## Why, in one line each

- `record-now`: the next session starts from files, not from this transcript.
- `align-first`: most wasted work is executing a misunderstanding correctly.
- `approve-change`: the human owns the consequences; a reply to a question is not consent.
- `scratch-not-evidence`: scratch is swept; a living document would point at nothing.
- `no-destroy`: a recoverable mistake is a nuisance, an unrecoverable one is an incident.
- `task-close`: a task's changes carried into the next task cannot be reviewed or reverted alone.
