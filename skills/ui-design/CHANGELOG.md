# Changelog — ui-design

## [1.3.0] - 2026-12-26

- `build.ts`, `jsx-runtime.ts`, the example values in `theme.ts`, most of page-layout.md and hard rules 2 and 7
  are rewritten independently; the source they were adapted from has no license. Rules and exports are the same.
- Fixed: the page background (`bg-sheet`) was never generated, so pages were white instead of the sheet colour.
- The JavaScript check looks at tags only, so text such as `onclick=` no longer fails the build.

### Artifacts

- `build` v2, `jsx-runtime` v2: replace the whole file, then put the repo's own additions back (for example a
  second theme). Pages and components need no change.

## [1.2.1] - 2026-12-26

- The credit names the source repo, `waterblower/opencut`, and says the scaffold code is adapted from it too.
  No artifact change.

## [1.2.0] - 2026-12-25

- tokens-and-css.md: a colour used as text and as a fill is two tokens, and the contrast of every used pair is
  computed in every theme; review.md checks it. Basis: a dark theme in which one accent could not serve both.
- Example theme: new `accentFill`, which the example button uses; `muted` is lighter, because it had only 4.0:1 on
  `surface`. Both files belong to the repo that copied them, so `update` does not touch them. No artifact change.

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
