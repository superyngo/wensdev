# Profile: work

## Applies when

The repo is a person's base for general project work on an employer's machine: research reports,
event plans, product designs, and the mail, office files, and local resources around them, under
company security policy. No code and no releases. Tasks are the core; a project is a page of
context that tasks refer to, and its files may sit in several folders the base only lists.

## Layout

| Path | Class | Holds |
|---|---|---|
| `NOW.md` | Living tracker | This week's focus (≤ 10 rows linking BACKLOG rows), `Week of YYYY-MM-DD`, deadlines ahead, a `## Recurring` section for standing duties (weekly report, regular meetings) |
| `service-inbox/` | Capture queue | Mail flagged for follow-up, script output, the owner's unfiled lines; gitignored except `README.md` where VCS is git |
| `docs/plan/BACKLOG.md` | Living tracker | All tasks: Open, Awaiting external, Watching, Done; a `Project` column (`base` for work on the base itself) |
| `docs/plan/YYYY-MM-DD-kebab.md` | Working record | Task record (template `task-record`) for work that spans sessions or has a deliverable: `Status:`, `Project:`, `## Evaluation`, `## Steps`, `## Decisions`, `## Execution log` |
| `docs/plan/<ROLL-UP>.md` | Living tracker | Optional undated roll-up linking BACKLOG rows and task records (one per project or per quarter) |
| `docs/log/YYYY-MM-DD-kebab.md` | Event log | An event outside any task, with a `Project:` line: meeting, mail decision, deliverable sent outside a task (version and hash), graduation, retrospective |
| `docs/reference/projects/README.md` | Living canonical | Index: id, title, type, status; an incubating project links `projects/<id>/README.md` |
| `docs/reference/projects/<YYYY>-<kebab>.md` | Living canonical | Project page (template `project-page`): type, status, goal, stakeholders by role, `## Files` (each location the owner names), current state, `## Decisions` linking task records |
| `projects/<id>/README.md` | Living canonical | Incubating project only (no work folder yet): its project page, same template, `Status: Incubating` |
| `projects/<id>/files/` | Outside git | Incubating project only: its working files, until §Graduate |
| `docs/reference/playbooks/<type>.md` | Living canonical | Per project type: stages, checklist, deliverables, pitfalls, links to domain notes. Seeded: `research-report`, `event-plan`, `product-design` |
| `docs/reference/resources/` | Living canonical | Indexes, one file per kind: file stores (folders and purpose, never file listings), bookmarks, mail folders, file-type routes (the app or export that opens each type); written from reads only, browser profiles as ids, internal URLs kept in the repo (`work.data-boundary`) |
| `docs/reference/security.md` | Living canonical | Company policy summary with links to the source, data classes and labels, approved tools, services, and remotes |
| `docs/note/<domain>/` | Living canonical | Domain knowledge: `README.md` holds principles, taste, and heuristics; topic notes end in `## Cases` |

Core folders keep their meaning for work on the base itself (a script, an index design).
`docs/memo/`, `scripts/` (PowerShell first), and `.agents/skills/` are as in core. Mail and Office
files are reached through an installed tool listed in `security.md` (`work.approved-software`).

A task record's `Status:` goes `Draft` → `In progress` (the first step runs) →
`Shipped (YYYY-MM-DD)` or `Abandoned`, frozen after. Its execution log names date, what was done, and where the output went (location and
version); a deliverable sent names its version and hash.

