# Procedures

Each is done when every box is ticked.

## Initialize

In the first commits, before the first feature or operation is recorded, in five phases:
Survey → Tools → Skeleton → Skills → Backup.

**Survey** ([§Survey](#survey)), or the host's existing one when the host index names it. Its result,
as the Tools phase leaves it, sets `VCS:` (`docs.vcs`) and whether `skeleton.py`
can run. A new survey is held until the skeleton exists, then written to
`docs/reference/workstation.md` (`docs.workstation`).

**Tools.** On Windows, where a tool of [tools.md](tools.md) for the profile is missing. A listed tool the
survey has no row for is checked first with its command in [survey.md](survey.md).

- In `work`, two things come before the offer: settle the base path (`work.base-local`, from the survey's
  sync-folder line), then `docs/reference/security.md`. Where the file is absent, lay it down by hand from
  the `security` template, marker stamped; an existing one is kept. The owner fills what is empty
  (`work.approved-software`). `skeleton.py` keeps the file.
- Offer the missing tools as tools.md says. The owner picks and runs the install; the agent checks the
  result and updates the held survey with it, declined tools included. Where the host index names another
  repo's survey, the result is a line for that repo (`conduct.route-work`).
- Nothing missing, or another OS: go on.

**Skeleton.** `dev`, `ops`, and `work`:
`uv run --no-python-downloads <skill dir>/scripts/skeleton.py <repo> --profile dev|ops|work --vcs git|none`
(uv runs the file with any installed Python that meets its `requires-python`, so neither a
`python3` command nor a fixed minor version is needed; without uv, any Python 3 the survey found;
the script uses only the standard library) lays down steps 1-6 below, create-if-absent — safe to run again, and to run after hand-editing
some of it. Without Python, the agent lays them down by hand from [templates.md](templates.md).
`nest` is not scripted (see profiles/nest.md). In `work`, the base path follows
`work.base-local`, judged from the survey's sync-folder line, and the owner fills
`docs/reference/security.md` before the Skills phase, if it was not filled in Tools.

1. `docs/reference/glossary.md` (`docs.glossary`).
2. The folder set or the profile's layout, each `README.md` stub with an empty `## In progress`;
   `docs/note/README.md` and `docs/tmp/.gitkeep` in every profile, and root `scripts/README.md`
   (`docs.tools`), so the whole structure exists before anything needs it.
3. `CONTEXT.md` and `AGENTS.md` from [templates.md](templates.md), each marker and the `Guide:`
   line stamped with this skill's `metadata.version`, `VCS:` from the survey; `CLAUDE.md` is the
   line `@AGENTS.md`.
4. `CHANGELOG.md` with only `## [Unreleased]`; the empty backlog.
5. Where VCS is git: `.gitignore` with `docs/tmp/*-scratch/`; in `work` also `service-inbox/*`,
   `!service-inbox/README.md`, and `projects/*/files/`.
6. In `work`: `NOW.md`, `service-inbox/README.md`, `docs/plan/BACKLOG.md` with the `Project`
   column, `docs/log/README.md`, `docs/reference/projects/README.md`, `projects/README.md`
   (incubation only), `docs/reference/resources/README.md` (shapes in `skeleton.py` `work_files`), the three seeded
   playbooks from the `playbook` template and its seed table, and `docs/reference/security.md`
   from the `security` template.

**Skills.** Read [skills.md](skills.md) for the profile and drop entries whose `Requires`
the survey fails. For each remaining entry, skip it if the agent already offers the skill;
otherwise ask the owner. Download only what the owner approves, at the pinned ref (a download is
a remote connection, `conduct.approve-change`), then record it (`docs.skill-source`) and confirm
the instruction file points to `## Skills` (`docs.repo-skills`), since not every agent tool loads
`.agents/skills/`. A `work` repo fetches into `docs/tmp/` first, reports the skill's scripts and
network calls, and installs on a second approval (`work.approved-software`).

**Backup.** In dev, propose a remote (`dev.remote`). With no remote, the owner names the destination or declines with a reason
(`docs.backup-destination`).

- [ ] `CONTEXT.md` has `Guide: repo-guides <version>`, one `Profile:`, and `VCS:`; every folder
      row resolves.
- [ ] `docs/reference/workstation.md` has a section for this host, or the host index names its owner.
- [ ] On Windows, every missing tool of the profile was offered, was declined before, is not allowed by
      `security.md`, or had no working source; the workstation section, or the line for the repo
      that owns it, shows what a check found after the install, not what was picked.
- [ ] Every installed skill is under `## Skills` `### Installed skills`.
- [ ] With no remote, a `Backup:` line (destination or `none — <reason>`) is present.
- [ ] Every template marker carries `@<version>`.
- [ ] The instruction file pins every MUST conduct rule of core and the profile.
- [ ] `AGENTS.md` holds the instructions; `CLAUDE.md`, if present, is `@AGENTS.md`.
- [ ] `scripts/`, `docs/note/`, and `docs/tmp/` exist (and are tracked, where VCS is git).
- [ ] No `<…>` placeholder is left in `AGENTS.md`, `CONTEXT.md`, or `NOW.md`: each is filled or
      its line removed.
- [ ] Where git cannot read the user's identity (an agent sandbox may hide the global config),
      the owner was asked how to commit; no identity was set on the agent's own guess.
- [ ] Nothing outside `docs/` except root files, `scripts/`, `.agents/skills/`, and the
      profile's mapped paths.

## Survey

A read-only inventory of what the host offers, run at §Initialize and offered at §Update. The
agent runs the commands in [survey.md](survey.md) one by one for the host's OS; a script is
optional. It records only what a decision uses: each item maps to a `Requires` token in
[skills.md](skills.md), to a script's need, or to a row of [tools.md](tools.md).

First read the host index (`docs.host-index`). When it names a survey of this host in another repo,
use that one and write none here; a tool it has wrong is a line for that repo
(`conduct.route-work`). An `ops` or `nest` repo that holds the survey offers to add its row, from
the `host-index` template: the index is outside git, so it waits for approval, and an existing one is
backed up first (`conduct.backup-outside-git`).

Never in the survey: `Win32_Product` (it triggers MSI repair), `-ExecutionPolicy Bypass`,
`-EncodedCommand`, WSH scripts, network calls, installs (uv can fetch Python without admin; that
is an install, gated by `conduct.approve-change` and, in `work`, `work.approved-software`), starting Office apps, reading file or mail
content. Browser profile display names and sync-folder names can carry a person's or company's
name; they are recorded as directory ids and environment-variable paths.

- [ ] Unless the host index names another owner: one dated section for this host in `docs/reference/workstation.md`, from the `workstation`
      template; paths written with environment variables.
- [ ] Each missing shell tool names its fallback; the survey itself installed nothing. A re-survey keeps
      each `declined` date.
- [ ] `docs/reference/README.md` lists `workstation.md` where the repo has one.

## Fledge

A nest `incubator/<name>/` becomes its own repo once the owner approves (profiles/nest.md).

1. **Profile.** The owner picks `dev` or `ops` for the new repo.
2. **Skeleton.** Create the empty repo and run §Initialize there (`skeleton.py <repo> --profile …`),
   before any content is copied.
3. **Seed.** Move the folder's content to its homes in the new repo:
   - `README.md` "what" → root `README.md` and the `CONTEXT.md` intro; its terms → glossary.
   - "Current state" facts → `docs/reference/`; "next step" → the first `BACKLOG.md` Open rows.
   - Drafts → `docs/spec/` as dated records with `Status: Draft`; a settled, ADR-scope choice →
     `docs/adr/`.
   - Prototype code → the profile's source layout; helper tools → `scripts/` with headers.
4. **First commit** names the origin (`from <nest repo> incubator/<name>@<commit>`); with
   `VCS: none`, the first changelog entry names it.
5. **Nest side.** Add a row to the matching index area linking the new repo (`docs.one-home`),
   then move `incubator/<name>/` to the OS trash (`conduct.no-destroy`) in one commit (with
   `VCS: none`, one changelog entry). When the owner wants the new repo within reach, link it in the
   same commit ([§Link a repo](#link-a-repo)).

- [ ] The new repo passes §Initialize's checklist.
- [ ] Every file of `incubator/<name>/` has a home in the new repo or was dropped by the owner.
- [ ] The nest index area links the new repo; no fact is left in both places.

## Link a repo

`nest` only. Each case waits for the owner's word (`nest.owner-decides`). Before the first link, ask
which folder new repos are created in and write it in `repos/README.md`.

- **An existing repo.** From the base's root, `ln -s <path> repos/<name>`, the name being the repo's
  own and the path relative to `repos/`, not to the root: a repo beside the base is `../../<name>`.
  Check that `repos/<name>/` lists the intended repo. Add its index-area row, or replace the path in
  the row it has with the link.
- **A new repo.** Create it in the folder `repos/README.md` names, never in `repos/`, run §Initialize
  there, then link it. An idea not ready to be a repo starts in `incubator/`.
- **Unlink.** Move the link itself to the OS trash, named without a trailing slash; the repo is not
  touched. The row takes the path back, or goes if the owner drops it.
- **A repo that moved.** Unlink the old one as above, then link the new path; the row needs no change.
  Never run `ln` over an existing link: it would write the new link inside the linked repo.

- [ ] Every entry in `repos/` but `README.md` is a link that resolves.
- [ ] Each has an index-area row, and no row repeats its path.
- [ ] The link and any row change are in one commit (with `VCS: none`, one changelog entry); linking
      wrote nothing in the linked repo.

## New project

`work` only. An existing project is recorded the same way, its folders listed in `## Files`.

1. Ask the type (a playbook) and whether a work folder exists. Never scan for folders
   (`work.file-refs`).
2. With one: create `docs/reference/projects/<YYYY>-<kebab>.md` from the `project-page` template,
   `Status: Active`, each location the owner names in `## Files` (real absolute path, sharing or
   sync in Notes). A location that is itself a guide repo (a `CONTEXT.md` with `Guide:`) is a
   linked repo: one `## Files` row; its progress stays there.
3. Without one: create `projects/<YYYY>-<kebab>/README.md` from the same template,
   `Status: Incubating`, with `projects/<id>/files/` as its `## Files` row, and the empty
   `files/` folder.
4. Add the row to `docs/reference/projects/README.md` and a first row to `docs/plan/BACKLOG.md`
   with this Project id (`work.task-home`).
5. Write nothing in a work folder; a new work folder is created only on approval.

- [ ] The page has `Type:` and `Status:`; the index lists it; BACKLOG has a row for it.
- [ ] No file was written outside the base.

## Graduate

`work` only. Runs when the owner names the work folder of an incubating project.

1. List what moves (the content of `projects/<id>/files/`) and where to, naming any sharing or
   sync on the destination, and wait for approval (`work.file-refs`).
2. Copy the files there and check the copy (count, size, and a hash per file), as
   `work.operate-on-copy` asks; on any mismatch stop and report.
3. Move `README.md` to `docs/reference/projects/<id>.md`, set `Status: Active`, and replace the
   `projects/<id>/files/` row in `## Files` with the work folder.
4. Move `projects/<id>/` to the OS trash (`conduct.no-destroy`); update the index row.
5. Write nothing else in the work folder: no `AGENTS.md`, `CONTEXT.md`, or other agent file;
   repo-guides is not run there.
6. Log the graduation in `docs/log/YYYY-MM-DD-<id>-graduated.md` (source, destination, file
   count).

- [ ] Every file is at its destination, or the owner dropped it.
- [ ] No record is left in `projects/<id>/`; the work folder holds no agent file.

## Update

Run when the owner asks (`/repo-guides update`), or when the repo's `Guide:` line or a template
marker is behind this skill's `metadata.version`. The repo's own text is never overwritten
without the owner's yes.

1. **Baseline.** Read `Guide: repo-guides <version>` in `CONTEXT.md` (legacy `v1` = `1.0.0`)
   and every `<!-- repo-guides template <name> v<N> @<version> -->` marker. A file made from a
   template but without a marker is v0. A marker without `@` takes the `Guide:` version. Not
   markers: one quoted in a code block or inline code, and one in a landed `task-record` copy
   (`Status:` past `Draft`/`Approved`/`In progress`), which keeps the version it landed with
   (`docs.freeze`); steps 4–5 skip both.
2. **What changed.** Read the [skill changelog](../CHANGELOG.md) entries newer than the oldest
   baseline. For each MAJOR crossed, apply `migrations/v<M-1>-to-v<M>.md` first.
3. **Rules.** For every rule added or changed in those entries, check the repo against it. A new
   MUST conduct rule of core or the profile is pinned in the instruction file
   (`docs.instruction-index`).
4. **Templates.** For each marker whose `v<N>` is behind [templates.md](templates.md), take the
   change from the `### Artifacts` lines. With the skill's git history available, diff from just
   before the commit that introduced `v<N+1>` to now, which covers every step to the current
   version:
   `d="$(dirname "$(realpath <skill>/SKILL.md)")"; c="$(git -C "$d" log --format=%H -S 'template <name> v<N+1>' -- references/templates.md | tail -1)"; git -C "$d" diff "$c^" HEAD -- references/templates.md`
   Keep the hunks inside template `<name>`'s block and present them. The owner accepts or skips
   each one, and text outside the hunks stays as the owner wrote it.
5. **Close.** Restamp every reviewed marker `v<N> @<version>`. Set `Guide: repo-guides <version>`.
   Offer any template added since the baseline (a new `### Artifacts` entry), not ones the owner
   left out at `init`; offer [§Survey](#survey) when this host has no section in
   `workstation.md` and the host index names no owner (on Windows followed by §Initialize Tools), and a `VCS:` line, a `Backup:` line (no remote), and the `## Skills`
   split when missing. Offer `### Development skills` only with a row to put in it
   (`docs.skill-baseline`). Commit once with explicit paths, listing skipped hunks in the body; with
   `VCS: none`, the changelog entry lists them, and the task snapshot is the undo.
   A scripted restamp or changelog entry keeps each file's line endings: in Python, open with
   `newline=""` for both reading and writing, and end new lines as the file does. Text mode turns every
   CRLF into LF, and the whole file into a diff.

- [ ] `git diff --numstat`, before the commit, counts only the lines meant to change (with `VCS: none`,
      compare with the snapshot).
- [ ] `Guide:` equals this skill's `metadata.version`; every marker outside a landed record
      carries `@` that version.
- [ ] Every MUST conduct rule of core and the profile is pinned.
- [ ] Skipped hunks are named in the commit body (with `VCS: none`, in the changelog entry).

## Check a newer skill version

For a row of `CONTEXT.md` `### Development skills` (`docs.skill-baseline`). Compare when the skill is
loaded for work in the covered area, and in the documentation audit; a PATCH difference is ignored.
When behind, tell the owner; the check is work of its own.

1. Read the skill's changelog entries newer than `Checked against`. For `unknown`, read the skill's
   current rules for the covered area instead.
2. Check what `Covers here` names against them.
3. Open a backlog row for each gap; fixing it is a separate task.
4. Set `Checked against` and `Date` in the same commit. A spec or plan keeps the version it was
   written under (`docs.freeze`).

- [ ] Every entry since the old version was checked or does not touch the covered area.
- [ ] Each gap has a backlog row; the number moved only after the check.

## Route a finding

Ask in order, for each piece:

| Question | Home |
|---|---|
| Should a skill shared by several repos change? | `note/<topic>.md`, written when it is learned: a numbered lesson with its evidence, ending in `- Proposed → <skill>: <change>`. No concrete detail of a local environment (host, user or account names, machine paths, addresses) and no name of another private repo: say it generically. Names of public repos and made-up examples may stay |
| Work on something another repo owns? | That repo's inbox or backlog (`conduct.route-work`); in `work`, its inbox only; in a nest, see its Control center |
| Must a later agent know it, but git cannot hold it (a private fact in a public repo)? | Ends once acted on: a line in this repo's own `service-inbox/` (`docs.service-inbox`). Lasting: a document of the private repo that owns the fact, else a file beside the host index (`docs.host-index`). Never scratch, never a secret; both the inbox and the index folder are on one machine with no git backup |
| How the owner wants work done here, from now on? | A line in the instruction file's `## Working preferences` (`docs.working-preferences`); a permission goes in `## Authorized without asking` |
| True on another system or project? | `note/<topic>.md` |
| A step the next person will need? | Edit that step in `reference/`, link the note |
| True only of specific systems? | `reference/` |
| What happened that day? | The dated record (or nest Event log) |
| Reverses an ADR-scope decision? | A new ADR |
| A new term? | Glossary |
| Left to do? | The backlog |

Then link both ways: the record links the note; the note's `## Cases` links the record.

A `Proposed` lesson is a record, not a delivery: the owner sends it with the `harvest-lessons` skill, which
owns the later states, or by hand.

## Task close

- [ ] Every finding and follow-up is in its file (`conduct.record-now`); paths stated.
- [ ] Work another repo owns was sent there, or proposed in the reply with its Awaiting external row
      (`conduct.route-work`; a nest is exempt).
- [ ] Scratch triaged: a conclusion is an `audit/` record, a recurring check is tooling, the rest
      stays in one dated task directory whose path is stated (`docs.audit`).
- [ ] Changelog entry under today's `### YYYY-MM-DD`; indexes and affected docs updated.
- [ ] Done holds at most 10 rows; older rows moved verbatim, order kept, to `BACKLOG-done.md`
      beside the tracker (`docs.backlog-archive`).
- [ ] One commit for the task (`conduct.task-commit`); with `VCS: none`, the changelog entry is
      the task's unit, and its task snapshot `docs/tmp/snapshots/YYYY-MM-DD-<task-kebab>/` holds
      a copy of every document it changed (relative paths kept, `Outside git` files skipped),
      taken before each file's first change, plus `CREATED.md` listing the files it created.

## Sweep tmp

At the profile's cadence. Report and stop; approval every time.

1. **Inventory** each top-level entry under `docs/tmp/`, `docs/tmp/*-scratch/`, and
   `docs/tmp/snapshots/`: size, last modified, tracked or not; list build-output directories.
   Add each `Pre-change backup:` line in the records and changelog entries
   (`conduct.backup-ledger`) whose task's changelog entry is over 30 days old, unless an earlier
   sweep's changelog entry already settled that path or a local path is gone: a local path
   checked for existence, a remote one listed as "check in the next approved session"
   (`ops.remote-gate`).
2. **Classify**: Promote (cite or re-run later → land it first), Regenerable (build output,
   re-fetchable clones), Backup (never stale by age; ask per item), Stale (30 days untouched and
   unreferenced), Live. A task snapshot is Backup until 30 days after its task's changelog
   entry, then Stale; stale snapshots are listed as one batch. A listed pre-change backup stays
   Backup: age only decides when it is listed; ask per item.
3. **Report** the table and wait for approval. When a lesson in `docs/note/` is still `Proposed`, or
   `docs/note/README.md` has a `## Harvest` block, add one line suggesting that the owner run
   `harvest-lessons`; never start it. Skip the line when the block reads `Inbox: none`.
4. **Execute** what was approved: tracked Stale → `docs/tmp/archive/YYYY-MM.tar.gz` plus `git rm`
   in one commit; untracked Stale and Regenerable → OS trash (`conduct.no-destroy`). With
   `VCS: none`, nothing is tracked: Stale goes to the OS trash, the snapshot batch on one
   approval. Approved pre-change backups: local → OS trash; remote → per `conduct.backup-ledger`.
   The sweep's changelog entry records each path trashed, kept, or moved on its host.
5. **Changelog window** (`docs.changelog-window`), in a repo that cuts no releases: list the
   `## [Unreleased]` days older than 90 days in the same report; on approval move them per
   §Archive the changelog.

- [ ] Promote entries landed before their scratch copy moved.
- [ ] No build output or backup in a tarball; nothing removed with `rm` except a remote backup
  path the owner named for deletion.
- [ ] Each listed pre-change backup was trashed on approval, kept with a reason, or left for an
  approved remote session, and the changelog entry says which.
- [ ] Where VCS is git, `git check-ignore docs/tmp/<agent>-scratch` succeeds.

## Lifecycle check

```sh
rg --files-without-match '^Status: ' docs/{spec,plan,debug,audit} --max-depth 1 -g '*.md' -g '!README.md' -g '!BACKLOG.md'
```

- [ ] Every folder `README.md` row agrees with its file's `Status:`.
- [ ] No executed plan reads `Draft`; no evaluation left live after its MOP shipped.
- [ ] Every unlanded record (`Draft`, `Approved`, `In progress`) has a `Summary:` line
      (`docs.summary-line`); landed records are not backfilled.
- [ ] No backlog row that reads done sits in Open; IDs are unique.

## Documentation audit

Structure: every file indexed, filenames match their lifecycle, links and inline-code paths
resolve, no History or TODO in reference. Accuracy: re-count counted claims, check behavior claims
against reality and against other documents, diff the changelog against reference; `CLAUDE.md`
is `@AGENTS.md` (`docs.instruction-file`). In `work`, the file-reference check, report only, never
fixed silently: every path in a project page's `## Files` still exists where this host can reach
it, and a linked repo's `CONTEXT.md` still has `Guide:`. Land it as
`docs/audit/YYYY-MM-DD-documentation-audit.md` and schedule the defects. Version: the `Guide:`
line and template markers against this skill's `metadata.version`; anything behind is a defect
whose fix is [§Update](#update). Skills: list each `### Development skills` row a MAJOR or MINOR
behind the installed skill, and each `unknown`, as a note, not a defect
([§Check a newer skill version](#check-a-newer-skill-version)). Budget: run `uv run --no-python-downloads
<skill>/scripts/budget.py <repo>` and put its cold-start total in the record; each flag it prints
is a defect (`docs.backlog-archive`, `docs.changelog-window`, a changelog read whole, an unresolved
reading-order link).

## Archive the changelog

Move a completed series (dev) or year (ops, nest) verbatim to `docs/reference/changelog/`, with an
index `README.md`. Never archive the series the next tag belongs to. In a repo that cuts no
releases, `## [Unreleased]` days older than 90 days move at the tmp sweep
(`docs.changelog-window`): each to `docs/reference/changelog/YYYY.md` for the day's year, in the
root file's order, the index listing each year file.
