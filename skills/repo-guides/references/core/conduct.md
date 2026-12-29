# Core: conduct (`conduct.*`)

How an agent acts in any repo on this guide. `Leaves` names the lifecycle class
([classes.md](classes.md)) of the record the rule produces, or `none` for a pure constraint.
Every MUST row here is pinned in the repo's instruction file (`docs.instruction-index`).

This guide is the home of every rule a repo relies on: the repo's instruction file is what every
agent working in it reads. User-level instructions are not consulted when these rules are written;
when they contradict one, SKILL.md §Layers says which wins.

| ID | Grade | Rule | Leaves |
|---|---|---|---|
| `conduct.record-now` | MUST | A finding, decision, or follow-up is written to its file in the same turn and the path is stated; nothing is "remembered for later" | Living tracker, Working record, Scratch |
| `conduct.align-done` | MUST | Before proposing execution, state facts, scope, assumptions, unknowns, what done looks like, and how it will be checked, and confirm the user understands them; a request that changes nothing (a question, research, a consult) skips the confirmation | Working record |
| `conduct.approve-change` | MUST | A change (files, config, systems) waits for explicit approval, with three exceptions: a record inside the repo that `conduct.record-now`, or a rule that tightens it, requires; a change inside the repo, undone by git, of a kind the instruction file authorizes (`docs.authorization-list`); and an item sent to another repo under `conduct.route-work`, when the instruction file authorizes sending. No exception covers a deletion, a secret, a push, or a remote connection. Answers to questions are input, not approval; an approved plan covers the steps it lists, and a step outside it, or one that changed, needs its own approval | Working record |
| `conduct.scratch-not-evidence` | MUST | A committed document never cites gitignored scratch; promote the evidence first. With `VCS: none`, a repo document outside `docs/tmp/` never cites `docs/tmp/` | none |
| `conduct.no-destroy` | MUST | No permanent deletion of files, records, or data; move to the OS trash or archive. The one exception is a deletion the owner's instruction names explicitly, never inferred from context, a prior session, or a summary | Scratch |
| `conduct.verify-real` | MUST | "Done" or "fixed" is claimed only after checking the real result (the built artifact or running app, the system's own state or log, the filed record), never from a command's exit or green unit tests alone | Working record |
| `conduct.no-secrets` | MUST | No secret (password, token, key, ID, account, or card number) is written to the repo or printed; never guess or brute-force one; name where it is kept and ask the owner | Outside git |
| `conduct.backup-outside-git` | MUST | Before changing anything git does not track (a file outside the repo, a config, a system), back it up and record the backup path. One exception: appending one approved or authorized line to a service inbox, when the exact line is shown in the reply; removing that line is the undo | Working record, Event log |
| `conduct.task-commit` | MUST | Each task ends with its changelog entry, affected docs and indexes updated, and one self-contained commit (with `VCS: none`, a task's unit is its changelog entry, and its undo is the task snapshot), before the next task starts | Living canonical |
| `conduct.service-inbox` | MUST | If the repo has or reads a service inbox (its own `service-inbox/`, or the one `CONTEXT.md` names): at session start, before other work, if it holds anything besides its `README.md`, list it to the owner, file each item where its truth lives (backlog row, debug record, runbook, area file), merge repeats, and remove each once filed | Living tracker, Working record, Living canonical, Event log |
| `conduct.read-only-first` | SHOULD | Diagnose read-only before proposing a change | Working record |
| `conduct.owner-word` | SHOULD | When the owner says something is already done or confirmed, take it at face value; propose further checking (what, why, its cost) before running any | none |
| `conduct.handoff` | SHOULD | A session that stops with a task unfinished writes its state (decisions and why, what is done and not, key files, attempts that failed) to the task's plan, or to `docs/tmp/<agent>-scratch/` when it has none, and states the path | Working record, Scratch |
| `conduct.report-conflict` | SHOULD | When two repo files disagree on a fact, report both to the owner and ask which holds before acting on either | none |
| `conduct.write-encoding` | SHOULD | A file written through a shell names its encoding: UTF-8 without BOM unless the file's format needs another. Windows PowerShell 5.1 defaults are never relied on (`Set-Content` writes the ANSI code page, `Out-File` and `>` write UTF-16, `-Encoding utf8` adds a BOM); there use `[IO.File]::WriteAllText(<path>, <text>, [Text.UTF8Encoding]::new($false))` | none |
| `conduct.sync-on-touch` | SHOULD | When what a task reads anyway shows that this repo's living record of another location (repo, file store, system) is out of date (a reference, an index row, a tracker; never a frozen record, `docs.freeze`), update the record. Stay on the task: list each at the end of the reply, marked done (an in-repo kind the instruction file authorizes) or proposed, and never read further or poll only to sync. Each is a change under `conduct.approve-change`; one approved but not done this turn becomes a backlog row, one the owner declines is dropped. What that location needs from this session goes by `conduct.route-work` | Living canonical, Living tracker |
| `conduct.route-work` | SHOULD | Work belongs to the repo that owns the file or system to be changed (the host index helps find it, `docs.host-index`; when unclear, or when no repo owns it, tell the owner in the reply). Work for another repo, or a fact it needs, that this session finds, and was not asked to do there, is sent to that repo and not kept as open work here: one line in the service inbox that repo has or reads, else one row in its living backlog, else the reply to the owner; a `nest` receives in its inbox only. Never read another repo only to look for such work; a lesson for a shared skill goes by `docs.note` instead. The item names the source repo, the receiving repo, the date, the finding, and evidence the receiver can open, so it can be picked up without this conversation. Before writing there, read that repo's `AGENTS.md` and `CONTEXT.md` and follow them for how the item is written and committed, though they never relax a core MUST. A backlog row is committed there on its own, with what that repo's rules require; sending never covers a push, which follows that repo's own rules. When a file that commit would touch has uncommitted changes, propose the row in the reply instead. Whether to ask is decided by the sending repo alone: each item waits for approval, unless its instruction file lists sending under `## Authorized without asking`. The reply lists every item, sent or proposed; one not sent this turn is a row here under Awaiting external until it is sent or the owner declines it (`conduct.record-now`). Work here that waits on a sent item keeps only a pointer to it there. Tracked files of a public repo never name or describe a private one: such an item or row says "another repo" and carries evidence with nothing private in it. A repo on another host is reached only on approval (in `ops`, `ops.remote-gate`) | Living tracker, Capture queue |
| `conduct.backup-ledger` | SHOULD | A backup made under `conduct.backup-outside-git` sits beside the original on the same host as `<name>.bak-YYYYMMDD` (`-2`, `-3`… if one exists; never overwrite a backup), or in a sibling `.bak/` directory when the original's directory loads every file in it, unless the owner names another place; a file in the repo that may hold a secret is backed up outside the repo, where the owner names. It is recorded as one line `Pre-change backup: <[host:]path> — YYYY-MM-DD` in the task's plan, debug, or log record, else in its changelog entry. At the tmp sweep, backups whose task's changelog entry is over 30 days old are listed for approval: local ones go to the OS trash; remote ones are checked only inside an approved session and moved to a trash or archive directory on that host, permanent deletion only when the owner's approval names that path as a deletion (`conduct.no-destroy`). A `VCS: none` task snapshot follows procedures §Sweep tmp instead | Working record, Event log |

## Why, in one line each

- `record-now`: the next session starts from files, not from this transcript.
- `align-done`: most wasted work is executing a misunderstanding correctly, and a result with no
  stated "done" cannot be verified; a pure question has nothing to execute.
- `approve-change`: the human owns the consequences; a reply to a question is not consent; what
  git undoes in one command the owner may authorize in advance; a finding held back for approval is
  lost with the session.
- `scratch-not-evidence`: scratch is swept; a living document would point at nothing.
- `no-destroy`: a recoverable mistake is a nuisance, an unrecoverable one is an incident.
- `verify-real`: an exit code or a passing test describes the check, not the result.
- `no-secrets`: a repo is copied, pushed, and read by agents; a secret in it cannot be taken back.
- `backup-outside-git`: inside the repo git is the undo; outside it only a backup is. With
  `VCS: none` every repo file is outside git, and the task snapshot is its backup, added before
  each file's first change.
- `task-commit`: a task's changes carried into the next task cannot be reviewed or reverted alone.
- `service-inbox`: a message no one triages is a message no one sent.
- `read-only-first`: a change proposed before diagnosis fixes the guess, not the fault.
- `owner-word`: re-checking what the owner already confirmed spends their time to doubt them.
- `handoff`: the next session repeats every failed attempt it was not told about.
- `report-conflict`: picking one of two disagreeing files silently spreads whichever was wrong.
- `write-encoding`: a wrong default encoding corrupts every non-ASCII character, and nothing fails
  until someone opens the file.
- `sync-on-touch`: a record of somewhere else goes stale unseen; the session that reads both is
  the cheapest one to notice it, and the one that must not be pulled off its task.
- `route-work`: a task filed in the wrong repo is never seen by the session that could do it, and one
  filed in two is done twice or not at all.
- `backup-ledger`: a backup nobody listed is never removed, and one nobody can find is no undo.
