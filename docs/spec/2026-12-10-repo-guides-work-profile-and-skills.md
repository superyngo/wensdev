# repo-guides: VCS-optional core, init survey, `work` profile, and three capability skills
Status: Approved

## Goal

A person running general projects on a company work machine (Windows first, macOS possible) gets
a base repo that works with or without git, knows which tools the machine offers, installs the
skills it needs with approval, indexes the person's local resources, tracks projects wherever their
files live, and builds up domain knowledge and taste across projects, all inside company
security policy.

Three phases, each with its own plan, commit, and version:

1. **repo-guides 4.2.0 (core, every profile):** VCS optional, remote policy per profile, an init
   survey of the workstation, and installing recommended skills into the repo.
2. **repo-guides 4.3.0:** the `work` profile, with the Adopt and New project procedures.
3. **Three new skills:** `local-resources`, `office-automation`, `outlook-ops`. Each gets its own
   short spec before it is written.

## Non-goals

- Deciding where a project's Office files live: each project decides and records the choice
  (owner, 2026-12-10).
- Scanning the disk for existing projects at init: a project is adopted only when the owner names
  its path (owner, 2026-12-10).
- Copying a company's security policy into the guide: a repo summarizes its own policy in
  `docs/reference/security.md` and links to the source.
- Where an agent tool keeps its global skills (wensdev ADR 0012).

## Terms

These terms enter the repo-guides glossary in phase 1 or 2. They are defined here until then.

- **Base**: a person's single repo that indexes their projects, resources, and knowledge; nest
  and work both have one. The term names the role, not a folder: the repo may be named anything,
  and this spec writes its path as `<base>`. External projects and linked repos are not part of
  the base; the base keeps their records.
- **VCS line**: `VCS: git` or `VCS: none` in `CONTEXT.md`. An absent line means `git`.
- **Task snapshot**: with `VCS: none`, a copy of each document a task changes, added before that
  file's first change, at `docs/tmp/snapshots/YYYY-MM-DD-<task-kebab>/` with relative paths
  preserved; a `CREATED.md` there lists the files the task created. Files of class
  `Outside git` are not copied (decision 27). It turns Stale 30 days after the task's changelog
  entry.
- **Backup destination**: where a repo with no remote is copied, and how; named in `CONTEXT.md`
  as `Backup:`, or `Backup: none — <reason>` when the owner declines.
- **Workstation survey**: the read-only inventory of what a host offers, written to
  `docs/reference/workstation.md`.
- **Recommended skill**: an entry in repo-guides `references/skills.md`, listed per profile with
  its source, license, and `Requires` condition.
- **Repo skill**: a skill the repo wrote for its own routines (`docs.repo-skills`), at
  `.agents/skills/<name>/` and hidden from the skill list where the tool supports it.
- **Installed skill**: a recommended skill copied unmodified into the repo's
  `.agents/skills/<name>/`. It is not hidden: it is meant to trigger.
- **External project**: a `work` project whose production files live outside the base.
- **Linked repo**: a guide repo the base lists in `projects/README.md` as a link only; its
  progress stays in that repo (decision 16).
- **Pointer file**: the pair placed in an external project's folder: `AGENTS.md` (prose plus an
  import of `<base>/AGENTS.md`) and `CLAUDE.md` (`@AGENTS.md`). Both are written or neither: if
  either already exists, nothing is written.
- **Adopt**: registering an existing folder as an external project.

## Decisions

Answers marked "owner" are from the alignment on 2026-12-10, confirmed by the owner ("理解一致").
Decisions 23–29 come from the grill session of the same day.

