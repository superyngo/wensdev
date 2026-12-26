# Changelog — git-workflow

## [1.3.2] - 2026-12-26

- §Commit: after the commit, look for parts of the change that were left out. No artifact change.

## [1.3.1] - 2026-12-25

- Fixed after an independent review: a plain commit in a repo without a remote no longer leads to init; a branch that was
  never pushed no longer stops the release; a protected `main` is handled before the tag; only a workflow that
  creates the GitHub Release counts as auto-release.
- No artifact change.

## [1.3.0] - 2026-12-25

- Fixed: the release brings `main` up to date before it merges the feature branch, and rebases with
  `--rebase=merges`. The old order merged first; its rebase then dropped the merge commit, and git refused to
  delete the branch. Reproduced and checked in a throwaway repo.
- `SKILL.md` is a router. Init and release are in `references/`; a plain commit or push loads neither.
- Auto-release detection reads which workflow runs on a tag, instead of looking for `release.yml` by name.
- Retired: the CI caching column (no step used it), the usage examples, and text said twice.
- No artifact change.

## [1.2.0] - 2026-12-25

- Release step 5: the tag is a separate step after the commit. It checks and tags one commit ID, needs a
  clean tree, and reads the version from that commit, lockfile included. Basis: a release whose tag landed on the
  parent commit, so its binaries reported the old version.
- Commits name their paths; `git add -A` is retired. The push sends the one new tag; `--tags` is retired.
- `PRIVACY.md` is written from a search of the code. The ready-made "collects no data" text is retired.
- The CI actions carry no version numbers; the ones listed were out of date.
- No artifact change.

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
