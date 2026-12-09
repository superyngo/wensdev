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
| `conduct.verify-real` | MUST | "Done" or "fixed" is claimed only after checking the real result (the built artifact or running app, the system's own state or log, the filed record), never from a command's exit or green unit tests alone | Working record |
| `conduct.no-secrets` | MUST | No secret (password, token, key, ID, account, or card number) is written to the repo or printed; never guess or brute-force one; name where it is kept and ask the owner | Outside git |
| `conduct.backup-outside-git` | MUST | Before changing anything git does not track (a file outside the repo, a config, a system), back it up and record the backup path | Working record, Event log |
| `conduct.read-only-first` | SHOULD | Diagnose read-only before proposing a change | Working record |
| `conduct.task-close` | SHOULD | Each task ends with its changelog entry, affected docs and indexes updated, and one self-contained commit | Living canonical |

## Why, in one line each

- `record-now`: the next session starts from files, not from this transcript.
- `align-first`: most wasted work is executing a misunderstanding correctly.
- `approve-change`: the human owns the consequences; a reply to a question is not consent.
- `scratch-not-evidence`: scratch is swept; a living document would point at nothing.
- `no-destroy`: a recoverable mistake is a nuisance, an unrecoverable one is an incident.
- `verify-real`: an exit code or a passing test describes the check, not the result.
- `no-secrets`: a repo is copied, pushed, and read by agents; a secret in it cannot be taken back.
- `backup-outside-git`: inside the repo git is the undo; outside it only a backup is.
- `read-only-first`: a change proposed before diagnosis fixes the guess, not the fault.
- `task-close`: a task's changes carried into the next task cannot be reviewed or reverted alone.
