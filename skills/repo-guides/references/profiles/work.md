# Profile: work

## Applies when

The repo is a person's base for general project work on an employer's machine: research reports,
event plans, product designs, and the mail, office files, and local resources around them, under
company security policy. No code and no releases; projects live in the base or in folders it
indexes.

## Layout

| Path | Class | Holds |
|---|---|---|
| `NOW.md` | Living tracker | This week's focus (≤ 10 rows linking project backlog rows), `Week of YYYY-MM-DD`, deadlines ahead, a `## Recurring` section for standing duties (weekly report, regular meetings) |
| `service-inbox/` | Capture queue | Mail flagged for follow-up, script output, the owner's unfiled lines; gitignored except `README.md` where VCS is git |
| `projects/README.md` | Living canonical | Index: id, type, `Location` (absolute path, and its environment-variable form), status; a linked repo appears here as a link only |
| `projects/<YYYY>-<kebab>/README.md` | Living canonical | `Location:` (`base` or an absolute path), `Type:` (a playbook), goal, stakeholders by role, current state, where deliverables are |
| `projects/<id>/BACKLOG.md` | Living tracker | Open, Awaiting external, Watching, Done |
| `projects/<id>/log/YYYY-MM-DD-kebab.md` | Event log | Meeting, mail decision, deliverable sent (version and hash), review feedback, retrospective |
| `projects/<id>/decisions/NNNN-kebab.md` | Decision | A project choice expensive to reverse |
| `projects/<id>/files/` | Outside git | Production files of a project located in the base |
| `docs/reference/playbooks/<type>.md` | Living canonical | Per project type: stages, checklist, deliverables, pitfalls, links to domain notes. Seeded: `research-report`, `event-plan`, `product-design` |
| `docs/reference/resources/` | Living canonical | Indexes written through `local-resources`: file stores, bookmarks, mail folders, file-type routes |
| `docs/reference/security.md` | Living canonical | Company policy summary with links to the source, data classes and labels, approved tools, services, and remotes |
| `docs/note/<domain>/` | Living canonical | Domain knowledge: `README.md` holds principles, taste, and heuristics; topic notes end in `## Cases` |

Core folders keep their meaning for work on the base itself (a script, an index design).
`docs/memo/`, `scripts/` (PowerShell first), and `.agents/skills/` are as in core.

An **external project** keeps its production files in its own folder; the base keeps
`projects/<id>/` with its progress, and the folder gets a pointer file
([procedures §Adopt](../procedures.md#adopt)). A **linked repo** (an external folder that is itself
a guide repo) keeps its own progress; the base lists it in `projects/README.md` as a link only.

**Learning loop.** A project closes with a retrospective in its log. Each lesson edits the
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
| `work.project-index` | SHOULD | Every project has `projects/<id>/`; its progress (backlog, log, decisions) is recorded there, never in an external folder, except a linked repo | Living canonical, Living tracker, Event log | — |
| `work.ask-location` | SHOULD | A new project starts by asking where its files go: inside the base (recommended) or a path the owner gives; the answer is its `Location:` | Living canonical | — |
| `work.load-skill` | SHOULD | Before operating an office, mail, or packaged-software file, use a skill the agent offers or `## Skills` lists; with none, name the recommended source and propose installing it | none | — |
| `work.operate-on-copy` | SHOULD | Automation on an office file runs on a copy or a dry run first; the original is replaced after the owner checks; COM objects are released and app processes closed | none | — |
| `work.mail-summary` | SHOULD | Mail enters the repo as a summary with a reference (date, sender role, subject, folder), never the full body; attachments go to the project's files location | Event log | — |
| `work.taste-capture` | SHOULD | An owner correction of style or judgment is written as a taste line in the domain note's `README.md`, linking its case | Living canonical | — |
| `work.retrospective` | SHOULD | A project closes with a retrospective log; its lessons edit the playbook step and the domain note | Event log, Living canonical | — |
| `work.portable-knowledge` | SHOULD | Playbooks and domain notes hold no client names, figures, or confidential specifics; those stay in the project | none | — |
| `work.language` | SHOULD | Documents English first; Chinese is allowed as a secondary language, e.g. beside English or as the source's own wording (names, terms, titles, quotes); replies follow the owner's language | none | — |
| `work.no-remote` | SHOULD | Same as `ops.no-remote`; a remote `security.md` approves is a standing `Overrides:` line | none | — |
| `work.base-local` | SHOULD | The base sits on a local, non-synced path: `%USERPROFILE%\Documents\<name>` (macOS `~/Documents/<name>`) unless Documents resolves into a sync folder, then `%USERPROFILE%\<name>`. The chosen path itself is checked, not only the shell's Documents folder (under OneDrive Known Folder Move the two differ): it lies under no sync root, and neither it nor a parent is a reparse point; a synced base is `VCS: none` with an `Overrides:` line | Living canonical | — |

## Cadences

- Session start: the service inbox (`conduct.service-inbox`).
- Weekly: rewrite `NOW.md`; when `Backup:` names a destination, propose the backup (dated folder,
  last 4 kept, older ones to the trash; `git bundle` plus working files with git, a plain copy with
  `VCS: none`).
- Monthly, at the first weekly rewrite: tmp sweep, the location check
  ([procedures §Documentation audit](../procedures.md#documentation-audit)), and the backup check
  (the newest backup is at most 7 days old; skipped with `Backup: none`).
- Project close: retrospective (`work.retrospective`).

## Decision scope

- **Never a decision:** schedules, contacts, one-off tool choices.
- **Project `decisions/`:** scope, vendor, or budget choices once made.
- **`docs/adr/`:** the base's layout, security boundaries, remote and backup, agent autonomy.

## Changelog & commits

`## [Unreleased]` with `### YYYY-MM-DD` days. Prefixes name the project: `docs(<project-id>):`,
`docs:` for base-wide changes.

## Mistakes

- Progress written in an external folder.
- A mail body pasted into a log.
- A client name in a domain note.
- A pointer overwriting an existing `AGENTS.md`.
- A send made without approval.

## Open

Built without a real repo (wensdev ADR 0018); these points are unproven and bind no repo:

- Whether `@` imports accept Windows absolute paths (`C:/…`) and paths with spaces in
  `OneDrive - <Company>`. On macOS (Claude Code 2.1.340) an escaped-space absolute import loads.
- Whether some projects want Office files under git.
- Fledging a project to its own repo.
- How often the survey is re-run.
- Company retention rules that require deletion versus `conduct.no-destroy`: whether
  `security.md` `## Standing deletions` stays `none` under real retention rules.
