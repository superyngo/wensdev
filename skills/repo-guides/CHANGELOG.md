# Changelog — repo-guides

## [5.13.0] - 2026-12-30

MINOR: two new SHOULD and relaxed MUST rules that keep their IDs, so no compliant repo becomes non-compliant (wensdev
ADR 0027, T84).

- New SHOULD `docs.working-preferences`: the owner's lasting preferences for work in a repo are dated lines in the instruction
  file's `## Working preferences`, written in the turn they are stated.
- New SHOULD `conduct.pace`: the owner may set `direct` (no mock-up, no confirmation, no wait for plan approval) or `run` (align once, then no
  questions until the goal is done), for the current task or until a date. It covers only in-repo changes git undoes.
- `conduct.approve-change`, `conduct.align-done`, `dev.plan-before-code`, `dev.bugfix-report`, `dev.remote`: name the pace as
  an exception. Under `direct` a bug-fix report still waits.
- `docs.authorization-list`: a repo may also list a push of the current branch and a deployment to the target the owner names.
  A deletion, a secret, a force push, pushing a tag, and publishing a release still always wait.

### Artifacts

- `instructions` v10: the pins of `conduct.align-done` and `conduct.approve-change` name the pace. In `dev`, the pins of
  `dev.plan-before-code` and `dev.bugfix-report` do too. `## Working preferences` is optional and never filled in by `update`.

## [5.12.1] - 2026-12-30

- profiles/work.md §Open lists the open points without rating the profile. No rule or template changes.
- Older entries of this changelog no longer say how much their evidence is worth.

## [5.12.0] - 2026-12-29

MINOR: guidance in two procedures and a script fix; no MUST and no template changes, so no compliant repo becomes
non-compliant (T81, T82).

- Procedures §Update: a scripted restamp or changelog entry keeps each file's line endings, checked by the diff's line
  counts before the commit. Seen in one repo, where a 4-line entry became a diff of the whole file.
- `skeleton.py`: adding to an existing `.gitignore` leaves its bytes as they are and uses its line ending. Before, it
  turned CRLF into LF and dropped blank lines at the end.
- Procedures §Route a finding: a lesson holds no concrete detail of a local environment and no name of another private
  repo; names of public repos and made-up examples may stay.

## [5.11.0] - 2026-12-29

MINOR: optional homes only; no MUST and no template changes, so no compliant repo becomes non-compliant (T80).

- Procedures §Route a finding: where a message for a later agent goes when git cannot hold it. Short-lived: a line in
  the repo's own `service-inbox/`. Lasting: the private repo that owns the fact, else a file beside the host index.
- `docs.service-inbox` and `docs.host-index` say the same for their part; the `dev` layout lists `service-inbox/` as optional.

## [5.10.0] - 2026-12-29

MINOR: one new SHOULD and two relaxed MUST rules that keep their IDs, so no compliant repo becomes non-compliant; no
template changes (wensdev ADR 0026, T78).

- New SHOULD `conduct.route-work`: work another repo owns is sent to that repo's service inbox, else its backlog, else
  the reply, and is not kept open where it was found. The sending repo alone decides whether to ask, and asking per
  item is the default. An item not sent yet is a row under Awaiting external.
- `docs.authorization-list` and `conduct.approve-change`: a repo may list sending under `## Authorized without asking`. A
  deletion, a secret, a push, and a remote connection still always wait.
- `conduct.backup-outside-git`: the inbox exemption covers an authorized line as well as an approved one.
- `conduct.sync-on-touch` keeps only this repo's own records; telling the other location moved to `conduct.route-work`.
- `nest`: exempt as the sender, because it is the owner's control center; it receives in its inbox only.
- `work`: sends to an inbox only, approved per item.
- SKILL.md: a profile may exempt itself from a core SHOULD in its own file, never from a MUST.

## [5.9.0] - 2026-12-29

MINOR: `init` gains a phase and one template changes; no rule is added or changed, so no compliant repo becomes
non-compliant (wensdev ADR 0025, T75).

