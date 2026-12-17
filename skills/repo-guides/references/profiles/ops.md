# Profile: ops

## Applies when

The repo exists to run existing systems: hosts, services, accounts, patches, compliance. No
build, no releases; work happens in maintenance windows and often waits on other owners.

## Layout

| Folder | Class | Holds |
|---|---|---|
| `reference/` | Living canonical | Inventory, responsibility matrix (who owns what, what you may touch), one runbook per system, index of any external evidence store |
| `spec/` | Working record | Design for a major change (migration, platform upgrade) |
| `plan/` | Working record | Evaluation, then the method of procedure (MOP): scope, open decisions, steps, rollback, execution log appended during the window |
| `plan/BACKLOG.md` | Living tracker | Open work, plus a `## Recurring` section for duties (weekly report, stand-up) |
| `plan/<ROLL-UP>.md` | Living tracker | Undated status roll-up that only links backlog rows and records |
| `debug/` | Working record | Incidents and root cause, evidence described |
| `audit/` | Working record | CVE responses, compliance scans, account reviews |
| `note/` | Living canonical | Expected: tool and platform behavior that holds on any host |
| `service-inbox/` | Capture queue | Optional (`docs.service-inbox`): messages from the services this repo runs, gitignored except `README.md` where VCS is git; or none, reading the inbox `CONTEXT.md` names |

A plan goes `In progress` when its first step runs in production and freezes at `Shipped`. Each
execution-log entry names time, host, who ran it, the approval, the privilege used, and the
trail left on the host (marker, backup path). A MOP that will recur becomes a runbook.

`conduct.sync-on-touch` never opens a connection: drift between a system and `reference/` seen
in an approved session becomes a reference fix or a backlog row. A backup on a remote host
(`conduct.backup-ledger`) is checked and moved only inside an approved session
(`ops.remote-gate`).

## Conduct

| ID | Grade | Rule | Leaves | Tightens |
|---|---|---|---|---|
| `ops.remote-gate` | MUST | Before any remote connection or file transfer, read-only included, report target and owner, the exact commands or files, and the risk; wait for approval | Working record | `conduct.approve-change` |
| `ops.scope` | MUST | Stay inside the responsibility matrix: on another owner's layer, read-only diagnosis only; never list or read other people's home directories or `/root` | none | — |
| `ops.elevate-per-command` | MUST | Never log in as root; elevate per command with `sudo`, never `su`; no `sudo` on another owner's layer without approval of that command | Working record | — |
| `ops.security-tooling` | MUST | Never transfer binaries or unknown scripts without approval; avoid patterns endpoint security flags (bursts of connections, obfuscated one-liners, many subprocesses); never paste malware samples, describe them | none | — |
| `ops.dry-run` | SHOULD | Use the tool's preview or dry-run mode where it has one | Working record | — |
| `ops.follow-playbook` | SHOULD | Execute from the written MOP or runbook; a deviation edits the step first | Working record, Living canonical | — |
| `ops.pilot-then-batch` | SHOULD | Run on one host first; corrections edit the steps before the batch | Working record | — |
| `ops.human-console` | SHOULD | Steps that need a console, GUI, or another person's hands go to the human as exact instructions; the pasted output goes in the log | Working record | — |
| `ops.no-remote` | SHOULD | No git remote is added; history stays on the host, backed up per `docs.backup-destination` | none | — |

## Cadences

- Session start, before other work: the service inbox (`conduct.service-inbox`).
- First session of each week: tmp sweep, BACKLOG review (re-check Pending verification against
  the window calendar), lifecycle check (missing `Status:`, executed plans still `Draft`).
- Window close-out: plan `Status:`, its index row, the BACKLOG row, `CHANGELOG.md`, the roll-up.

## Decision scope

- **Never an ADR:** commands, install methods, tool choice, step order, window timing, thresholds.
- **ADR:** approval and safety gates, the responsibility split with other teams, the doc system
  and its language, architecture direction for a system.

## Changelog & commits

No versions: `## [Unreleased]` with `### YYYY-MM-DD` days, recording actions on systems as well
as doc changes (host, action, outcome, backlog ID). Prefixes: `ops(<system>):` for an executed
change and its record, `docs(<folder>):` for documentation only. Days older than 90 days move at
the tmp sweep (`docs.changelog-window`).

## Mistakes

- A plan executed while it reads `Draft` (`docs.status-line`).
- A lesson written into the plan while the runbook step stays wrong (`docs.route-finding`).
- An ownership fact only in a plan, not in the responsibility matrix (`docs.route-finding`).
- Blocked-on-another-team rows kept in Open instead of Awaiting external (`docs.backlog`).
