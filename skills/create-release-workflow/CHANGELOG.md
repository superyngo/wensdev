# Changelog — create-release-workflow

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
