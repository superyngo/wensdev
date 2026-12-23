# Changelog — ui-design

## [1.1.2] - 2026-12-23

- review.md: the token audit may print lines that carry `// token-exempt: <reason>`, as
  tokens-and-css.md allows. No artifact change.

## [1.1.1] - 2026-12-16

- Pointer: §Related skills names `taganize-design` for the data model behind tree and tag views.

## [1.1.0] - 2026-12-09

- Adds `update` (§Update): carries scaffold changes into an existing `design/` as hunks the
  owner accepts or skips.
- The five scaffold-owned files now start with an artifact marker; the scaffold README stamps
  them on copy.

### Artifacts

- `deno-json`, `build`, `shot`, `jsx-runtime`, `page` v1 (new): line 1
  `// ui-design template <artifact> v1 @<version>`. A scaffold copied before 1.1.0 has none (v0).

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: init, workflow, guide.
