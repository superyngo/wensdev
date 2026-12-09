# Changelog — create-release-workflow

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
