# Architecture Decision Records

One file per decision that was expensive to reach and would be expensive to reverse. An ADR
records *why* and which alternatives were rejected; it is a historical record, never edited.
Current behavior lives in [`../reference/`](../reference/README.md).

These are *repo-level* decisions. A decision about the content a single skill teaches lives in
that skill's own `docs/adr/` — see 0001.

| # | Decision | Status |
|---|---|---|
| [0001](0001-skills-carry-their-own-docs-payload.md) | A skill carries its own `CONTEXT.md` and ADRs rather than hoisting them to the repo root | Implemented (2026-09-09) |
| [0002](0002-changelog-uses-keep-a-changelog-headings.md) | `CHANGELOG.md` uses `## [Unreleased]`, overriding the global instruction file's prose form, because release tooling parses it | Implemented (2026-09-09) |
| [0003](0003-docs-domain-becomes-the-repo-docs-skill.md) | The `docs` domain of `wens-dev-principles` becomes the `repo-docs` skill; numbers unchanged, old citations a permanent alias | Implemented (2026-11-12) |
| [0004](0004-repo-docs-gains-an-optional-memo-folder.md) | `repo-docs` gains an optional `docs/memo/` folder: free-form, any language, not canonical, human-owned | Implemented (2026-11-12) |
| [0005](0005-repo-docs-gains-profiles-note-folder-and-adr-scope.md) | `repo-docs` gains profiles, an optional `docs/note/` folder, finding routing, and an ADR scope test | Implemented (2026-11-19) |
| [0006](0006-repo-docs-profiles-may-map-the-folder-set.md) | A `repo-docs` profile may map the folder set onto a domain layout through lifecycle classes; adds the `life` profile and the event-log class | Implemented (2026-11-19) |
| [0007](0007-retire-my-home.md) | Retire `my-home`; the life base (renamed `~/wenest`) is the one assistant entry point, not a global one | Implemented (2026-12-09) |
| [0008](0008-repo-guides-succeeds-repo-docs.md) | `repo-guides` succeeds `repo-docs` beside it: each profile ships layout and paired conduct; stable slug IDs, `Guide:` opt-in line | Accepted (2026-12-09) |
| [0009](0009-skills-carry-a-version-and-capabilities.md) | Every skill carries `metadata.version` (semver), a skill `CHANGELOG.md`, declared capabilities (`init` `audit` `debug` `workflow` `guide`, secondary `update`), and artifact markers stamped `@<version>` | Accepted (2026-12-09) |
| [0010](0010-agents-md-is-the-instruction-file.md) | `AGENTS.md` holds the agent instructions; `CLAUDE.md`, where present, is the single line `@AGENTS.md` (`repo-guides` `docs.instruction-file`, SHOULD) | Implemented (2026-12-09) |
| [0011](0011-repo-guides-2-core-carries-shared-rules.md) | `repo-guides` 2.0.0: core carries the rules every profile shares (verify-real, no-secrets, backup-outside-git, read-only-first, tools in `scripts/`, repo skills, service inbox, one home); `ops`/`nest` triage the service inbox at session start | Implemented (2026-12-09) |
| [0012](0012-skills-ignore-deployment-and-user-level-instructions.md) | Skills ignore how they are deployed and never take rules from user-level instructions; on a conflict the user-level instructions win, except the safety rules (no-destroy, no-secrets, backup-outside-git, ops remote-gate), where the stricter applies | Accepted (2026-12-10) |
| [0013](0013-dev-tmp-sweep-without-releases.md) | A dev repo that cuts no releases sweeps `docs/tmp/` at its first session of each month; another cadence takes an `Overrides: docs.tmp` line | Accepted (2026-12-10) |
| [0014](0014-retire-repo-docs.md) | `repo-docs` is retired: no repo uses it; its files stay read-only to resolve old `repo-docs <n>` citations until the owner names their removal | Accepted (2026-12-10) |
| [0015](0015-vcs-optional-core.md) | repo-guides core works without a VCS: `VCS: git\|none`, rule IDs kept with `VCS: none` variants, the task snapshot as undo | Accepted (2026-12-10) |
| [0016](0016-init-survey-and-recommended-skills.md) | `init` runs a read-only workstation survey and offers recommended skills, installed per approval into the repo's `.agents/skills/` | Accepted (2026-12-10) |
| [0017](0017-remote-policy-per-profile.md) | Remote policy per profile (`dev.remote`, `ops.no-remote`, `nest.no-remote`); a repo with no remote names a `Backup:` | Accepted (2026-12-10) |
| [0018](0018-work-profile-without-a-real-repo.md) | The `work` profile, built without a real repo; unproven points go in a profile's `## Open` | Accepted (2026-12-10) |
| [0019](0019-work-safety-rules-hold-against-user-level-instructions.md) | The five `work` MUST rules join the stricter-applies list against user-level instructions; amends 0012 decision 3 | Accepted (2026-12-10) |
| [0020](0020-work-profile-is-task-centric.md) | The `work` profile is task-centric: one BACKLOG, project pages, incubate and graduate, no pointer files; supersedes 0018 decision 2 | Accepted (2026-12-11) |
| [0021](0021-public-distribution-via-npx-skills.md) | Skills are distributed publicly through `npx skills add superyngo/wensdev`; `repo-docs` moves to `retired/repo-docs/` and is not distributed; amends 0014 decision 2 | Implemented (2026-12-15) |
| [0022](0022-claude-plugin-marketplace.md) | The repo is a plugin marketplace (`.claude-plugin/marketplace.json`, one `wensdev` plugin) for Claude Code, omp and Codex; `plugin.json` carries no version; Claude `/wensdev:<skill>` names accepted; supersedes 0009's "`plugin.json` stays at `0.1.0`" | Implemented (2026-12-15) |
| [0023](0023-host-index-outside-every-repo.md) | Repos on one host find each other's facts through a host index outside every repo, keyed by kind of fact; one line per repo names it; without it a repo works alone | Accepted (2026-12-26) |
| [0024](0024-a-nest-links-repos-and-never-holds-them.md) | A nest reaches the repos its owner uses often through optional links in `repos/`, and never holds a real repo; the linked repo's own rules apply there | Accepted (2026-12-27) |
| [0025](0025-init-offers-missing-tools.md) | On Windows, `init` offers the shell tools the survey found missing; the owner runs the winget command and the agent only checks the result | Accepted (2026-12-29) |
| [0026](0026-work-goes-to-the-repo-that-owns-it.md) | Work another repo owns is sent to that repo's inbox or backlog, asked per item unless the sender lists sending; a nest is exempt as the sender; a profile may exempt itself from a core SHOULD | Accepted (2026-12-29) |
| [0027](0027-the-owner-sets-the-pace.md) | The owner's working preferences are dated lines in the instruction file; the owner sets how often work stops to ask (`normal`, `direct`, `run`), only for in-repo changes git undoes, and it expires | Accepted (2026-12-30) |

Partial supersessions: 0009 restates 0008 decision 4 (`v<N>` bump → semver MAJOR). 0012 supersedes
spec 2026-12-09-repo-guides-skill decision 16 and replaces the deployment reason in 0009's Context. 0019 amends 0012 decision 3
(adds the five `work` MUST rules to the stricter-applies list). 0020 supersedes 0018 decision 2
(the `work` project shape). 0021 amends 0014 decision 2 (the retired files move to
`retired/repo-docs/`). 0022 supersedes the 0009 sentence "`plugin.json` stays at
`0.1.0`" (the manifest carries no version). 0025 amends 0016 decision 1 (the survey still installs
nothing; a separate phase after it offers missing tools).