- New phase Tools between Survey and Skeleton, on Windows: the tools the survey found missing are offered per profile
  ([references/tools.md](references/tools.md)), the owner picks and runs the winget commands, and the agent checks the
  result before `workstation.md` is written. The survey stays read-only and the agent never runs the install.
- In `work`, the base path is settled and `security.md` is laid down and filled before the offer.
- The Windows survey also looks for yq, sed (on PATH, then in Git for Windows), gh, pandoc, pdftoppm, and LibreOffice.
- Fixed: the `Requires` of `xlsx`, `docx`, and `pptx` left out packages and tools those skills need. New tokens
  `npm:<pkg>`, `pandoc`, `pdftoppm`. A missing Python or npm package is listed for approval and no longer drops the row.
- Run on a Windows 10 host: the new survey commands, two winget IDs in one command, and the PATH re-read (limits in tools.md).

### Artifacts

- `workstation` v2: yq joins the rg / fd / jq row; new rows for sed, gh (`dev`), and pandoc / pdftoppm / LibreOffice
  (`work`); a declined tool keeps its date. `update` carries the intro text only; an existing section gets the
  new rows at its next survey, never blank.

## [5.8.0] - 2026-12-27

MINOR: an optional folder and one SHOULD rule for `nest`, so no compliant repo becomes non-compliant; no template
changes (wensdev ADR 0024, T74).

- A nest may keep `repos/`: relative links to the repos the owner reaches often, never a real repo. The owner changes
  the set at any time; other repos keep an index row with their path, or none.
- `nest.linked-repo`: a change made from the nest in another repo, through a link or by its path, follows that repo's own
  rules and is recorded and committed there.
- procedures §Link a repo: link an existing or a new repo, unlink, replace the link of a repo that moved. §Fledge may
  end with a link.
- The weekly index-area check also asks that each link resolves and has a row.
- An existing nest may adopt `repos/` at its next `update`; the owner names what to link.

## [5.7.1] - 2026-12-26

PATCH: closes a gap in a rule added in 5.7.0; no template changes (wensdev T73).

- Fixed: `docs.adapted-source` exempted an unmodified skill from the license check as well as from the source record.
  Only the record differs: it follows `docs.skill-source`.
- Left out of the 5.7.0 entry: without a license that allows the use, or the author's permission, outside code or text
  is neither copied nor adapted, and only its ideas are used.

## [5.7.0] - 2026-12-26

MINOR: two new SHOULD rules in core/docs.md, so no compliant repo becomes non-compliant; no template changes (wensdev T73).

- `docs.rewrite-compare`: a shortened, merged or restructured document of rules or procedures is compared with the old
  text, rule by rule, by someone other than whoever rewrote it.
- `docs.adapted-source`: the license of outside code or text is checked before it is copied or adapted, and its source is
  recorded in the same commit. Short quotations and logs kept as a record are exempt; `docs.skill-source` still covers
  skills installed unmodified.
- SKILL.md §Find the rule names both.

## [5.6.2] - 2026-12-26

PATCH: `scripts/budget.py` no longer reports a correct link as broken; no rule or template changes (wensdev T72).

- Fixed: a reading-order link whose text is a backticked file name was counted twice, once by its text,
  and flagged "does not resolve". A backticked path that is not link text still counts.

## [5.6.1] - 2026-12-26

PATCH: `scripts/budget.py` reports what a changelog costs at a cold start; no rule changes (wensdev T69).

- It flags a `CHANGELOG.md` of over 16,000 bytes and three days that the reading order asks for whole.
- Fixed: the three most recent days were taken from `## [Unreleased]` only, so a repo that had just
  released was under-reported. Days under released sections now count.
- procedures §Documentation audit names the new flag.

## [5.6.0] - 2026-12-26

MINOR: repos on one host find each other's facts through a host index; a new SHOULD, and one rule
relaxed in place, so no compliant repo becomes non-compliant (wensdev T68, ADR 0023).

