# Changelog — git-workflow

## [1.1.1] - 2026-12-23

- Release step 8 creates the Release with `gh` only; the skill allows no MCP tool that can create one.
  The unused `mcp__github__*` tools leave `allowed-tools`. No artifact change.

## [1.1.0] - 2026-12-23

- Release step 7: after an auto-release, wait for the run and compare the published page's text and
  files with the tag's notes; step 9 reports the result.
- Release step 5: tags from a notes file with `--cleanup=whitespace`. The old `-m` form dropped
  `### Added` and every other line that starts with `#`. Step 8 uses the same file.
- No artifact change.

## [1.0.1] - 2026-12-10

- Points to `repo-guides` instead of the frozen `repo-docs` (wensdev BACKLOG T25). No artifact change.

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: init, workflow.
