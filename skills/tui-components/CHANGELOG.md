# Changelog — tui-components

## [1.6.0] - 2026-12-25

- contracts.md C4: a Ctrl or Alt chord is neither a letter key, nor an answer, nor typed text; AltGr (Ctrl+Alt) still
  types. modal-dialog.md: the input table and one acceptance item follow. Basis: a terminal editor in which
  Ctrl+Y answered yes to "unsaved changes will be lost". The lab has no test for it yet.

## [1.5.1] - 2026-12-23

- §Companion skills: principles are cited by ID, not by number. No artifact change.

## [1.5.0] - 2026-12-21

- split-panes.md §Collapse, reset, persistence: a side pane hides with a key, a double-click on its
  divider resets the default ratio, the main pane keeps a minimum, the layout persists; three new
  acceptance items (`wens-dev-principles ui.panes-adjustable`).

## [1.4.2] - 2026-12-17

- The adopt-or-self-write rule moves from `references/ecosystem.md` to `references/catalog.md`
  §Adopt or self-write; `ecosystem.md` is now an evidence reference with a dated evidence line.
  The rule itself is unchanged.

## [1.4.1] - 2026-12-16

- Pointer: §Companion skills names `taganize-design` for the tag-pool model behind a toggle tree.

## [1.4.0] - 2026-12-10

- Adds the last three component specs written from wens-tui-lab, a test per Acceptance item
  (T3 batch c): `tooltip.md` (dwell-timed popup that is never in the hit map, status-line tip
  on keyboard focus), `table.md` (sortable columns, sticky cursor, priority column drop),
  `command-palette.md` (fuzzy subsequence filter over the status-bar menu's registry, a
  deliberate baseline subset of `ui.text-editing` for the query). Catalog rows Tooltip, Table
  and Command palette are now Specified — BACKLOG T3 closed, all nine rows it tracked done.

## [1.3.0] - 2026-12-10

- Adds three component specs written from wens-tui-lab, a test per Acceptance item (T3 batch
  b): `tabs.md` (pure layout, `‹` `›` overflow markers, sticky first tab, active always whole),
  `choice-controls.md` (checkbox, derived tri-state "all", one-row radio group, switch,
  disabled rows; Space advances any row), `breadcrumb.md` (path derived from the source's
  focus, links to ancestors, middle fold into a `…` dropdown, `⌫` up). Catalog rows Tab,
  Checkbox / Radio, Toggle / Switch and Breadcrumb are now Specified; Navbar points to tabs.

## [1.2.0] - 2026-12-10

- Adds three component specs, each written from a wens-tui-lab implementation with a test per
  Acceptance item (T3 batch a): `key-hint-bar.md` (hints derived from state, priority layout
  that drops whole hints, click = keystroke), `toast.md` (corner stack, info/warning expiry,
  sticky errors, `ctrl-x` keyboard dismissal, below overlays), `progress-spinner.md` (job
  state machine, spinner while the size is unknown, gauge once known). Catalog rows Toast,
  Progress bar / Spinner and Key-hint bar are now Specified; SKILL.md indexes them.

## [1.1.2] - 2026-12-09

- Every component spec (all nine) ends its Acceptance with a `Lab:` paragraph naming the
  wens-tui-lab files, symbols, and the tests that check each item; the old worked-demo lines in
  §Reference are merged into it. sidebar-nav and toggle-tree gain a lab implementation (the lab's
  new gallery mode). SKILL.md lists the gallery mode. No rule or contract changed.

## [1.1.1] - 2026-12-09

- Every `wens-dev-principles ui N` citation (SKILL.md, contracts.md, ecosystem.md, catalog.md,
  components/*.md) now cites the stable ID (`ui.focus-visible`, `ui.sticky-cursor`, …) following
  that skill's 2.0.0 ID migration. No rule or content changed.

## [1.1.0] - 2026-12-09

- Adds `audit` (§Audit): a read-only review of a repo or change against this skill, reporting
  each finding with the rule it breaks. No artifact changes.

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: guide.
