# Changelog — publishing-platform-stores

## [1.1.0] - 2026-12-09

- Adds `audit` (§Audit: a read-only checklist of the gate and per-store workflows) and `update`
  (§Update).
- `publish-gate.yml` and every store snippet now start with an artifact marker.

### Artifacts

- `publish-gate` and `publish-<store>` (chrome, edge, firefox, mac-app-store, msstore, steam,
  winget, obsidian, vscode, app-store, play) v1 (new): line 1
  `# publishing-platform-stores template <artifact> v1 @<version>`. A workflow written before
  1.1.0 has none (v0); `update` audits it and stamps the marker.

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: init.
