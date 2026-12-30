---
name: repo-guides
description: "Per-repo guide = document layout plus the agent conduct paired with it, by profile — dev (software), ops (running systems), nest (personal base), work (employer project base). Stable rule IDs (docs.*, conduct.*, <profile>.*), each conduct rule naming the record it leaves. Use when initializing or upgrading a repo's CONTEXT.md, AGENTS.md/CLAUDE.md and docs/ skeleton, when a repo declares `Guide: repo-guides`, when deciding where a document or finding goes, or how an agent must act (approval, recording, remote access) in that repo."
argument-hint: "[init|audit|update|archive]"
allowed-tools: Read, Grep, Glob, Bash, Write, Edit
metadata:
  version: "5.13.0"
  capabilities: "init audit update guide workflow"
---

# Repo Guides

A repo adopts **one profile**. The profile gives it two things that fit together: where documents
live (layout), and how an agent behaves there (conduct). Every conduct rule names the
**lifecycle class** of the record it leaves, so behavior and layout cannot drift apart.

A repo opts in with two lines in root `CONTEXT.md`. The `Guide:` line carries this skill's
version (`metadata.version` above) as of the repo's last `init` or `update`:

```
Guide: repo-guides <version>
Profile: ops
```

`repo-docs`, the predecessor, is retired; a repo that still follows it migrates first:
[references/migrations/from-repo-docs.md](references/migrations/from-repo-docs.md).

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `init` | `/repo-guides init`, or a repo with no `CONTEXT.md` | [procedures §Initialize](references/procedures.md#initialize): survey ([survey.md](references/survey.md)), missing tools ([tools.md](references/tools.md)), skeleton, skills ([skills.md](references/skills.md)), backup |
| `audit` | `/repo-guides audit`: check a repo's documents and version against the guide | [procedures §Documentation audit](references/procedures.md#documentation-audit), `scripts/budget.py` (cold-start read cost) |
| `update` | `/repo-guides update`, or the `Guide:` line or a template marker is behind this version | [procedures §Update](references/procedures.md#update) |
| `workflow` | `/repo-guides archive` | [procedures §Archive the changelog](references/procedures.md#archive-the-changelog) |
| `guide` | Deciding where a record goes or how to act in a `Guide: repo-guides` repo | §Find the rule |

## Layers

Rules come from three layers. A lower layer may **add** rules or **tighten** one (stricter
wording, equal or higher grade, marked `Tightens: <id>`). It never relaxes a MUST and never
changes a lifecycle rule. A profile may state in its own file that a core SHOULD does not bind it.

| Layer | Where | Holds |
|---|---|---|
| Core | [core/docs.md](references/core/docs.md), [core/conduct.md](references/core/conduct.md), [core/classes.md](references/core/classes.md) | Rules that hold for **every** registered profile, but for a SHOULD a profile exempts itself from |
| Profile | [profiles/](references/profiles/README.md) | Layout mapping, cadences, decision scope, conduct for one kind of repo |
| Repo | The repo's `AGENTS.md` (`CLAUDE.md` is the line `@AGENTS.md`) | Repo-specific rules, one line each, facts linked from `docs/reference/` |

**User-level instructions** (the file an agent tool loads for the user, not for a repo) are
outside this guide: its rules are designed on their own and never taken from them. When they
contradict a guide rule, they win, except for the safety rules `conduct.no-destroy`,
`conduct.no-secrets`, `conduct.backup-outside-git`, `ops.remote-gate`, and the `work` MUST rules
(`work.send-gate`, `work.data-boundary`, `work.classify-first`, `work.approved-software`, and `work.endpoint-safe`), where the stricter of
the two applies. Where they are silent, or both can be followed, the guide applies in full
(wensdev ADR 0012).

## Grades

| Grade | Meaning | Deviating |
|---|---|---|
| `MUST` | Violating it is a bug | An ADR in the repo (`docs.deviation-adr`) |
| `SHOULD` | Default behavior | Once: a reason in the commit body. Standing: an `Overrides: <id> — reason` line in the instruction file |
| `CONSIDER` | Adopt where it fits | Nothing |

## Find the rule

| You are about to | Rules | Procedure or template |
|---|---|---|
| Set up a new repo, or move one from `repo-docs` | `docs.entry`, `docs.folder-set`, `docs.profile`, `docs.vcs`, `docs.workstation` | [procedures.md](references/procedures.md) §Initialize, [migrations/](references/migrations/from-repo-docs.md) |
| Offer the owner a shell tool the host lacks | `docs.workstation`, `conduct.approve-change`, in `work` `work.approved-software` | [tools.md](references/tools.md), procedures §Initialize Tools |
| Install an outside skill, copy or adapt outside code or text, or keep a repo with no remote | `docs.skill-source`, `docs.adapted-source`, `docs.backup-destination`, the profile's remote rule | [skills.md](references/skills.md), procedures §Initialize |
| Design by a shared skill, or meet a newer version of one | `docs.skill-baseline` | procedures §Check a newer skill version |
| Write `CONTEXT.md` or the agent instruction file | `docs.entry`, `docs.instruction-index`, `docs.instruction-file`, `docs.authorization-list` | [templates.md](references/templates.md) |
| Record how the owner wants work done here, or change how often work stops to ask | `docs.working-preferences`, `conduct.pace`, `docs.authorization-list` | [templates.md](references/templates.md) §Agent instruction file |
| Shorten, merge or restructure a document of rules or procedures | `docs.rewrite-compare` | — |
| Start or record a `work` project, or move an incubating one to its work folder | `work.task-home`, `work.file-refs` | procedures §New project, §Graduate |
| Move a nest `incubator/` project into its own repo | `docs.folder-set`, `docs.one-home` | procedures §Fledge |
| Link, create, or change another repo from a nest | `nest.linked-repo`, `docs.one-home` | procedures §Link a repo |
| Decide where a document, finding, or follow-up goes | `docs.route-finding`, `docs.one-home`, `docs.reference-current`, `docs.note`, `docs.backlog` | procedures §Route a finding |
| Need a fact about the host or another system that this repo lacks | `docs.host-index`, `docs.workstation` | templates `host-index` |
| Write a spec, plan, debug, or audit record | `docs.freeze`, `docs.status-line`, `docs.summary-line`, `docs.filename-lifecycle` | templates §Status line |
| Decide whether something needs an ADR | `docs.adr-scope`, `docs.deviation-adr` | the profile's Decision scope |
| Notice another repo, store, or system disagrees with this repo's record of it | `conduct.sync-on-touch`, `docs.one-home` | — |
| Find work that another repo owns | `conduct.route-work`, `docs.host-index`; in `nest` and `work`, the profile's Layout | procedures §Route a finding |
| Act: change something, connect somewhere, record a fact | [core/conduct.md](references/core/conduct.md) + the profile's Conduct | — |
| Finish a task, or stop one unfinished | `conduct.task-commit`, `conduct.record-now`, `conduct.handoff`, `docs.tmp` | procedures §Task close |
| Keep what an agent reads at start small (signal over history) | `docs.backlog-archive`, `docs.changelog-window`, `docs.summary-line` | templates `context` Reading order, procedures §Task close, §Sweep tmp, `scripts/budget.py` |
| Add a tool, a repo routine, or a service inbox | `docs.tools`, `docs.repo-skills`, `docs.service-inbox` | the profile's Layout |
| Clean `docs/tmp/` or old backups | `docs.tmp`, `conduct.no-destroy`, `conduct.backup-ledger` | procedures §Sweep tmp |

## Profiles

One registry: [references/profiles/README.md](references/profiles/README.md) (`dev`, `ops`, `nest`, `work`).

## Citation and versioning

- Cite a rule as `repo-guides <id>` (`repo-guides conduct.approve-change`). IDs are never
  renumbered, reused, or given a new meaning. A tightened rule (stricter, or a higher grade) is a
  new ID and the old one moves to the Retired table below; a relaxation or a clarification keeps
  its ID, since no compliant repo becomes non-compliant.
- The version is semver in `metadata.version`; history is [CHANGELOG.md](CHANGELOG.md).
  **MAJOR** only when a compliant repo would become non-compliant: a new or changed MUST, or a
  layout change; it ships `references/migrations/v<M-1>-to-v<M>.md`. **MINOR**: new
  SHOULD/CONSIDER rules, new profiles, template changes `update` can carry. **PATCH**: wording.
  A legacy `Guide: repo-guides v1` reads as `1.0.0`.
- Templates carry `<!-- repo-guides template <name> v<N> -->`; a repo's copy is stamped
  `… v<N> @<version> -->`, so it shows its baseline. `v<N>` bumps when that template changes,
  and the changelog's `### Artifacts` says what `update` carries.
- `scripts/check_structure.py` in the skill's repo checks IDs, `Leaves:`, `Tightens:`, the
  Retired table, and profile sections. `--guide-repo <path>` checks a target repo's `Guide:`
  line, markers, `Overrides:`, pinned IDs, and `Checked against` values.
- `scripts/budget.py <repo>` (stdlib, read-only) reports what the target repo's reading order
  costs at a cold start, file by file, and flags what the archive rules would move.

## Extending

- **Rule:** add a row to the right table with a new ID. Core only if it holds for every profile; a SHOULD may except a
  profile that says so in its own file, a MUST never.
- **Profile:** follow the contract in [profiles/README.md](references/profiles/README.md); unproven
  points go in its `## Open`.
- **Lifecycle class:** add a row to [core/classes.md](references/core/classes.md) and at least one
  rule whose `Leaves:` names it.

## Related skills

- `repo-docs`: the predecessor, retired. Its principle numbers map to IDs in the migration file.
- `wens-dev-principles`: UI, CLI, debug, perf, and multi-agent practice that `dev.engineering` links.
- `harvest-lessons`: started by the owner; collects the `Proposed` lessons in `docs/note/`, sends them to a
  skill repo's inbox, and owns their later states.
- `git-workflow`: root skeleton files (`README.md`, `CHANGELOG.md`, `LICENSE`) at repo init.

## Retired

| ID | Successor | Retired in |
|---|---|---|
| `dev.verify-real` | `conduct.verify-real` | 2.0.0 |
| `ops.verify-real` | `conduct.verify-real` | 2.0.0 |
| `ops.no-guess-secret` | `conduct.no-secrets` | 2.0.0 |
| `nest.no-secrets` | `conduct.no-secrets` | 2.0.0 |
| `ops.backup-first` | `conduct.backup-outside-git` | 2.0.0 |
| `ops.read-only-first` | `conduct.read-only-first` | 2.0.0 |
| `conduct.task-close` | `conduct.task-commit` | 3.0.0 |
| `ops.service-inbox` | `conduct.service-inbox` | 3.0.0 |
| `nest.service-inbox` | `conduct.service-inbox` | 3.0.0 |
| `dev.bugfix-gate` | `dev.bugfix-report` | 3.0.0 |
| `conduct.align-first` | `conduct.align-done` | 4.0.0 |
| `dev.self-review` | `dev.diff-review` | 4.0.0 |
| `nest.owner-scope` | `nest.owner-decides` | 4.0.0 |
| `nest.file-every-fact` | `nest.file-dated-fact` | 4.0.0 |
| `work.project-index` | `work.task-home` | 5.0.0 |
| `work.ask-location` | `work.file-refs` | 5.0.0 |