- core/docs.md: `docs.host-index`, new. `docs.workstation` relaxed: a repo writes no survey of a host
  whose survey the index places elsewhere.
- procedures §Initialize, §Survey, §Update and skills.md look at the index before a survey.
- scripts/skeleton.py writes the new instruction line. SKILL.md §Find the rule names the rule.
- Context overhead: one line, about 28 tokens, in each repo's instruction file.

### Artifacts

- `instructions` v8 → v9: the host index line, first under `## This repo`.
- `host-index` v1, new: a file per host, offered only to the `ops` or `nest` repo holding the survey.

## [5.5.0] - 2026-12-26

MINOR: a repo records which version of a design skill it was last checked against; a new SHOULD, so no
compliant repo becomes non-compliant (wensdev T66).

- core/docs.md: `docs.skill-baseline` — the `### Development skills` table in `CONTEXT.md`.
- procedures: §Check a newer skill version; §Documentation audit lists rows that are behind as notes;
  §Update offers the table only with a row to put in it.
- scripts/skeleton.py writes the empty table. SKILL.md §Find the rule names the rule.

### Artifacts

- `context` v4 → v5: `### Development skills` between Repo skills and Installed skills.

## [5.4.0] - 2026-12-25

MINOR: lessons for a shared skill get a home, and one rule is relaxed in place; no compliant repo becomes
non-compliant (wensdev T51).

- core/conduct.md: `conduct.backup-outside-git` exempts one approved line appended to a service inbox;
  `conduct.sync-on-touch` names the exemption. The pinned line in instruction files stays as it is.
- core/docs.md: `docs.service-inbox` — an inbox a repo only sends to is not one it reads. `docs.note` — a
  lesson for a shared skill carries its delivery state.
- procedures §Route a finding: a lesson that should change a shared skill is written as `Proposed` when it
  is learned. §Sweep tmp: the report suggests running `harvest-lessons` when there is something to send.
- SKILL.md §Related skills: `harvest-lessons`.

## [5.3.1] - 2026-12-23

PATCH: prompt-audit leftovers (wensdev T49).

- references/skills.md: the `wens-dev-principles` pin moves to `644e5af` (2.4.1); a repo that installed
  the older pin keeps it until it updates that skill.
- SKILL.md: the `Guide:` example carries `<version>`, not a fixed number.
- scripts/skeleton.py: the `nest` message names no personal path.

## [5.3.0] - 2026-12-23

MINOR: two rules relaxed in place and one pin reworded; no compliant repo becomes non-compliant.

- core/conduct.md: `conduct.approve-change` no longer covers the records `conduct.record-now`, or a rule
  that tightens it, requires inside the repo. The two MUST rules could not both be followed in a repo
  without an authorization list. Deletions, secrets, pushes and remote connections still wait.
- core/docs.md: `docs.authorization-list` names that exemption.
- profiles/dev.md: `dev.diff-review` — the author reviews every diff; a separate reviewer agent is for
  large or high-risk ones.
- SKILL.md and references/skills.md: `repo-docs` is called retired; the `work` profile exists.

### Artifacts

- `instructions` v7 → v8: the `conduct.approve-change` line names the records exemption.

## [5.2.0] - 2026-12-17

MINOR: two core SHOULD rules for records of other locations and for old backups (wensdev T38).

- core/conduct.md: `conduct.sync-on-touch` — a task that reads another location and finds this
  repo's record of it stale updates the record, or proposes a line for that location's intake;
  it stays on its task, never polls, and asks before any write outside the repo.
  `conduct.backup-ledger` — a pre-change backup sits beside the original as
  `<name>.bak-YYYYMMDD`, is recorded as a `Pre-change backup:` line, and is listed at the tmp sweep
  once its task's changelog entry is over 30 days old; remote ones are moved, never deleted
  unless the owner names the path.
- procedures §Sweep tmp: inventory, classify, execute, and checklist cover `Pre-change backup:` lines;
  each sweep records what it settled.
