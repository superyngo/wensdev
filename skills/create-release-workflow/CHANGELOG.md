# Changelog — create-release-workflow

## [1.5.4] - 2026-12-30

- Older entries of this changelog no longer say how much their evidence is worth. No rule or template changes.

## [1.5.3] - 2026-12-26

- Audit: a manual publish with the tag as an input passes only when every job builds the commit of that tag and
  publishing is off by default. The old item passed a workflow that built another branch. No artifact change.

## [1.5.2] - 2026-12-25

- build-legs.md: names the reference that packs an `.msix` in the Windows job. No artifact change.

## [1.5.1] - 2026-12-25

- Fixed after an independent review: `debug` points to the Windows-only and frontend causes again; a failed store
  step is repeated by the kind of store; winget is its own workflow, not a job here.
- A dry run is a run on a branch; a manual run on a tag publishes. `update` keeps an owner's manual publish that takes
  the tag as an input.
- Audit: also checks the `if:` that lets a dry run build.
- No artifact change.

## [1.5.0] - 2026-12-25

- `SKILL.md` is a router. Debug, audit and update, and the per-platform build details are in `references/`.
- The dry run is described: `workflow_dispatch` builds every leg, and the publish job runs on a tag only.
- Fixed: moving a tag to a fix names the checked commit ID, as `git-workflow` does. The VirusTotal example no longer
  shows a publish job that does not wait for the tests.
- Retired: rules said in up to four places now have one home.

### Artifacts

- `release` v5: a `workflow_dispatch` trigger; `if: github.ref_type == 'tag'` on the publish job.

## [1.4.0] - 2026-12-25

- New `references/permissions-and-pins.md`. Retired: write permissions for the whole workflow, `actions: write`,
  actions by mutable tag, `dtolnay/rust-toolchain`, `cross` from the head of its repository.
- Tests are required before publishing, no longer an optional extra; §Audit also lists disabled workflows.
- musl is the portable Linux download. gnu builds name their image, `ubuntu-22.04`, because `ubuntu-latest`
  raises the glibc they need without notice: a binary built there failed on Debian 12. Checked: the same program
  built on Ubuntu 22.04 starts on Debian 12, and the new check step rejects the published binaries that need 2.39.

### Artifacts

- `release` v4:
  - `permissions: contents: read` for the workflow, `contents: write` in the publish job, no `actions: write`.
  - Every `uses:` pinned to a commit with a version comment; `rustup` in place of `dtolnay/rust-toolchain`;
    `cross` with `--rev <commit> --locked`.
  - `persist-credentials: false` on build, test and gate checkouts, not on the publish job's.
  - Inputs and tag names reach scripts through `env:`.
  - A `test` job, and the publish job `needs:` it.
  - gnu legs on `ubuntu-22.04` with the glibc check; the release body names musl first and the glibc version.

## [1.3.0] - 2026-12-23

- Version gate: each build job carries `if: ${{ !failure() && !cancelled() }}`. GitHub skips every job
  that needs a skipped job, so a manual dry run, which skips the gate, built nothing.
- §Required Inputs: reads what `Cargo.toml` and `.cargo/config.toml` show and asks only for the rest.
- §Output: plain wording.

### Artifacts

- `release` v3: every job with `needs: verify-versions` gains `if: ${{ !failure() && !cancelled() }}`. A
  workflow without the gate changes only its marker.

## [1.2.1] - 2026-12-23

- Release notes: `actions/checkout` before v6.0.2 overwrites the tag only when its step has no `ref:`
  input. `references/release-notes.md` says so, and §Audit passes a checkout that sets `ref:` to the
  tag. No artifact change.

## [1.2.0] - 2026-12-23

- Release notes: the publish job fetches the tag again before reading its message. With
  `actions/checkout` before v6.0.2 the Release page showed the commit message, and the run was green
  (`references/release-notes.md`, §Release Metadata, one §Audit item).
- §Diagnosing: how to correct a Release page with the wrong text; the retag example keeps the old
  notes and their `#` headings.

### Artifacts

- `release` v2: the publish job's "Read release notes from the tag" step, placed after checkout, with
  `body:` starting from its output. It replaces any step that reads the tag's message without
  fetching the tag again.

## [1.1.1] - 2026-12-09

- The VirusTotal and Version Consistency Gate snippets move to `references/` (`virustotal-scan.md`,
  `version-gate.md`); `SKILL.md` keeps a short summary and routes to them (T15, skill-anatomy's
  router rule). No artifact change.

## [1.1.0] - 2026-12-09

- Adds `audit` (§Audit: a read-only checklist of the workflow's MUSTs) and `update` (§Update).
- The generated `release.yml` now starts with an artifact marker.

### Artifacts

- `release` v1 (new): line 1 `# create-release-workflow template release v1 @<version>`. A
  workflow generated before 1.1.0 has none (v0); `update` audits it and stamps the marker.

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: init, debug.
