# 0009 — Every skill carries a semver version and declared capabilities

Date: 2026-12-09

## Context

Only `repo-guides` had a version: a `Guide: repo-guides v<N>` line, template markers, and a
migration file per bump (ADR 0008). The other skills had none. A repo set up by a skill
therefore could not tell which version of the skill had set it up. When the skill learned
something new (the `verify-versions` gate in `create-release-workflow`, a new `repo-guides`
rule), there was no way to bring an existing repo up to date except by redoing the work by hand.

Skills also mix different kinds of entry point: setting up a repo, checking one, debugging,
running a multi-step workflow, and plain guidance consulted while working. Nothing declared
which ones a skill offers, so the agent had to guess from the prose. `argument-hint` existed only
for "command-shaped" skills, without saying which commands were allowed.

agm installs a skill as a symlink to this repo, so the installed skill is always `HEAD`.
Versioning is therefore not about installing a skill. It is about the artifacts a skill wrote
into other repos and the guidance those repos follow.

## Decision

1. **Version.** Every `SKILL.md` carries `metadata.version` as semver. This uses the Agent
   Skills spec `metadata` map, which holds string values only, so there is no top-level
   `version` field.
   - MAJOR: a repo that was aligned by `init`/`update` would become non-compliant, or an
     artifact needs manual migration. A MAJOR bump ships
     `references/migrations/v<M-1>-to-v<M>.md`.
   - MINOR: a new capability, rule, or artifact, or a change to an artifact that `update` can
     carry over.
   - PATCH: wording or a fix with no artifact change.
2. **Skill changelog.** `skills/<name>/CHANGELOG.md` has one `## [x.y.z] - YYYY-MM-DD` entry per
   version, newest first. Every commit that changes a skill's payload bumps the version and
   adds an entry.
   - There is no `[Unreleased]` section, because a skill commit is live as soon as it lands.
   - The repo `CHANGELOG.md` keeps its role and ADR 0002 headings.
   - An optional `### Artifacts` list says, per artifact, what `update` must carry over.
3. **Capabilities.** Every skill declares `metadata.capabilities`, a space-separated subset of
   the following:
   - Primary: `init`, `audit`, `debug`, `workflow`, `guide`.
   - Secondary: `update`.

   The rules for declaring them:
   - At least one primary capability is required.
   - `update` requires `init`.
   - A skill declares only the capabilities its body implements.
   - A `## Capabilities` table in the body lists exactly the declared set, with the entry point
     and the section that implements each one.
4. **Artifact markers.** Every file or block a skill writes into another repo carries
   `<skill> template <artifact> v<N>`, in the comment syntax of the file type.
   - When the artifact is written, the skill version is stamped onto the marker as `@<x.y.z>`.
     This is the version the repo was last aligned to.
   - A missing marker counts as v0. A missing `@` means the baseline is unknown.
5. **Update.** A skill with `update` carries its own update procedure. The canonical shape is in
   `docs/reference/skill-anatomy.md`:
   - Read the markers, then read the skill changelog from the oldest `@` version onward.
   - Cross any MAJOR through its migration file first.
   - Offer each change as a hunk the owner accepts or skips, so the owner's edits survive.
   - Restamp the markers and commit once.
6. **`repo-guides` folds in.** Its `Guide:` line carries the full version
   (`Guide: repo-guides 1.1.0`). Its `v<N>` contract becomes the semver MAJOR. No repo declared
   `Guide: repo-guides` yet, so the format change cost nothing.

## Alternatives rejected

- **An integer `v<N>` only, as `repo-guides` had.** It cannot express "new guidance, nothing
  breaks", so a repo cannot tell how far behind it is without breaking changes.
- **One version for the whole bundle (`plugin.json`).** Skills change independently. The bundle
  is published only on GitHub, with no releases. `plugin.json` stays at `0.1.0`.
- **One shared update procedure in `docs/reference/`.** A skill used from another repo cannot
  see this repo's docs (ADR 0001). Each skill with `update` carries a short copy instead, and
  the checker enforces that the section is present.
- **Record the version only in the target repo's `CONTEXT.md`.** A repo that is not a guide
  repo has no such line. A marker on the artifact itself travels with the file.

## Consequences

- `scripts/check_structure.py` parses `metadata` and checks the version, the capability rules,
  the Capabilities table, the skill changelog head, the migrations, and the marker format.
- ADR 0008 decision 4 ("a breaking change bumps `v<N>`") is restated as a semver MAJOR bump.
  Its other decisions stand.
- Rollout is in two batches; see the plan
  [`docs/plan/2026-12-09-skill-versions-and-capabilities.md`](../plan/2026-12-09-skill-versions-and-capabilities.md).
