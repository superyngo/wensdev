# Changelog — repo-guides

## [1.2.0] - 2026-12-09

- New rule `docs.instruction-file` (SHOULD): the instruction file is `AGENTS.md`; `CLAUDE.md`,
  where present, is the single line `@AGENTS.md`. Claude Code does not follow a plain link and
  skips an `AGENTS.md`-only folder below an ancestor `CLAUDE.md`. `init` writes both files;
  `audit` and the migration from `repo-docs` check it. Templates unchanged.
- To align a repo: move the content of `CLAUDE.md` into `AGENTS.md` (`git mv` when only
  `CLAUDE.md` exists), then make `CLAUDE.md` the line `@AGENTS.md`.

## [1.1.2] - 2026-12-09

- Frontmatter: `description` is quoted so the file parses as strict YAML (its unquoted `: ` broke
  `yaml.safe_load`; lenient loaders such as omp accepted it). Wording unchanged.

## [1.1.1] - 2026-12-09

- Fix: procedures §Update step 4 takes a template change as one diff from just before the
  commit that introduced `v<N+1>` to `HEAD`. The old `git log -p -S` form missed every step
  after `v<N+2>`, so a repo three or more template versions behind lost changes. Templates
  unchanged.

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