- profiles: nest index rows hold stable facts only and the weekly rewrite checks them locally;
  work sends requests only to a linked repo's inbox; ops never connects to sync and handles
  remote backups only inside an approved session.
- SKILL.md: router rows for both rules.

## [5.1.3] - 2026-12-17

PATCH: the work profile no longer depends on the dropped `local-resources` skill (wensdev T29).

- profiles/work.md: the `docs/reference/resources/` row states the index format itself; Mail and
  Office files go through an installed tool listed in `security.md`.
- scripts/skeleton.py: the resources README stub no longer names `local-resources`.

## [5.1.2] - 2026-12-17

PATCH: nest profile says where a project starts, not only when it leaves (wensdev T37).

- profiles/nest.md §Incubating: a new project idea starts in `incubator/<name>/` from its first
  note, evaluation included, never in an area's `log/`; work on a project that has its own repo is
  recorded in that repo. Layout: the `log/` row covers evaluations of purchases, vendors, or
  services only; the `incubator/` row says "from its first note".

## [5.1.1] - 2026-12-16

PATCH: §Update no longer restamps a landed record (wensdev T35).

- procedures §Update: a marker quoted in a code block or inline code, or in a landed `task-record`
  copy, is not a marker to update; the landed one keeps the version it landed with (`docs.freeze`).
  The checklist's "every marker carries `@` that version" excludes landed records.

## [5.1.0] - 2026-12-16

MINOR: new SHOULD rules and template changes that shrink what an agent reads at a cold start
(wensdev plan `docs/plan/2026-12-16-repo-guides-context-budget.md`, T34). No compliant repo
becomes non-compliant.

- New SHOULD `docs.backlog-archive`: Done keeps its 10 most recent rows; older rows move verbatim
  to `BACKLOG-done.md` beside the tracker at task close. `docs.backlog` clarified: that move is
  not deleting.
- New SHOULD `docs.changelog-window`: a repo that cuts no releases keeps 90 days under
  `## [Unreleased]`; older days move to `reference/changelog/YYYY.md` at the tmp sweep.
- procedures §Task close, §Sweep tmp (step 5), §Archive the changelog; `dev` cadence and `ops`
  changelog line point to the window; `classes.md` Living tracker home adds `BACKLOG-done.md`.
- `scripts/skeleton.py` writes the v4 reading order.
- New `scripts/budget.py <repo>` (stdlib, read-only): bytes and ~tokens a cold start reads per
  reading-order file and in total, with flags for Done rows over 10, `## [Unreleased]` days past the
  window, and unresolved reading-order links; §Documentation audit runs it.
- New SHOULD `docs.summary-line`: a `Summary:` line follows `Status:` in a Working record, the goal
  while unlanded and the outcome once landed, so `rg '^(Status|Summary): '` judges a folder without
  opening files; landed records are never backfilled (`docs.freeze`). §Lifecycle check lists
  unlanded records without one.

### Artifacts

- `context` v3 → v4: reading-order item 4 reads only the three most recent `### YYYY-MM-DD` days
  of `CHANGELOG.md` and the BACKLOG above `## Done`. `update` rewrites that one item and the
  marker; the rest of `CONTEXT.md` is untouched.
- `task-record` v1 → v2: a `Summary:` line after `Status:`. `update` offers the line only to
  unlanded task records; landed ones are frozen (`docs.freeze`) and keep their text.

## [5.0.0] - 2026-12-11

MAJOR: the `work` layout changes; migration in `references/migrations/v4-to-v5.md`. The `work`
profile becomes task-centric (wensdev ADR 0020, spec
`docs/spec/2026-12-11-repo-guides-work-task-centric.md`, T31). Other profiles change nothing but
the version.

- All tasks live in one `docs/plan/BACKLOG.md` with a `Project` column; work that spans sessions
  or has a deliverable gets a task record `docs/plan/YYYY-MM-DD-kebab.md`; events outside any task
  go to `docs/log/`.
