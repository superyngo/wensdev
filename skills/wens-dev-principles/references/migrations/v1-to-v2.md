# Migrating from 1.x to 2.0.0

2.0.0 drops the per-domain principle numbers in favor of stable `<domain>.<slug>` IDs (same
policy as `repo-guides`): an ID is never renumbered, reused, or given a new meaning. No
principle's grade or text changed in this step — only the way it is cited.

## Update a citation

Replace `wens-dev-principles <domain> <n>` (and the legacy `ui-design-principles <n>`, which
meant `ui <n>`) with the ID below. `wens-dev-principles docs <n>` is unaffected — the `docs`
domain is the frozen `repo-docs` skill's own numbering.

### ui

| n | ID |
|---|---|
| 1 | `ui.single-source` |
| 2 | `ui.adapt-order` |
| 3 | `ui.native-surfaces` |
| 4 | `ui.shared-operations` |
| 5 | `ui.focus-visible` |
| 6 | `ui.two-set-selection` |
| 7 | `ui.sticky-cursor` |
| 8 | `ui.confirm-destructive` |
| 9 | `ui.keep-work` |
| 10 | `ui.text-editing` |
| 11 | `ui.overflow-scrolls` |
| 12 | `ui.space-cycles` |
| 13 | `ui.del-clears` |
| 14 | `ui.global-keys` |
| 15 | `ui.toggle-close` |
| 16 | `ui.pure-render` |
| 17 | `ui.reorder-index` |
| 18 | `ui.about-panel` |
| 19 | `ui.resize-aware` |
| 20 | `ui.degrade` |
| 21 | `ui.quiet-logging` |
| 22 | `ui.i18n-upfront` |
| 23 | `ui.pwa-baseline` |

### cli

| n | ID |
|---|---|
| 1 | `cli.args-degrade` |
| 2 | `cli.xdg-paths` |
| 3 | `cli.ambient-override` |
| 4 | `cli.next-step` |
| 5 | `cli.dependency-check` |

### debug

| n | ID |
|---|---|
| 1 | `debug.real-repro` |
| 2 | `debug.remeasure-cause` |
| 3 | `debug.moving-instrument` |
| 4 | `debug.isolate-mechanism` |
| 5 | `debug.shared-layer-fix` |
| 6 | `debug.record-not-bundle` |
| 7 | `debug.extract-not-copy` |
| 8 | `debug.freeze-table` |
| 9 | `debug.no-silent-partial` |
| 10 | `debug.diagnostic-channel` |
| 11 | `debug.observe-ordering` |
| 12 | `debug.every-engine` |
| 13 | `debug.tests-where-run` |

### perf

| n | ID |
|---|---|
| 1 | `perf.phase-profile` |
| 2 | `perf.degrading-axis` |
| 3 | `perf.acceptance-number` |
| 4 | `perf.context-first` |
| 5 | `perf.fast-shape-spec` |
| 6 | `perf.revert-no-gain` |
| 7 | `perf.identical-output` |
| 8 | `perf.report-regression` |
| 9 | `perf.cap-growing-axis` |
| 10 | `perf.build-cost` |
| 11 | `perf.bench-harness` |
| 12 | `perf.measure-fallback` |
| 13 | `perf.ceiling-fails` |

### agents

| n | ID |
|---|---|
| 1 | `agents.absolute-paths` |
| 2 | `agents.verify-write` |
| 3 | `agents.audit-other-checkout` |
| 4 | `agents.state-isolation` |

## Check

`rg 'wens-dev-principles [a-z]+ ?[0-9]+|ui-design-principles [0-9]+'` in the citing repo finds
every pre-2.0.0 citation. This skill's own files carry none (T13); external repos are fixed
by a separate pass, not by this migration step.
