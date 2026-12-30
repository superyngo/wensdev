# Glossary

Canonical vocabulary for this repo. Code identifiers, document headings, and commit messages
use these terms. Introducing a new term means adding its entry in the same commit.

**Signal-to-noise ratio (SNR)**:
The share of what an agent reads, loads, or finds in a search that the task at hand actually needs
(signal) against what it must read past (noise: history, superseded records, duplicates, done rows).
**SNR is the primary measure for every document, rule, and skill in this repo**: an agent's context
is finite and every byte of noise displaces signal, so a change that adds text must earn it, and
history moves out of what is read at start rather than piling up there. Raise SNR by moving, never
by deleting (`conduct.no-destroy`). Measured, for an adopting repo, by its **Context budget**.
Read beside **Context overhead**: SNR judges relevance, overhead counts the amount.
_Avoid_: Token efficiency, brevity (SNR is about relevance, not length)

**Skill**:
One directory under `skills/`, containing a `SKILL.md` and whatever supporting files it needs.
The unit of installation and the unit of triggering — an agent loads a whole skill or none of
it. Named in kebab-case matching its directory.
_Avoid_: Module, plugin, pack

**SKILL.md**:
The single required file in a skill: YAML frontmatter (`name`, `description`, `allowed-tools`,
`metadata.version`, `metadata.capabilities`, optionally `argument-hint`) followed by the router
body. Always this exact filename.
_Avoid_: Manifest, index, entrypoint file

**Description**:
The frontmatter field an agent reads to decide whether to load a skill. It is permanently
resident in the agent's context for every installed skill, so its length is a shared cost paid
on every request, not a per-use cost. Written as trigger conditions, not as a summary.
_Avoid_: Summary, blurb, abstract

**User-invoked skill**:
A **Skill** only the user can start (`disable-model-invocation: true`). Its **Description** is not resident
in the agent's context, so it costs nothing until used.
_Avoid_: Manual skill, hidden skill

**Router**:
The body of a `SKILL.md`: enough to decide *which* reference to open, and nothing more. A router
holds no payload a reference could hold. A `SKILL.md` that inlines a large artifact has stopped
being a router.
_Avoid_: Dispatcher, index, table of contents

**Reference**:
A file under a skill's `references/` holding the detail a router points at. Loaded only when the
task actually needs it. Not to be confused with `docs/reference/`, which is this repo's own
source of truth about itself.
_Avoid_: Doc, guide, appendix

