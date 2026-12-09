# Changelog — repo-docs

## [1.0.1] - 2026-12-09

- Frontmatter: `description` is quoted so the file parses as strict YAML (its unquoted `: ` broke
  `yaml.safe_load`; lenient loaders such as omp accepted it). Wording unchanged. The skill stays
  frozen (ADR 0008).

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; the skill stays frozen (ADR 0008); successor `repo-guides`.