- A project is a page `docs/reference/projects/<id>.md` listing every file location the owner
  names; `projects/<id>/` now holds only incubating projects.
- `work.project-index` retires into `work.task-home`; `work.ask-location` retires into
  `work.file-refs`. `work.mail-summary` and `work.retrospective` name the new paths.
- procedures: §New project rewritten; new §Graduate (files to the work folder on approval, page
  into `docs/reference/projects/`, incubator to the trash; repo-guides is not run there); §Adopt
  removed; the monthly location check becomes the file-reference check.
- `scripts/skeleton.py`: `work` lays down `docs/log/`, `docs/reference/projects/README.md`, the
  incubation `projects/README.md`, and the BACKLOG `Project` column.

### Artifacts

- `project-page` v1 replaces `project-readme` v1; new `task-record` v1; `pointer` v1 removed.
  Pointer files already written are reported for the owner to remove, never removed by `update`.

## [4.5.0] - 2026-12-11

MINOR: a new SHOULD, a clarified SHOULD, and procedure and survey fixes; no compliant repo
becomes non-compliant. From the first Windows run of the `work` profile (wensdev
`docs/audit/2026-12-11-repo-guides-work-windows-field-report.md`, T30).

- New core SHOULD `conduct.write-encoding`: shell file writes name their encoding, UTF-8 without BOM;
  Windows PowerShell 5.1 defaults are never relied on.
- `work.base-local` (clarified, same ID): the chosen path itself is checked, since under OneDrive
  Known Folder Move the shell's Documents and `%USERPROFILE%\Documents` differ.
- procedures §Initialize: `uv run --no-python-downloads <skill dir>/scripts/skeleton.py …` (no
  `python3`, no fixed minor); checklist adds no leftover `<…>` placeholders and asking the owner
  when git cannot read the user's identity.
- survey.md: Windows column verified; OS from the `CurrentVersion` registry key instead of CIM;
  `denied (sandbox)` recorded as unknown, never worked around; `winget` alias note; the base
  path's sync and reparse-point check.
- `scripts/skeleton.py`: PEP 723 `requires-python >=3.9`; `NOW.md` stamped with this week's
  Monday.

## [4.4.0] - 2026-12-10

MINOR: a template change `update` can carry. wensdev ADR 0019; plan
`docs/plan/2026-12-10-repo-guides-4.4.0.md` (T29).

- `SKILL.md` §Layers: user-level instructions no longer override the five `work` MUST rules
  (`work.send-gate`, `work.data-boundary`, `work.classify-first`, `work.approved-software`, and `work.endpoint-safe`); the stricter applies.

### Artifacts

- `instructions` v6 → v7: the precedence line adds the five `work` MUST rules; the
  `conduct.scratch-not-evidence` and `conduct.task-commit` lines give their `VCS: none` reading.

## [4.3.0] - 2026-12-10

MINOR: a new profile; its MUST rules bind only repos that declare `Profile: work`. Spec: wensdev
`docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` §Phase 2 (T29); ADR 0018.

- New profile `work` (`references/profiles/work.md`): a person's base for project work on an
  employer's machine. Five MUST (`work.send-gate`, `work.data-boundary`, `work.classify-first`,
  `work.approved-software`, `work.endpoint-safe`) and eleven SHOULD rules; projects in the base or
  external with a pointer file; playbooks, domain notes, and a learning loop.
- procedures: new §New project and §Adopt (`work`; nest may use Adopt later); §Initialize names
  `work.base-local`, fills `security.md` before the Skills phase, and checks each install against
  `work.approved-software`; §Documentation audit gains the `work` location check.
- A new profile no longer needs a real repo first; it states unproven points in `## Open`
  (profiles/README.md, SKILL.md §Extending, procedures §Initialize, `skeleton.py`).
- `scripts/skeleton.py --profile work`: the dev folder set, `NOW.md`, `service-inbox/` (ignored
  except `README.md` with git), `projects/README.md`, three seeded playbooks,
  `docs/reference/resources/`, and `docs/reference/security.md`.