**Evidence reference**:
A **Reference** that holds facts from outside the skill (prior systems, crate versions,
measurements), never rules. It opens with an evidence line, `**Evidence**, checked YYYY-MM-DD
against <basis>.`, links a primary source per claim, and uses no **Grade** word
([skill-anatomy](skill-anatomy.md#evidence-references)).
_Avoid_: Research notes, background, appendix

**Basis line**:
The opening `**Basis:**` paragraph of a procedure reference: whether a production project runs it
(named, with a date or version) or it rests on official documentation only.
_Avoid_: Verified banner, unverified banner

**Domain**:
A namespace of principles inside `wens-dev-principles` — currently `ui`, `cli`, `debug`, `perf`,
`agents`, `sync`. (The former `docs` domain is now the `repo-docs` skill; see
[ADR 0003](../adr/0003-docs-domain-becomes-the-repo-docs-skill.md).)
Each has its own `references/<domain>/principles.md`. Principles carry a stable `<domain>.<slug>`
ID (never renumbered, reused, or given a new meaning — same policy as a `repo-guides` rule ID).
_Avoid_: Category, section, area

**Grade**:
The importance tag on a principle or a **Rule** — `MUST`, `SHOULD`, or `CONSIDER` — that determines what
deviating from it costs (an ADR, a commit-body reason, or nothing).
_Avoid_: Severity, priority, level

**Payload**:
Content a skill carries because a consumer of that skill needs it — references, and the
skill-local `CONTEXT.md`/`docs/adr/` that explain the pattern it teaches. Payload travels with
the skill when it is installed alone; repo-level documentation does not.
_Avoid_: Assets, bundled docs

**Changelog entry**:
A bullet under `## [Unreleased]` in `CHANGELOG.md`, grouped beneath a `### YYYY-MM-DD`
sub-heading. The `## [Unreleased]` spelling is a tooling contract, not a style choice — release
tooling converts it and a CI gate greps for what it becomes. See
[ADR 0002](../adr/0002-changelog-uses-keep-a-changelog-headings.md).
_Avoid_: Release note, update entry

**Skill version**:
The semver string in a skill's `metadata.version`. MAJOR means a repo aligned by the skill would
become non-compliant (ships a migration file), MINOR means new guidance or an artifact change
`update` can carry, PATCH means wording. Distinct from an **Artifact marker**'s `v<N>`. See
[ADR 0009](../adr/0009-skills-carry-a-version-and-capabilities.md).
_Avoid_: Release, revision

**Skill changelog**:
`skills/<name>/CHANGELOG.md`: one `## [x.y.z] - YYYY-MM-DD` entry per **Skill version**, newest
first, no `[Unreleased]`. What `update` reads to learn what changed. Distinct from a
**Changelog entry** in the repo `CHANGELOG.md`.
_Avoid_: Release notes

**Capability**:
An entry point a skill declares in `metadata.capabilities`: primary `init`, `audit`, `debug`,
`workflow`, `guide`; secondary `update` (requires `init`). Listed in the body's
`## Capabilities` table. Not to be confused with a `git-workflow` mode (`gist`, `release`),
which is how one capability is invoked.
_Avoid_: Attribute, feature, mode

**Artifact marker**:
The comment `<skill> template <artifact> v<N>` on a file or block a skill writes into another
repo. In the target repo it also carries `@<skill version>`, the version that repo was last
aligned to. A missing marker counts as v0.
_Avoid_: Stamp, header, template version

**Working record**:
A document in `docs/spec/`, `docs/plan/`, `docs/debug/`, or `docs/audit/`. Opens with a
`Status:` line, is named `YYYY-MM-DD-kebab-title.md`, and freezes when it lands — after which
only its `Status:` line may change.
_Avoid_: Note (a `docs/note/` file, not a record), writeup, report

**Note** (repo-docs):
A living, topic-named, undated file in a repo's `docs/note/` holding knowledge that holds beyond
that repo's own systems — tool or platform behavior, a gotcha. Explains why; the steps live in
`reference/`. Ends with `## Cases` linking the records where it was learned. Distinct from a
working record. See [ADR 0005](../adr/0005-repo-docs-gains-profiles-note-folder-and-adr-scope.md).
_Avoid_: Lessons learned, tip, knowledge-base article

**Lesson** (harvest-lessons):
One numbered entry in a **Note**: a rule that holds beyond the project, what happened there as evidence,
and a last line with its state, `Proposed` → `Sent` → `Absorbed` or `Declined`. It stays in the source
project; `service-inbox/` holds only a pointer to it.
_Avoid_: Tip, experience, finding (a finding belongs to one repo's records)

**Scan point** (harvest-lessons):
The last commit of a project already judged for **Lesson**s, with its date, in the `## Harvest` block of
that project's `docs/note/README.md`. The next run starts there.
_Avoid_: Watermark, checkpoint

**Profile** (repo-docs):
A repo's primary kind of work (`dev`, `ops`, `life`, …), declared on a `Profile:` line in its
`CONTEXT.md`. A profile file under `retired/repo-docs/references/profiles/` sets what each docs
folder holds, the cadences, and the ADR scope for that domain, and may map the folder set
through **Lifecycle classes** (ADR 0006); never the lifecycle rules.
Distinct from a **Domain** of `wens-dev-principles`.
In `repo-guides` (`skills/repo-guides/references/profiles/`), exactly one per repo; it also
carries that domain's conduct rules, and `life` is named `nest`.
_Avoid_: Domain, mode, flavor

**Lifecycle class** (repo-docs):
One of the closed list in `retired/repo-docs/references/profiles/README.md` (living canonical,
living tracker, working record, event log, decision, capture queue, scratch, human-owned,
outside git). A profile that maps the folder set assigns each mapped folder or file exactly one,
and that class's rules apply. See [ADR 0006](../adr/0006-repo-docs-profiles-may-map-the-folder-set.md).
`repo-guides` keeps the same list in `skills/repo-guides/references/core/classes.md`.
_Avoid_: Folder type, kind

**Rule** (repo-guides):
One entry in `repo-guides`, cited `repo-guides <id>`. Has a stable ID `<namespace>.<name>` that is
never renumbered, reused, or given a new meaning (a changed meaning retires the ID for a new one), a
**Grade**, and — for conduct rules — a `Leaves:` field naming the **Lifecycle class** it writes, or
`none`. A profile rule that strengthens a core rule names it in `Tightens:`.
Distinct from a `repo-docs` / `wens-dev-principles` principle, which is numbered.
_Avoid_: Principle (for repo-guides), guideline, policy

**Namespace** (repo-guides):
The prefix of a **Rule** ID: `docs` (layout and lifecycle), `conduct` (core agent conduct), or a
profile name (`dev`, `ops`, `nest`, `work`). A rule is core only if it applies under every registered profile.
_Avoid_: Area, domain, category

**User-level instructions**:
The instruction file an agent tool loads for the user rather than for a repo
(`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.omp/agent/AGENTS.md`). Skills never take rules
from them or model how they are shared; `repo-guides` only states who wins when they contradict a
repo rule ([ADR 0012](../adr/0012-skills-ignore-deployment-and-user-level-instructions.md)).
_Avoid_: Main prompt, global prompt, master prompt, system prompt

**VCS line** (repo-guides):
`VCS: git` or `VCS: none` in a repo's `CONTEXT.md`, set from the **Workstation survey**
(`docs.vcs`). An absent line means `git`. A rule worded for git applies through its `VCS: none`
variant ([ADR 0015](../adr/0015-vcs-optional-core.md)).
_Avoid_: Git mode, no-git flag

**Task snapshot** (repo-guides):
With `VCS: none`, a copy of each document a task changes, made before that file's first change,
at `docs/tmp/snapshots/YYYY-MM-DD-<task-kebab>/` with relative paths kept, plus a `CREATED.md`
listing files the task created; `Outside git` files are not copied. It is the task's undo; it turns Stale 30 days after the task's
changelog entry.
_Avoid_: Checkpoint, backup copy

**Backup destination** (repo-guides):
Where a repo with no remote is copied, and how, named in `CONTEXT.md` as `Backup:`; or
`Backup: none — <reason>` when the owner declines (`docs.backup-destination`).
_Avoid_: Remote, mirror

**Workstation survey** (repo-guides):
The read-only inventory of what a host offers (OS, shells, VCS, runtimes, package sources, Office
and mail client, browsers, sync folders), run at `init` and offered at `update`, written to
`docs/reference/workstation.md` ([ADR 0016](../adr/0016-init-survey-and-recommended-skills.md)).
_Avoid_: Environment scan, host audit

**Tool offer** (repo-guides):
The step of `init`, on Windows, that lists the shell tools the **Workstation survey** found missing for
the profile (`skills/repo-guides/references/tools.md`). The owner picks and runs the install; the agent
only checks the result ([ADR 0025](../adr/0025-init-offers-missing-tools.md)).
_Avoid_: Auto-install, required toolset, bootstrap

**Recommended skill** (repo-guides):
A row of `skills/repo-guides/references/skills.md`: a skill offered per profile at `init`, with
its source, pinned ref, license, and `Requires` tokens checked against the **Workstation survey**.
_Avoid_: Default skill, bundled skill

**Repo skill** (repo-guides):
A skill a repo writes for its own routines, at `.agents/skills/<name>/`, hidden from the skill
list where the tool supports it, indexed under `CONTEXT.md` `## Skills` `### Repo skills`
(`docs.repo-skills`).
_Avoid_: Local skill, project skill

**Installed skill** (repo-guides):
A **Recommended skill** copied unmodified, with its license, into a repo's
`.agents/skills/<name>/` and listed under `### Installed skills` (`docs.skill-source`). Unlike a
**Repo skill** it is not hidden: it is meant to trigger.
_Avoid_: Vendored skill, plugin

**Base** (repo-guides):
A person's single repo that indexes their projects, resources, and knowledge; `nest` and `work`
each have one. It names the role, not a folder. In `work` it holds every task and project page;
a project's files stay in the folders its **Project page** lists.
_Avoid_: Home repo, hub

**Project page** (repo-guides):
`docs/reference/projects/<id>.md` in a `work` **Base**: type, status, goal, stakeholders, every file
location the owner names, current state, and the decisions with the **Task record** that made each.
_Avoid_: Project README, project folder

**Task record** (repo-guides):
`docs/plan/YYYY-MM-DD-kebab.md` in a `work` **Base**, for work that spans sessions or has a
deliverable: evaluation, steps, decisions, execution log, with `Status:` `Draft` → `In progress` →
`Shipped (YYYY-MM-DD)` or `Abandoned`.
_Avoid_: Ticket, job

**Incubating project** (repo-guides):
A `work` project with no work folder yet, kept in the **Base**'s `projects/<id>/` until it
**Graduate**s.
_Avoid_: Internal project, draft project

**Graduate** (repo-guides):
Moving an **Incubating project**'s files to the work folder the owner names, its README becoming
the **Project page** (procedures §Graduate). Unlike nest fledging, repo-guides is not run there.
_Avoid_: Fledge (nest only), promote

**Linked repo** (repo-guides):
A repo a **Base** points to without holding it: in `work`, a `## Files` location on a **Project page**
that is itself a guide repo; in `nest`, a symlink `repos/<name>`. Its progress stays in that repo.
_Avoid_: Sub-repo

**Done archive** (repo-guides):
`BACKLOG-done.md` beside a tracker: the Done rows beyond the 10 most recent, moved there verbatim
at task close (`docs.backlog-archive`). A living tracker no reading order lists; moving a row
there is not deleting it.
_Avoid_: Backlog history, closed log

**Changelog window** (repo-guides):
The 90 days of `### YYYY-MM-DD` a repo that cuts no releases keeps under `## [Unreleased]`; older
days move verbatim to `docs/reference/changelog/YYYY.md` at the tmp sweep (`docs.changelog-window`).
_Avoid_: Changelog rotation, truncation

**Context budget** (repo-guides):
What a cold start in an adopting repo reads: `CONTEXT.md`, the instruction file, and the parts of
files its reading order names, in bytes and ~tokens (bytes / 4). Reported by
`skills/repo-guides/scripts/budget.py`; the measure of **Signal-to-noise ratio (SNR)** at start.
_Avoid_: Token count, context size

**Context overhead**:
The tokens a session spends before the task's own content, whatever the task is. Two parts: the
**resident** part the tool loads by itself and sends with every request (instruction files, skill
**Description**s, tool schemas), and the cold-start reading, measured by **Context budget** (which
also counts the repo's instruction file). The companion measure to **Signal-to-noise ratio (SNR)**,
never a goal alone: lowering it by dropping a safety rule is a loss. A change to resident text
states its difference in tokens in the changelog.
_Avoid_: Context tax, base token load, attention budget (the model's limit, not what is spent)

**Host index** (repo-guides):
`~/.config/repo-guides/index.md`: one file per host, outside every repo, mapping a kind of fact to
the file that owns it (`docs.host-index`). Read only when a task needs a fact its repo lacks.
_Avoid_: Peer list, repo registry (it lists facts, not repos)

**Pace** (repo-guides):
How often work stops to ask the owner: `normal`, `direct` or `run`, set only by the owner, for the
current task or until a date (`conduct.pace`).
_Avoid_: Mode, autopilot

**Summary line** (repo-guides):
The `Summary:` line right after `Status:` in a **Working record**: one sentence, the goal while
unlanded, the outcome once landed, then frozen (`docs.summary-line`). Lets
`rg '^(Status|Summary): '` judge a folder without opening files. Never backfilled.
_Avoid_: Abstract, TL;DR, description

**External project** (repo-guides, retired in 5.0.0):
In 4.x, a `work` project whose files lived outside the **Base**, with progress in `projects/<id>/`.
Read in old records only; now every project has a **Project page**.
_Avoid_: —

**Pointer file** (repo-guides, retired in 5.0.0):
In 4.x, the `AGENTS.md`/`CLAUDE.md` pair written in an external project's folder. No longer
written; the 4-to-5 migration reports existing ones for the owner to remove.
_Avoid_: —

**Adopt** (repo-guides, retired in 5.0.0):
In 4.x, registering an existing folder as an external project (procedures §Adopt, removed). Now
procedures §New project.
_Avoid_: —
