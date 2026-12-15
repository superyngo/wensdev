# Profile: ops

## Applies when

The repo exists to run existing systems: hosts, services, accounts, patches, compliance. It
holds what the systems are, how they are operated, and what was done to them. It has no build
and no releases, and work happens in maintenance windows and on other people's schedules.
Compared with `dev`: there are no versions, the procedures change as the systems teach you, and
much of the work waits on other owners.

## What each folder holds

| Folder | Holds |
|---|---|
| `reference/` | The inventory (hosts, addresses, roles), the responsibility matrix (who owns what, what you may touch), one runbook per system with numbered procedure sections, host-specific facts, and an index of any external evidence store |
| `spec/` | Design for a major change: a migration, a platform or middleware upgrade |
| `plan/` | The method of procedure (MOP) for one operation: scope and host table, open decisions, steps, rollback, report form, and an execution log appended during the window. Also evaluations that precede a MOP, `BACKLOG.md`, and status roll-ups |
| `debug/` | Incidents and root-cause analysis, with captured evidence |
| `audit/` | CVE responses, compliance scans and self-checks, account reviews, point-in-time inventories |

A plan's `Status:` moves to `In progress` when its first step runs in production, not when
it is finished. While it is `In progress`, the execution log is appended; at `Shipped` it
freezes. Anything learned during the window is routed out of the plan per principle 24 before
it freezes.

Plan contents:

- **Evaluation first, when the change is uncertain.** Options, risks, read-only pre-checks, and
  the owners' answers may go in their own record before the MOP. When the MOP is written, the
  evaluation closes as `Superseded by <path to the MOP>`; if the change is dropped, `Abandoned`.
- **Open decisions in one section,** answered in one reply. Each answer is copied into the
  record verbatim, with its date and who gave it, before the step it governs runs.
- **Pilot, then batch.** Steps run on one host first. A correction learned on the pilot edits
  the steps before the remaining hosts run, so the batch follows the written procedure.
- **Each execution-log entry** is headed with time, host, who ran it (the agent, or a person who
  pasted the output back), the approval it ran under, and the privilege used (read-only,
  `sudo`). It cites the trail left on the host (a `logger` marker, the backup path, the auth log
  lines) so the record and the host's own logs can be matched.
- **A MOP that will recur** on other instances is generalized into a `reference/` runbook once it
  ships; the plan links the runbook and freezes.

A **status roll-up** (stand-up or weekly-report preparation) is a living, undated file in
`plan/` beside `BACKLOG.md`. It only links into backlog rows and records and holds no item of its
own; work that is not tracked here stays out of it. It is rebuilt from `CHANGELOG.md` and
`BACKLOG.md`.

Finding routing (principle 24), ops additions:

- A finding that changes who owns something or who may touch it edits the responsibility matrix
  in `reference/`. If it changes an approval gate, it is also an ADR.
- Malware samples (web shells, exploit strings, IOC payloads) are described in prose in
  `debug/` and `audit/`, never pasted, even defanged: endpoint security on the workstation
  quarantines the document. Keep samples outside git and cite a hash.

Conduct gates belong in the agent instruction file, which links the responsibility matrix in
`reference/` (principle 3). The file covers each kind: alignment before execution, approval
before remote access or file transfer, endpoint-security guardrails, the privilege rules
(no direct root login, `sudo` rather than `su`), the boundary of other owners' layers and home
directories, and change-window rules. A runbook step that crosses a gate (a file transfer,
`sudo`, another owner's layer) names the gate and links it, without restating it.

Secrets never enter `docs/`; reference where they are kept. Forms, scan reports, and evidence
archives kept in an external store (a shared drive) get one `reference/` index of the store's
layout, and records cite paths through it.

## Optional folders

- `note/`: **expected.** Tool and platform behavior that holds on any host goes in a note.
  Runbooks hold only the steps (principle 23).
- `memo/`: when a person wants it (principle 22).

## Cadences

- tmp sweep: the first session of each week (principle 13). There is no release to trigger it.
- BACKLOG review: in the same session. `Pending verification` rows that wait on a reboot or a
  maintenance window are re-checked against the window calendar.
- Lifecycle check: in the same session. Report records missing `Status:` (§Status line), folder
  `README.md` sections that disagree with each file's `Status:`, executed plans still `Draft`,
  evaluations not yet superseded by their MOP, BACKLOG rows that read done but sit in `Open`, and
  duplicate backlog IDs.
- Window close-out, when a maintenance window ends: the plan's `Status:`, its folder `README.md`
  row, the BACKLOG row (to `Done` or `Pending verification`), the `CHANGELOG.md` entry, and the
  status roll-up.
- Recurring duties (weekly report, stand-up) are rows in a `## Recurring` section of
  `BACKLOG.md`: period, duty, and where the output goes. They never enter `Open`; a duty that
  ends moves to `Done`.

## ADR scope

- **Procedure, never an ADR:** commands, package and install methods, tool choice, step order,
  window timing, thresholds. Write each in the runbook step and explain it in a note. Three
  ADRs about how to install a package within two weeks is the failure this rule prevents.
- **ADR-worthy:** authority and safety gates (approval rules, what an agent may run), the
  responsibility split with other teams, the doc system and its language, and architecture
  direction for a system (e.g. what to collect from where).

## Changelog and commits

- No versions. `CHANGELOG.md` is `## [Unreleased]` with one `### YYYY-MM-DD` heading per day,
  and it records actions executed on systems as well as doc changes. With no series to
  archive, archive by year once the file's growth shows the need (principle 18).
- Write each entry so a period report can be cut from it by date: system or host, action,
  outcome, backlog ID.
- Commit prefixes separate acting from writing: `ops(<system>):` for an executed change and its
  record, also when a person ran the step and the commit only writes it down; `docs(<folder>):`
  for documentation only.

## Common mistakes

- A plan executed while it still reads `Status: Draft` (violates 9).
- An evaluation left `Draft` after its MOP shipped, so the index shows two live documents for
  one finished change (violates 8).
- A lesson from a window written only into the plan's lessons section, while the runbook step
  that caused it is left unchanged (violates 24).
- An ownership fact ("the system JDK belongs to the OS owner") written only in a plan, while the
  responsibility matrix still says otherwise (violates 24).
- Blocked-on-another-team items kept as `Open` rows, so the open list never shrinks. They
  belong under `Awaiting external` with the owner named (violates 19).
- Collected evidence archives committed beside the record when they hold credentials or are
  large. A principle 11 directory is for shareable material; keep these out of git and link their location.
- A web shell or exploit string pasted into a record, defanged or not, so the workstation's
  antivirus quarantines the file (violates 11: committed material must be shareable).
- Stand-up preparation filed in `note/`, or a roll-up that keeps items of its own, so it drifts
  from the backlog (violates 19 and 23).