A project's files stay where the owner keeps them; the base writes no record and no agent file
there ([procedures §New project](../procedures.md#new-project)). A **linked repo** (a location that
is itself a guide repo) is a `## Files` row; its progress stays in that repo. A project with no work
folder yet incubates in `projects/<id>/` and graduates when the owner names one
([procedures §Graduate](../procedures.md#graduate)); a graduated project does not run repo-guides.
Under `conduct.route-work`, an item for a linked repo goes to its own `service-inbox/`, the one
write the base makes in a linked repo, never to its backlog, and is approved per item, so a base never
lists sending under `## Authorized without asking`; without one it goes to the
owner in the reply. A sent item has no BACKLOG row here unless base work waits on it. For a plain work folder nothing is
written there and the request goes to the owner in the reply (`work.file-refs`). What is sent
carries only what `security.md` allows there (`work.data-boundary`).

**Learning loop.** A project closes with a retrospective in `docs/log/`. Each lesson edits the
playbook step and the domain note (`docs.route-finding`). An owner correction of a draft's style
or judgment becomes a taste line with a case. A domain that matures becomes a repo skill
(`docs.repo-skills`).

## Conduct

| ID | Grade | Rule | Leaves | Tightens |
|---|---|---|---|---|
| `work.send-gate` | MUST | Before sending, replying to, or forwarding mail, answering an invite, posting to chat, or sharing a file or link: show recipients, exact content, and attachments, and wait for approval of that send | Event log | `conduct.approve-change` |
| `work.data-boundary` | MUST | Company data (file and mail content, names, figures) goes only where `security.md` approves: never into web search, online converters, unapproved AI or sync services, or an unapproved remote | none | — |
| `work.classify-first` | MUST | Before reading a file or mail into the conversation or the repo, check its sensitivity label where shown. A label `security.md` restricts, an encrypted or rights-protected item, or an unknown label: stop and ask | none | — |
| `work.approved-software` | MUST | Installing or enabling software, packages, add-ins, macros, extensions, or skills: checked against `security.md`, approved per item; a third-party skill's scripts and network calls are read before install | Living canonical | `conduct.approve-change` |
| `work.endpoint-safe` | MUST | Never use patterns endpoint security flags: `-ExecutionPolicy Bypass`, `-EncodedCommand`, download-and-run, disabling security tools, enabling macros in unknown files, bursts of processes | none | — |
| `work.task-home` | SHOULD | All work is a BACKLOG row naming its project; work that spans sessions or has a deliverable gets a task record. Progress, decisions, and logs are written in the base, never in a work folder | Living tracker, Working record | — |
| `work.file-refs` | SHOULD | A project page lists each file location the owner names; the agent never scans for them. Nothing is written in a work folder except the files a task produces there; a new work folder is created only on approval | Living canonical | — |
| `work.load-skill` | SHOULD | Before operating an office, mail, or packaged-software file, use a skill the agent offers or `## Skills` lists; with none, name the recommended source and propose installing it | none | — |
| `work.operate-on-copy` | SHOULD | Automation on an office file runs on a copy or a dry run first; the original is replaced after the owner checks; COM objects are released and app processes closed | none | — |
| `work.mail-summary` | SHOULD | Mail enters the repo as a summary with a reference (date, sender role, subject, folder), never the full body; attachments go to a location the project page lists, or `projects/<id>/files/` while incubating | Event log | — |
| `work.taste-capture` | SHOULD | An owner correction of style or judgment is written as a taste line in the domain note's `README.md`, linking its case | Living canonical | — |
| `work.retrospective` | SHOULD | A project closes with a retrospective log in `docs/log/`; its lessons edit the playbook step and the domain note | Event log, Living canonical | — |
| `work.portable-knowledge` | SHOULD | Playbooks and domain notes hold no client names, figures, or confidential specifics; those stay in the project | none | — |
| `work.language` | SHOULD | Documents English first; Chinese is allowed as a secondary language, e.g. beside English or as the source's own wording (names, terms, titles, quotes); replies follow the owner's language | none | — |
| `work.no-remote` | SHOULD | Same as `ops.no-remote`; a remote `security.md` approves is a standing `Overrides:` line | none | — |
| `work.base-local` | SHOULD | The base sits on a local, non-synced path: `%USERPROFILE%\Documents\<name>` (macOS `~/Documents/<name>`) unless Documents resolves into a sync folder, then `%USERPROFILE%\<name>`. The chosen path itself is checked, not only the shell's Documents folder (under OneDrive Known Folder Move the two differ): it lies under no sync root, and neither it nor a parent is a reparse point; a synced base is `VCS: none` with an `Overrides:` line | Living canonical | — |

## Cadences

- Session start: the service inbox (`conduct.service-inbox`).
- Weekly: rewrite `NOW.md`; when `Backup:` names a destination, propose the backup (dated folder,
  last 4 kept, older ones to the trash; `git bundle` plus working files with git, a plain copy with
  `VCS: none`).
- Monthly, at the first weekly rewrite: tmp sweep, the file-reference check
  ([procedures §Documentation audit](../procedures.md#documentation-audit)), and the backup check
  (the newest backup is at most 7 days old; skipped with `Backup: none`).
- Project close: retrospective (`work.retrospective`).

## Decision scope

- **Never a decision:** schedules, contacts, one-off tool choices.
- **Task record `## Decisions`:** scope, vendor, or budget choices once made, each listed on the
  project page's `## Decisions`.
- **`docs/adr/`:** the base's layout, security boundaries, remote and backup, agent autonomy.

## Changelog & commits

`## [Unreleased]` with `### YYYY-MM-DD` days. Prefixes name the project: `docs(<project-id>):`,
`docs:` for base-wide changes.

## Mistakes

- A record or agent file written in a work folder.
- A mail body pasted into a log.
- A client name in a domain note.
- A task tracked outside `docs/plan/BACKLOG.md`.
- A send made without approval.

## Open

Built without a real repo (wensdev ADR 0018; task-centric since 5.0.0, ADR 0020); these points are unproven and bind no repo:

- Whether some projects want Office files under git.
- How §Graduate works when the destination is shared or synced (copy check, file locks).
- How often the survey is re-run.
- Company retention rules that require deletion versus `conduct.no-destroy`: whether
  `security.md` `## Standing deletions` stays `none` under real retention rules.
