# Changelog — repo-guides

## [1.1.0] - 2026-12-09

- New capability `update` (`/repo-guides update`, procedures §Update): brings a repo set up by
  `init` to the current version — baseline from `Guide:` and markers, changelog since then,
  new rules checked and MUST rules pinned, template changes offered as hunks, markers restamped.
- `argument-hint: [init|audit|update]`; `init` stamps markers and the `Guide:` line with the
  skill version; the documentation audit reports a `Guide:` or marker behind the skill version.
- Versioning is semver (ADR 0009): MAJOR is the former `v<N>` contract; `docs.profile` reads
  `Guide: repo-guides <version>`, and a legacy `Guide: repo-guides v1` is read as `1.0.0`, so no
  repo becomes non-compliant.

### Artifacts

- `context` v1 → v2: `Guide: repo-guides v1` → `Guide: repo-guides <version>`; marker stamped
  `@<version>`.
- `instructions` v1 → v2: `Guide: repo-guides v1` → `Guide: repo-guides <version>` in the first
  line; marker stamped `@<version>`.
- `folder-readme`, `backlog` stay v1; their markers gain `@<version>` on the next `update`.

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: init, audit, guide.