### Artifacts

- New `project-readme` v1, `playbook` v1 (with seed stages for `research-report`, `event-plan`,
  `product-design`), `security` v1, and `pointer` v1. `update` carries none of them to dev, ops,
  or nest repos.

## [4.2.0] - 2026-12-10

MINOR: a compliant git repo stays compliant; `update` offers the new SHOULD rules. Spec: wensdev
`docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` §Phase 1 (T29); ADRs 0015–0017.

- VCS optional: `CONTEXT.md` `VCS: git|none` (`docs.vcs`, absent = git). With `VCS: none` a task's
  unit is its changelog entry and its undo the task snapshot under `docs/tmp/snapshots/`
  (`conduct.task-commit`); `conduct.scratch-not-evidence`, `conduct.backup-outside-git` (why
  line), `docs.tmp`, `docs.service-inbox`, `docs.authorization-list`, and class `Outside git`
  gain their `VCS: none` wording, IDs kept.
- New SHOULD: `docs.vcs`, `docs.backup-destination` (a repo with no remote names a `Backup:`),
  `docs.workstation`, `docs.skill-source`, `dev.remote`, `ops.no-remote`, `nest.no-remote`.
- procedures §Initialize is Survey → Skeleton → Skills → Backup; new §Survey with commands in
  `references/survey.md` (macOS verified; Windows unverified); recommended skills in
  `references/skills.md`; §Task close, §Update, §Sweep tmp (task snapshots: Backup for 30 days
  after the task's changelog entry, then Stale, one batch), and §Fledge gain `VCS: none` steps.
- `scripts/skeleton.py --vcs git|none` (none writes no `.gitignore`; omitted, it reads an existing
  `CONTEXT.md` `VCS:` line, else git); `CONTEXT.md` carries `VCS:` and `## Skills`. §Initialize runs
  it with `uv run --no-python-downloads`, or any Python 3 the survey found.

### Artifacts

- `context` v2 → v3: `VCS:` and `Backup:` lines, the `docs/tmp/` row names `snapshots/`, and
  `## Skills` with `### Repo skills` and `### Installed skills` tables. A flat pre-4.2.0
  `## Skills` table reads as repo skills.
- New `workstation` v1: `docs/reference/workstation.md`, written by §Survey.

## [4.1.0] - 2026-12-10

- dev profile §Cadences: a repo that cuts no releases sweeps `docs/tmp/` at its first session of
  each month (wensdev ADR 0013, BACKLOG T28).

## [4.0.0] - 2026-12-10

MAJOR: a 3.x repo must re-pin; see
[references/migrations/v3-to-v4.md](references/migrations/v3-to-v4.md). Findings and decisions:
wensdev `docs/audit/2026-12-10-conduct-on-merits.md` (T23, proposals P1–P7, all approved).

- Tightened under new IDs: `conduct.align-first` → `conduct.align-done` (also states what done
  looks like and how it will be checked); `nest.file-every-fact` → `nest.file-dated-fact` (each
  fact carries the date it was learned); `nest.owner-scope` → `nest.owner-decides` (never add to
  the owner's files unasked; a suggestion goes in the reply, once); `dev.self-review` →
  `dev.diff-review` (a separate reviewer agent when one is available).
- Relaxed in place: `conduct.approve-change` exempts kinds of change the instruction file
  authorizes, inside the repo and undone by git, never a deletion, a secret, a push, or a remote
  connection. The ID is kept, per §Citation and versioning (the audit's P2 proposed a new one).
- New SHOULD: `docs.authorization-list` (the list lives only in the instruction file's
  `## Authorized without asking`; none means nothing is authorized; it never covers
  `dev.plan-before-code`, `dev.bugfix-report`, or `ops.remote-gate`), `conduct.handoff`,
  `conduct.report-conflict`.

### Artifacts

- `instructions` v5 → v6: the `conduct.align-first` pin becomes `conduct.align-done`; the
  `conduct.approve-change` pin names the authorization list.

## [3.2.0] - 2026-12-10

- User-level instructions (the file an agent tool loads for the user) are outside the guide.
  `SKILL.md` §Layers: on a contradiction they win, except `conduct.no-destroy`,
  `conduct.no-secrets`, `conduct.backup-outside-git`, and `ops.remote-gate`, where the stricter
  applies (was: the stricter applies everywhere). `core/conduct.md` preamble no longer describes
  how a global prompt is shared (wensdev ADR 0012).
- New procedures §Fledge: a nest `incubator/` project runs §Initialize in its new repo first,
  then its content is seeded into the new layout, with a checklist; `profiles/nest.md` links it.
- `scripts/skeleton.py` and §Initialize lay down the whole structure up front: `docs/note/` in
  every profile (dev listed it as optional), `docs/tmp/.gitkeep`, and root `scripts/README.md`
  (`Tool | Purpose | Called by`), each indexed in `CONTEXT.md`. No rule change.

### Artifacts

- `instructions` v4 → v5: one line after "Follow the conduct…" stating the precedence of
  user-level instructions.

## [3.1.1] - 2026-12-09

- Fix: `scripts/skeleton.py` pinned each MUST rule in `AGENTS.md` as "`<id>` — see repo-guides
  references/…"; it now writes the instructions template's one-line text for core rules and the
  profile Conduct table's Rule text for profile rules (T21). No artifact or rule change.

## [3.1.0] - 2026-12-09

- New `archive` entry point (capability `workflow`): `/repo-guides archive` routes to the
  existing [procedures §Archive the changelog](references/procedures.md#archive-the-changelog).
- New `scripts/skeleton.py <repo> --profile dev|ops`: create-if-absent, lays down
  procedures §Initialize's skeleton (CONTEXT.md, AGENTS.md, CLAUDE.md, CHANGELOG.md, the
  profile's folders with a stub README, BACKLOG.md, `.gitignore`), reading this skill's own
  references/ at run time. `nest` is not scripted. Close T4.

## [3.0.0] - 2026-12-09

MAJOR: a 2.x repo must pin new MUST rules; see
[references/migrations/v2-to-v3.md](references/migrations/v2-to-v3.md). Findings and decisions:
wensdev `docs/audit/2026-12-09-conduct-rules.md` (T18).

- `core/conduct.md` states that the guide is the home of every rule a repo relies on; an
  owner's global prompt only adds personal habits.
- Clarified or relaxed in place (IDs kept): `conduct.align-first` exempts a request that changes
  nothing; `conduct.approve-change`: an approved plan covers the steps it lists;
  `conduct.no-destroy` allows a deletion the owner names explicitly.
- Tightened under new IDs: `conduct.task-close` (SHOULD) → `conduct.task-commit` (MUST);
  `dev.bugfix-gate` → `dev.bugfix-report` (the report ends the turn; no fix exempt).
- Merged: `ops.service-inbox` and `nest.service-inbox` → core `conduct.service-inbox` (MUST, for a
  repo that has or reads a service inbox).
- New SHOULD: `conduct.owner-word`, `dev.minimal-change`, `dev.sync-first`, `dev.self-review`.
- `docs.instruction-file`: the one-line `CLAUDE.md` is always present; `--guide-repo` notes a repo
  without one.
- Versioning: a tightened rule is a new ID; a relaxation or a clarification keeps its ID.

### Artifacts

- `instructions` v3 → v4: pins `conduct.task-commit` and `conduct.service-inbox` added;
  `ops.service-inbox` / `nest.service-inbox` / `dev.bugfix-gate` pins replaced; the
  `align-first`, `approve-change`, `no-destroy` lines reworded.

## [2.0.1] - 2026-12-09

- Instruction template prose states what Claude Code and omp load (one-line `CLAUDE.md` read
  as `AGENTS.md`; a separate `CLAUDE.md` or a link hides it; an ancestor `CLAUDE.md` hides an
  `AGENTS.md`-only repo from Claude Code; project skills in `.claude/skills/`), citing wensdev
  `docs/reference/instruction-file-loading.md` (T20). No artifact change.

## [2.0.0] - 2026-12-09

MAJOR: a 1.x repo must pin new MUST rules; see
[references/migrations/v1-to-v2.md](references/migrations/v1-to-v2.md) (ADR 0011).

- Core conduct gains rules every profile shares: `conduct.verify-real` (MUST),
  `conduct.no-secrets` (MUST), `conduct.backup-outside-git` (MUST), `conduct.read-only-first`
  (SHOULD). Retired into them: `dev.verify-real`, `ops.verify-real`, `ops.no-guess-secret`,
  `nest.no-secrets`, `ops.backup-first`, `ops.read-only-first`.
- Core docs gains `docs.tools` (SHOULD: tools in root `scripts/` for every profile; profiles
  without a build use what the host OS provides), `docs.repo-skills` (CONSIDER),
  `docs.service-inbox` (CONSIDER), `docs.one-home` (SHOULD).
- `ops.service-inbox` and `nest.service-inbox` (MUST): triage the service inbox at session start.
- `nest`: `INBOX.md` retired, `service-inbox/` is the one intake; `incubator/<name>/` is Living
  canonical with the fledge procedure; Cadences carry session start; `## Open` settled and removed.
- Capture queue's default home is `service-inbox/`; its Layout row states whether it is tracked.

### Artifacts

- `instructions` v2 → v3: three pins added under `## Pinned MUST rules`
  (`conduct.verify-real`, `conduct.no-secrets`, `conduct.backup-outside-git`).

## [1.2.0] - 2026-12-09

- New rule `docs.instruction-file` (SHOULD): the instruction file is `AGENTS.md`; `CLAUDE.md`,
  where present, is the single line `@AGENTS.md`. Claude Code does not follow a plain link and
  skips an `AGENTS.md`-only folder below an ancestor `CLAUDE.md`. `init` writes both files;
  `audit` and the migration from `repo-docs` check it. Templates unchanged.
- To align a repo: move the content of `CLAUDE.md` into `AGENTS.md` (`git mv` when only
  `CLAUDE.md` exists), then make `CLAUDE.md` the line `@AGENTS.md`.

## [1.1.2] - 2026-12-09

- Frontmatter: `description` is quoted so the file parses as strict YAML (its unquoted `: ` broke
  `yaml.safe_load`; lenient loaders such as omp accepted it). Wording unchanged.

## [1.1.1] - 2026-12-09

- Fix: procedures §Update step 4 takes a template change as one diff from just before the
  commit that introduced `v<N+1>` to `HEAD`. The old `git log -p -S` form missed every step
  after `v<N+2>`, so a repo three or more template versions behind lost changes. Templates
  unchanged.

## [1.1.0] - 2026-12-09

- New capability `update` (`/repo-guides update`, procedures §Update): brings a repo set up by
  `init` to the current version — baseline from `Guide:` and markers, changelog since then,
  new rules checked and MUST rules pinned, template changes offered as hunks, markers restamped.
- `argument-hint: [init|audit|update]`; `init` stamps markers and the `Guide:` line with the
  skill version; the documentation audit reports a `Guide:` or marker behind the skill version.
- Versioning is semver (ADR 0009): MAJOR is the former `v<N>` contract; `docs.profile` reads
  `Guide: repo-guides <version>`, and a legacy `Guide: repo-guides v1` is read as `1.0.0`, so no
  repo becomes non-compliant.

### Artifacts

- `context` v1 → v2: `Guide: repo-guides v1` → `Guide: repo-guides <version>`; marker stamped
  `@<version>`.
- `instructions` v1 → v2: `Guide: repo-guides v1` → `Guide: repo-guides <version>` in the first
  line; marker stamped `@<version>`.
- `folder-readme`, `backlog` stay v1; their markers gain `@<version>` on the next `update`.

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: init, audit, guide.