| # | Question | Decision | Rejected alternative and why |
|---|---|---|---|
| 1 | Real-repo prerequisite | Drop "build it from one real repo's practice" (profiles/README.md §Adding a profile, SKILL.md §Extending, procedures §Initialize's nest note). A new profile states its unproven points in `## Open` (owner) | Wait for a real repo: the work machine has none yet |
| 2 | Profile name and shape | `work`: one base repo, projects inside it or adopted from outside (owner) | One repo per project: knowledge spread across repos cannot accumulate |
| 3 | Where git, Python, Outlook come from | Found by the survey at init, never assumed (owner) | A fixed minimum toolset: work machines differ, and some block Python |
| 4 | VCS | Optional and cross-profile. `VCS: none` repos comply through each rule's variant (owner). With no VCS, undo is the task snapshot (owner, Q1) | Requiring git: excludes machines where it is not allowed |
| 5 | Version impact of VCS-optional wording | IDs kept, MINOR: a compliant git repo stays compliant, and a repo with no VCS could not comply before | New IDs: the rules keep their meaning for git repos |
| 6 | Remote policy | Per profile, SHOULD: `dev.remote`, `ops.no-remote`, `nest.no-remote`, `work.no-remote` (owner) | Core rule: dev differs, and a profile cannot relax core |
| 7 | Repos with no remote | Name a backup destination. With git, back up by copy or `git bundle`, never the live `.git` inside a synced folder | A synced `.git`: concurrent sync corrupts the repository |
| 8 | Survey scope | "What can I use": OS, shells, VCS, runtimes, Office and mail client, browsers and bookmark stores, sync folders (owner) | Indexing content too: that is `local-resources` (one owner per topic) |
| 9 | Survey method | A documented list of read-only commands the agent runs one by one; a script is optional | A required `.ps1`: execution policy may block it, and `Bypass` is an endpoint-security pattern |
| 10 | Skill install flow | At init: filter recommended skills by the survey, ask the owner per skill, skip skills the agent already offers, download only with approval (owner) | Silent install: a download is a remote connection (`conduct.approve-change`) |
| 11 | Install target | Repo `.agents/skills/<name>/`, unmodified, with its license; `CONTEXT.md` `## Skills` records source, pinned ref, date, license, and `Requires` (owner, Q2) | Tool folders such as `.claude/skills/`: ties the repo to one agent tool |
| 12 | Capability skills | Three skills owned by wensdev; the profile routes to them (owner, Q3) | One `office-ops` skill: Outlook's COM/new-client split and safety gates differ from file work |
| 13 | Content language | Documents English first; Chinese allowed as a secondary language, e.g. beside English or as the source's own wording (owner) | Owner's language like nest: documents become unreadable to English-only tools and colleagues |
| 14 | External projects | The base keeps `projects/<id>/` with progress; production files stay in the project's own folder (owner) | Moving the files into the base: breaks the folder layout the project already uses |
| 15 | Pointer file | An external folder gets `AGENTS.md` importing the base's `AGENTS.md`, plus `CLAUDE.md` = `@AGENTS.md` (owner). Writing it needs approval each time. An existing `AGENTS.md` or `CLAUDE.md` is never overwritten | No pointer: an agent opened in that folder records progress there |
| 16 | External folder that is itself a guide repo | It keeps its own progress. The base lists it in `projects/README.md` with a link only; no pointer (owner, Q5) | Base records progress too: two homes for one fact (`docs.one-home`) |
| 17 | Shared or synced folders | Also get the pointer (owner, Q6). The approval request says the folder is shared and the pointer exposes the base path | Default off: owner chose to keep agents in shared folders pointed home |
| 18 | Finding existing projects | Only a path the owner names (owner, Q7) | Init scan: slow, and reads folders the owner did not offer |
| 19 | Scope of Adopt | `work` only. procedures.md notes that nest may use it later (owner, Q8) | Both profiles now: nest has no demand yet |
| 20 | Location of a new project | The agent asks: inside the base (recommended) or a path the owner gives (owner) | Always inside: the owner's folder conventions differ per project |
| 21 | One spec | This spec covers all three phases; each phase gets its own plan (owner, Q4) | Three specs now: decisions 4–11 cross the phases |
| 22 | Survey depth | Only what a decision uses: each check maps to a `Requires` token or a script's need. Runtimes are recorded with versions; bun and deno included (owner, round 4) | Full inventory (Java, .NET, …): bloats the survey and its process bursts look like endpoint-security patterns; a token is added when a skill needs it |
| 23 | Where the base lives | Default `%USERPROFILE%\Documents\<name>` (macOS `~/Documents/<name>`), judged by the resolved path: if Documents resolves into a sync folder (OneDrive Known Folder Move, iCloud Desktop & Documents), init explains and proposes `%USERPROFILE%\<name>`. An owner who still picks a synced path gets `VCS: none` and an `Overrides:` line (owner, Q1, Q15) | Base in a synced folder by default: a live `.git` there is corrupted by concurrent sync (decision 7) |
| 24 | Backup policy | Whether a backup is needed depends on the remote, not on git: git history sits on the same disk. With a remote, no `Backup:`. With none, `Backup:` names a destination or reads `none — <reason>`. When a destination is named, the weekly `NOW.md` rewrite proposes a backup (dated folder, last 4 kept, older ones to the trash; `git bundle` plus working files with git, a plain copy with `VCS: none`) (owner, Q9, Q13) | "Git means no backup": a lost or reimaged laptop loses the history with the files |
| 25 | Absolute paths | `workstation.md` writes paths with environment variables. `Location:` and the pointer file hold the real absolute path, since `@` imports expand no variables; `projects/README.md` adds the variable form beside it for a host move (owner, Q4) | Variables everywhere: the pointer import would not resolve |
| 26 | Class `Outside git` with `VCS: none` | Name kept; its definition notes that the class still marks material that is not a document, stored and backed up as `CONTEXT.md` names (owner, Q5) | Rename: touches every `Leaves:` field and deployed repo for a wording gain |
| 27 | Task snapshot scope and life | Documents only; `Outside git` files rely on `work.operate-on-copy` and the backup. Stale 30 days after the task's changelog entry; §Sweep tmp lists stale snapshots as one batch and moves them to the trash on one approval (owner, Q8, Q10) | Backup class for snapshots: never stale by age, so they pile up and need approval one by one |
| 28 | Monthly location check | External project: `Location:` resolves, both files of the pointer file exist and match the template. Linked repo: path resolves and its `CONTEXT.md` still has `Guide:`; if not, ask whether to Adopt it. Report only (owner, Q11) | One check for both: they fail in different ways |
| 29 | Shell tools in the survey | `rg`, `fd`, `jq`, each a `Requires` token, with fallbacks recorded (Windows `Select-String`, `Get-ChildItem`, `ConvertFrom-Json`; macOS `grep`, `find`, `plutil`). An install is proposed only when a package source works, approved per tool. Not surveyed: `fzf` (interactive), `sqlite3`, `7z` (no current user) (owner, Q14) | No shell tools: slow recursive PowerShell scans look like endpoint-security patterns |

## Phase 1: repo-guides 4.2.0 (core)

### Rules

Clarified, ID kept:

| ID | Change |
|---|---|
| `conduct.task-commit` | Adds the `VCS: none` variant: "…and one self-contained commit (with `VCS: none`, a task's unit is its changelog entry, and its undo is the task snapshot)…" |
| `conduct.scratch-not-evidence` | Git wording unchanged; adds "with `VCS: none`, a repo document outside `docs/tmp/` never cites `docs/tmp/`" |
| `conduct.backup-outside-git` | Why line: with `VCS: none` every repo file is outside git, and the task snapshot is its backup, added before each file's first change |
| `docs.tmp` | `<agent>-scratch/` is gitignored "where VCS is git"; `docs/tmp/snapshots/` holds task snapshots |
| `docs.service-inbox` | "gitignored except its `README.md`" applies where VCS is git |
| `docs.authorization-list` | Adds: with `VCS: none`, no change is undone by git, so the section stays absent |
| Class `Outside git` | "With `VCS: none`, the class still marks material that is not a document, stored and backed up as `CONTEXT.md` names; task snapshots skip it" (decision 26) |

`conduct.approve-change` needs no edit: "undone by git" already withholds authorization when there
is no git.

New:

| ID | Grade | Rule |
|---|---|---|
| `docs.vcs` | SHOULD | `CONTEXT.md` carries `VCS: git` or `VCS: none` from the survey; an absent line means git. A rule worded for git applies through its `VCS: none` variant |
| `docs.backup-destination` | SHOULD | A repo with no remote has a `Backup:` line in `CONTEXT.md`: a destination and method, or `none — <reason>`. A repo with a remote needs none. With git, it backs up by copy or `git bundle`, and its live `.git` never sits in a synced folder |
| `docs.workstation` | SHOULD | `docs/reference/workstation.md` holds one dated section per host from procedures §Survey. Paths are written with environment variables, never account names (`Location:` and the pointer file excepted, decision 25); a section is re-surveyed when a tool it lists turns out wrong |
| `docs.skill-source` | SHOULD | A skill installed from outside sits unmodified at `.agents/skills/<name>/` with its license file. `CONTEXT.md` `## Skills` lists it under `### Installed skills` (source, pinned ref, date, license, `Requires`); repo skills stay under `### Repo skills` with the columns of `docs.repo-skills`. An update replaces it whole at a new pinned ref |
| `dev.remote` | SHOULD | The repo has a remote it pushes to; pushing still waits for approval (`conduct.approve-change`) |
| `ops.no-remote` | SHOULD | No remote is added; history stays on the host, backed up per `docs.backup-destination` |
| `nest.no-remote` | SHOULD | Same as `ops.no-remote` |

### Procedures

§Initialize becomes:

1. **Survey** (new, §Survey): its result sets `VCS:`, and whether `skeleton.py` can run. The
   result is held until the skeleton exists, then written to `docs/reference/workstation.md`.
2. **Skeleton:** steps 1–5 of today. Without Python, the agent lays them down by hand from
   `templates.md`. Step 5 `.gitignore` applies only where VCS is git.
3. **Skills** (new): read `references/skills.md` for the profile and drop entries whose
   `Requires` the survey fails. For each remaining entry, skip it if the agent already offers the
   skill; otherwise ask the owner. Download only what the owner approves, at the pinned ref,
   then record it (`docs.skill-source`) and confirm the instruction file points to `## Skills`
   (`docs.repo-skills`), since not every agent tool loads `.agents/skills/`. A `work` repo fetches
   into `docs/tmp/` first, reports the skill's scripts and network calls, and installs on a
   second approval (`work.approved-software`).
4. **Backup** (new): with no remote, the owner names the destination or declines with a reason
   (`docs.backup-destination`).

The checklist gains: `VCS:` set; `workstation.md` has a section for this host; every installed
skill is under `## Skills` `### Installed skills`; a `Backup:` line (destination or
`none — <reason>`) is present when there is no remote. "Exist and are tracked" becomes "exist
(and are tracked, where VCS is git)".

New §Survey (commands in a new `references/survey.md`, loaded only at init and update):

| Item | Windows (read-only) | macOS (read-only) |
|---|---|---|
| OS, shell | `Win32_OperatingSystem`, `$PSVersionTable`, `Get-ExecutionPolicy -List` | `sw_vers`, `$SHELL` |
| VCS, runtimes | `Get-Command git,python,py,uv,node,bun,deno,winget -ErrorAction SilentlyContinue`, compared against the list; each found one's `--version`; `py -0p` and `uv python list --only-installed` for Python installs. A `python` under `WindowsApps` is the Store alias and counts as absent | `xcode-select -p` before `python3`/`git` (without the tools, `/usr/bin/python3` opens an install prompt); then `command -v` and `--version` for the same list; `uv python list --only-installed` |
| Package sources | `winget`, `scoop`, `choco` present; pip, uv, and npm registry and proxy settings read from config files or `pip config list`, `npm config get registry` (never a network call) | `brew` present; same config reads |
| Script hosts | Recorded only: `cscript`/WSH present; never used for automation | `osascript` (JXA, used by `office-automation`) |
| Shell tools | `Get-Command rg,fd,jq -ErrorAction SilentlyContinue` and `--version`; fallbacks `Select-String`, `Get-ChildItem`, `ConvertFrom-Json` | `command -v rg fd jq` and `--version`; fallbacks `grep`, `find`, `plutil` |
| Office | ClickToRun configuration and Uninstall registry keys | `CFBundleShortVersionString` of each app in `/Applications` |
| Mail client | `[Type]::GetTypeFromProgID('Outlook.Application')` (classic COM registered, app not started); `Get-AppxPackage Microsoft.OutlookForWindows` (new Outlook) | Outlook version; new vs legacy setting (to verify) |
| Browsers | Profile directories and the `Bookmarks` file of Edge and Chrome; Firefox `places.sqlite` exists | Same; Safari `Bookmarks.plist` needs Full Disk Access (record it, never prompt) |
| Sync folders | `$env:OneDrive`, `$env:OneDriveCommercial`; where Documents resolves (`[Environment]::GetFolderPath('MyDocuments')`) and whether that is inside a sync folder (decision 23) | `~/Library/CloudStorage/` entries; whether `~/Documents` is synced by iCloud Desktop & Documents |

Never in the survey: `Win32_Product` (it triggers MSI repair), `-ExecutionPolicy Bypass`,
`-EncodedCommand`, WSH scripts, network calls, installs (uv can fetch Python without admin; that
is an install, gated by `conduct.approve-change` and `work.approved-software`), starting Office
apps, reading file or mail content. Browser profile display
names and sync-folder names can carry a person's or company's name; they are recorded as
directory ids and environment-variable paths.

§Task close, §Update step 5, §Sweep tmp, and §Fledge gain their `VCS: none` variant, worded as in
`conduct.task-commit`: the changelog entry is the task's unit, the snapshot its undo, and `git rm`
and `git check-ignore` do not apply. §Sweep tmp gives task snapshots their own class: Backup
until 30 days after the task's changelog entry, then Stale, listed as one batch and moved to the
trash on one approval (decision 27).

### Artifacts

- `references/skills.md` (new): table `Name | Profiles | Source (repo, path, pinned ref) | License
  | Requires | Why`. `Requires` uses tokens checked against the survey: `os:windows`, `os:macos`,
  `git`, `python`, `python:<pkg>`, `uv`, `node`, `bun`, `deno`, `rg`, `fd`, `jq`, `libreoffice`,
  `office-com`, `outlook-classic`, `osascript`. A runtime token may carry a floor, e.g.
  `python>=3.11`, `node>=18`.
  Initial rows:
  - **dev:** `wens-dev-principles` (superyngo/wensdev, MIT).
  - **work:** anthropics/skills `xlsx` (`python:openpyxl python:pandas`; recalculation needs
    `libreoffice`), `pdf` (`python:pypdf python:pdfplumber`), `docx` and `pptx` (`node` or
    `python:python-pptx` plus `libreoffice`), all Apache-2.0.
  - Phase 3 adds `local-resources`, `office-automation`, and `outlook-ops`.
  - **ops, nest:** no rows yet.
- `templates.md`: the `context` template gains `VCS:`, `Backup:`, and `## Skills` with
  `### Repo skills` and `### Installed skills` tables; new
  template `workstation`. Template versions bump, and `### Artifacts` lists them for `update`.
- `skeleton.py`: `--vcs git|none` (none skips `.gitignore` and the tracked check).
- `check_structure.py --guide-repo`: `VCS:` value is `git` or `none`; git-only checks are skipped
  for `none`; `## Skills` rows resolve to `.agents/skills/<name>/SKILL.md`.
- wensdev ADRs: VCS-optional core; init survey and recommended-skill install (how it stays
  inside ADR 0012); remote policy per profile.

## Phase 2: repo-guides 4.3.0 (`work` profile)

### Applies when

The repo is a person's base for general project work on an employer's machine: research reports,
event plans, product designs, and the mail, office files, and local resources around them, under
company security policy. No code and no releases; projects live in the base or in folders it
indexes.

### Layout

| Path | Class | Holds |
|---|---|---|
| `NOW.md` | Living tracker | This week's focus (≤ 10 rows linking project backlog rows), `Week of YYYY-MM-DD`, deadlines ahead, a `## Recurring` section for standing duties (weekly report, regular meetings) |
| `service-inbox/` | Capture queue | Mail flagged for follow-up, script output, the owner's unfiled lines |
| `projects/README.md` | Living canonical | Index: id, type, `Location` (absolute path, and its environment-variable form), status; a linked repo appears here as a link only (decision 16) |
| `projects/<YYYY>-<kebab>/README.md` | Living canonical | `Location:` (`base` or an absolute path, decision 25), `Type:` (a playbook), goal, stakeholders by role, current state, where deliverables are |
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

**Learning loop.** A project closes with a retrospective in its log. Each lesson edits the
playbook step and the domain note (`docs.route-finding`). An owner correction of a draft's style
or judgment becomes a taste line with a case. A domain that matures becomes a repo skill
(`docs.repo-skills`).

### Conduct

| ID | Grade | Rule | Leaves | Tightens |
|---|---|---|---|---|
| `work.send-gate` | MUST | Before sending, replying to, or forwarding mail, answering an invite, posting to chat, or sharing a file or link: show recipients, exact content, and attachments, and wait for approval of that send | Event log | `conduct.approve-change` |
| `work.data-boundary` | MUST | Company data (file and mail content, names, figures) goes only where `security.md` approves: never into web search, online converters, unapproved AI or sync services, or an unapproved remote | none | — |
| `work.classify-first` | MUST | Before reading a file or mail into the conversation or the repo, check its sensitivity label where shown. A label `security.md` restricts, an encrypted or rights-protected item, or an unknown label: stop and ask | none | — |
| `work.approved-software` | MUST | Installing or enabling software, packages, add-ins, macros, extensions, or skills: checked against `security.md`, approved per item; a third-party skill's scripts and network calls are read before install | Living canonical | `conduct.approve-change` |
| `work.endpoint-safe` | MUST | Never use patterns endpoint security flags: `-ExecutionPolicy Bypass`, `-EncodedCommand`, download-and-run, disabling security tools, enabling macros in unknown files, bursts of processes | none | — |
| `work.project-index` | SHOULD | Every project has `projects/<id>/`; its progress (backlog, log, decisions) is recorded there, never in an external folder, except a guide repo (decision 16) | Living canonical, Living tracker, Event log | — |
| `work.ask-location` | SHOULD | A new project starts by asking where its files go: inside the base (recommended) or a path the owner gives; the answer is its `Location:` | Living canonical | — |
| `work.load-skill` | SHOULD | Before operating an office, mail, or packaged-software file, use a skill the agent offers or `## Skills` lists; with none, name the recommended source and propose installing it | none | — |
| `work.operate-on-copy` | SHOULD | Automation on an office file runs on a copy or a dry run first; the original is replaced after the owner checks; COM objects are released and app processes closed | none | — |
| `work.mail-summary` | SHOULD | Mail enters the repo as a summary with a reference (date, sender role, subject, folder), never the full body; attachments go to the project's files location | Event log | — |
| `work.taste-capture` | SHOULD | An owner correction of style or judgment is written as a taste line in the domain note's `README.md`, linking its case | Living canonical | — |
| `work.retrospective` | SHOULD | A project closes with a retrospective log; its lessons edit the playbook step and the domain note | Event log, Living canonical | — |
| `work.portable-knowledge` | SHOULD | Playbooks and domain notes hold no client names, figures, or confidential specifics; those stay in the project | none | — |
| `work.language` | SHOULD | Documents English first; Chinese is allowed as a secondary language, e.g. beside English or as the source's own wording (names, terms, titles, quotes); replies follow the owner's language | none | — |
| `work.no-remote` | SHOULD | Same as `ops.no-remote`; a remote `security.md` approves is a standing `Overrides:` line | none | — |
| `work.base-local` | SHOULD | The base sits on a local, non-synced path: `%USERPROFILE%\Documents\<name>` unless Documents resolves into a sync folder, then `%USERPROFILE%\<name>`; a synced base is `VCS: none` with an `Overrides:` line (decision 23) | Living canonical | — |

**Cadences.**

- Session start: the service inbox.
- Weekly: rewrite `NOW.md`; when `Backup:` names a destination, propose the backup (decision 24).
- Monthly, at the first weekly rewrite: tmp sweep, the location check (decision 28), and the
  backup check (the newest backup is at most 7 days old; skipped with `Backup: none`).
- Project close: retrospective.

**Decision scope.**

- **Never a decision:** schedules, contacts, one-off tool choices.
- **Project `decisions/`:** scope, vendor, or budget choices once made.
- **`docs/adr/`:** the base's layout, security boundaries, remote and backup, agent autonomy.

**Changelog & commits:** as nest, with `docs(<project-id>):` prefixes.

**Mistakes:**

- Progress written in an external folder.
- A mail body pasted into a log.
- A client name in a domain note.
- A pointer overwriting an existing `AGENTS.md`.
- A send made without approval.

**Open:**

- Whether `@` imports accept Windows absolute paths (`C:/…`) and paths with spaces in
  `OneDrive - <Company>`.
- Whether some projects want Office files under git.
- Fledging a project to its own repo.
- How often the survey is re-run.

### Procedures (`work`; nest may use Adopt later)

**§New project:**

1. Ask the type (playbook) and the location (`work.ask-location`).
2. Create `projects/<YYYY>-<kebab>/` from the project templates.
3. For an outside location, create the folder only on approval, then run §Adopt steps 4–6.

**§Adopt** (owner names a path):

1. Look at the folder read-only.
2. If it has a `CONTEXT.md` with `Guide:`, add a link row to `projects/README.md` and stop.
3. Create `projects/<id>/`, seeded from what the owner confirms. Add the path to `CONTEXT.md`'s
   index of stores outside the repo.
4. Propose the pointer file (template `pointer`). Name any sharing or sync on the folder, and wait
   for approval. If an `AGENTS.md` or `CLAUDE.md` already exists, write nothing and report it.
5. Write `AGENTS.md`: prose naming the base path, the absolute path of `<base>/CONTEXT.md`,
   `projects/<id>/`, that relative links in the imported file resolve against `<base>`, and
   "records go to the base"; it ends with `@<base>/AGENTS.md` (spaces escaped `\ `), which only
   Claude Code follows, so the prose alone must suffice for other tools. Write `CLAUDE.md` =
   `@AGENTS.md`.
6. Write a log entry "adopted" with the path and whether a pointer was written.

**Documentation audit** gains the location check.

### Artifacts

- `profiles/work.md`, and its row in the registry.
- The real-repo sentence removed in three places (decision 1).
- Templates `project-readme`, `playbook`, `pointer`, each with a version marker.
- `skeleton.py --profile work` (and `--vcs`).
- `check_structure.py`: the work profile's sections; `--guide-repo` checks that each
  `projects/*/README.md` has `Location:`.
- wensdev ADR: the `work` profile, built without a real repo (decision 1).

## Phase 3: capability skills (boundary only)

| Skill | Owns | Platforms | Capabilities | Safety |
|---|---|---|---|---|
| `local-resources` | The index format and procedures for `docs/reference/resources/`: file-store map (folders and purpose, not file listings), bookmarks (Edge and Chrome `Bookmarks` JSON read directly; Firefox and Safari through an owner export), mail folders (through `outlook-ops`), file-type routes | Windows, macOS | `workflow guide` | Reads only; profile names recorded as ids; internal URLs stay in the repo (`work.data-boundary`) |
| `office-automation` | Driving installed Excel, Word, and PowerPoint: Windows through PowerShell COM, macOS through AppleScript/JXA. Open read-only, read ranges, fill templates, export PDF and CSV (encoding stated: UTF-8 with BOM or the system code page, e.g. CP950). Intake of other packaged-software files through their app's export, with routes recorded in `resources/` | Windows first, macOS | `workflow guide` | `work.operate-on-copy`; macros never enabled; `DisplayAlerts` off; `Quit` and COM release always |
| `outlook-ops` | Classic Outlook through COM: search, read, move, flag, categorize, save drafts, read calendar. New Outlook has no COM: owner export (`.msg`/`.eml`), or Graph only if `security.md` approves | Windows first; macOS to evaluate | `workflow guide` | Never sends (`work.send-gate`); handles the object-model security prompt; `work.mail-summary` |

Each skill follows `docs/reference/skill-anatomy.md`, starts at 0.1.0, and is added to
`references/skills.md` with `Requires`.

## Impact on existing repos

- **wenlinks (ops):** has a GitHub origin, so at its next `update` it adds
  `Overrides: ops.no-remote — <reason>` or removes the remote.
- **wenest, macmini-ops, pg-shared:** no remote; at `update` they add `Backup:` with a
  destination or `none — <reason>`.
- **Every repo at `update`:** offered the survey (`docs.workstation`), the `VCS:` line
  (`docs.vcs`; absent still means git), and a `## Skills` check against `references/skills.md`.
- **Dev repos without a remote** get the `dev.remote` reminder at `update`.
- **No MUST becomes stricter for a `VCS: git` repo:** MUST rules only gain `VCS: none` variants,
  so no migration file. Phase 2 adds MUSTs only inside the new profile, which no repo uses yet:
  MINOR.

## Acceptance

- **Phase 1:**
  - `check_structure.py` passes.
  - `skeleton.py --vcs none` builds a repo that `--guide-repo` accepts.
  - §Survey is run on this Mac, and the result is checked against reality.
  - On a Windows host, §Survey runs without an execution-policy change, and its Outlook line
    matches the installed client.
  - One recommended skill is installed into a scratch repo, with its `## Skills` row, and an
    agent session in that repo finds and uses it.
- **Phase 2:**
  - `skeleton.py --profile work` passes `--guide-repo`.
  - §Adopt on a scratch folder writes a pointer that Claude Code loads after the external-import
    approval; an existing `AGENTS.md` is left untouched.
- **Phase 3:**
  - Each skill passes `check_structure.py`.
  - Each skill's own spec acceptance runs on a real Windows host.

## Open

- **Size:** the repo-guides skill is 893 lines today, against the ~700 target of the 2026-12-09
  spec. `references/survey.md` loads only at init and update. Revisit the target in phase 1.
- **New-Outlook detection:** the registry or plist key that says which Outlook is the default is
  unverified.
- **Host label:** whether `workstation.md` uses the hostname or a label the owner picks.
- **Retention:** company retention rules (mail or files that must be deleted after a period) may
  conflict with `conduct.no-destroy`. A deletion the policy requires still needs the owner's
  explicit word naming it; whether `security.md` may name standing deletions is open.
