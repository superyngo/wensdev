# Changelog — wens-dev-principles

## [2.7.1] - 2026-12-30

- Files and sync, §Evidence limits: only what was and was not tested, no count of tools or owners. No rule changes.

## [2.7.0] - 2026-12-29

- CLI: `cli.one-writer` (MUST): commands that change the same app folder take one lock for the whole run, and unlock it
  explicitly. 11 principles.

## [2.6.0] - 2026-12-26

- Files: `files.unsaved-from-disk`, `files.copy-keeps-time` (MUST), `files.backup-elsewhere` (SHOULD). 9 principles.
  `files.save-contract` says what a rename loses on Windows; a clarification, ID kept.
- CLI: `cli.shared-database` (MUST), `cli.check-output-first` (SHOULD). 10 principles.
- Debug: `debug.tests-off-real-files` (MUST). 22 principles. The mistake about `HOME=<tmpdir>` moved to it from
  `cli.ambient-override`. `debug.snapshot-before-rule-change` names a check that shows errors the snapshot holds.

## [2.5.0] - 2026-12-25

- New domain `files`, for programs that save, move or delete files the user owns: `files.prove-before-destroy`,
  `files.save-contract`, `files.valid-on-open` (MUST), `files.broken-config`, `files.named-encoding`,
  `files.relative-links` (SHOULD).
- CLI: `cli.unknown-not-absent`, `cli.visible-control-chars` (MUST). 8 principles.
- UI: `ui.batch-one-edit`, `ui.late-answer` (MUST), `ui.stacked-lists` (SHOULD). 35 principles.
- Sync: `sync.local-write-fails` (MUST), `sync.bounded-reads`, `sync.failure-per-source`,
  `sync.status-visible` (SHOULD); `sync.deadline` says how the app keeps the deadline itself. 14 principles.
- Debug: `debug.cause-unproven`, `debug.snapshot-before-rule-change`, `debug.beyond-one-step`,
  `debug.recorded-responses` (SHOULD); `debug.diagnostic-channel` covers a record that survives a restart, and
  `debug.every-engine` the limits of a test driver. 21 principles.
- Relaxed, IDs kept, because the owner's own tools contradicted them:
  - `cli.xdg-paths`: a terminal tool may use `~/.config` on macOS.
  - `ui.text-editing`: a full-screen TUI editor may copy with Ctrl+C, as long as Ctrl+C never loses an edit;
    Shift+arrows are the main way to select, with a fallback. "Most terminals do not transmit them" was wrong.
- References: jumps and reloads end a selection (text-editing-contract.md), items taller than the viewport
  (scrollable-list-viewport.md), one question for every route that drops a document (typed-text.md), no redraw
  during a press whatever its source (pointer-ui-gotchas.md item 22).
- Field evidence: four command-line and desktop tools and one local-first client.

## [2.4.1] - 2026-12-23

- `agents.verify-write` relaxed: one `git status` per task where two checkouts exist, not a re-read after
  every edit. ID kept.
- The last citations by number use IDs; `repo-docs` is called retired. No artifact change.

## [2.4.0] - 2026-12-23

- UI: `ui.typed-text-survives` with the new deep reference `ui/typed-text.md`, `ui.keys-follow-focus`,
  `ui.unasked-dialog`, `ui.dialog-owns-subject` (MUST), `ui.start-failure` (SHOULD),
  `ui.controls-stay-put` (CONSIDER). 32 principles.
- pointer-ui-gotchas.md: no redraw between press and release (item 22); a redrawn drag source never
  says that the drag ended (item 23).
- Debug: `debug.test-seen-failing` (MUST), `debug.enumerate-siblings`, `debug.flaky-is-a-finding`,
  `debug.ship-tested-build` (SHOULD). 17 principles.
- Sync: `sync.recheck-after-wait` (MUST). 10 principles.
- `ui.global-keys` names the dialog exception; `ui.keep-work` and `perf.ceiling-fails` gain a pointer.
  No existing ID or grade changed. SKILL.md counts fourteen bug classes, as the case library has.
- Field evidence: one local-first web client, checked read-only against the new principles.

## [2.3.0] - 2026-12-23

- New `cli.error-shows-valid` and `ui.error-shows-valid` (MUST): a refused input or action says in
  the same message what is valid (choices, format, parameters, required state) and what to do next.
  The choices come from the definition the validator uses. 6 CLI and 26 UI principles.
- The description names error messages.

## [2.2.0] - 2026-12-23

- New domain `sync`, for clients that keep a local copy of remote data: `sync.changed-fields`,
  `sync.retry-rechecks`, `sync.shared-record`, `sync.absence-is-not-deletion`, `sync.never-older`,
  `sync.complete-before-write`, `sync.deadline` (MUST), `sync.skip-gone`, `sync.due-while-open`
  (SHOULD).
- `ui.keep-work`: pointer to `sync` for a remote write that failed. Rule unchanged.
- §Audit step 1 and the description name the new domain.

## [2.1.1] - 2026-12-23

- list-selection-model.md §4: corrects 2.1.0. Where a detail panel follows the cursor, Esc or a
  click on empty space also removes the row highlight and empties the panel; ↑/↓ brings it back.
  In use, the highlight that stayed read as a selection that could not be cleared.
- `ui.focus-visible`: names that state as its one exception. Grade and ID unchanged.
- list-selection-model.md §Edge cases: a data refresh keeps the selection by stable key and drops
  only what left the data (was: clears both sets), in line with `ui.confirm-destructive`.
- Field evidence: one tag-organizer implementation, checked by its owner in daily use.

## [2.1.0] - 2026-12-21

- New UI principles `ui.panes-adjustable` (SHOULD: side panes resize, collapse, reset and persist;
  the main content keeps a minimum width) and `ui.truncate-not-push` (SHOULD: long text truncates
  with a full-text tooltip; a row's title keeps a floor, secondary items cap first). 25 UI principles.
- list-selection-model.md: a click on empty list space clears the selection; the cursor stays.
- pointer-ui-gotchas.md §Trees: double-click toggles a tree row (item 20); indentation grows at
  every depth (item 21).
- Field evidence: one tag-organizer implementation.

## [2.0.3] - 2026-12-16

- Pointer: §Overview names `taganize-design` for the data model of tag-based organizers.

## [2.0.2] - 2026-12-10

- Pointer: `repo-docs` is retired (wensdev ADR 0014), no longer "still serves repos not yet migrated".

## [2.0.1] - 2026-12-10

- Points to `repo-guides` instead of the frozen `repo-docs` (wensdev BACKLOG T25). No artifact change.

## [2.0.0] - 2026-12-09

- All 58 principles across the 5 domains cite a stable `<domain>.<slug>` ID instead of a number
  (ADR 0009 ID policy, as `repo-guides`): Index tables, body markers, Deep References tables,
  and every `(violates N)`/`principle N` cross-reference rewritten to match. A new `## Retired`
  table tracks future ID changes. `references/migrations/v1-to-v2.md` maps every old number.
- Grades table's deviation column cites `repo-guides docs.deviation-adr`/`docs.adr-scope`
  instead of the frozen `repo-docs 15`–17 numbering.
- No principle's grade or text changed.

## [1.1.1] - 2026-12-09

- Wording: universal coding conduct is the agent instruction file's job (was "`CLAUDE.md`'s job"), matching `AGENTS.md` as the instruction file.

## [1.1.0] - 2026-12-09

- Adds `audit` (§Audit): a read-only review of a repo or change against this skill, reporting
  each finding with the rule it breaks. No artifact changes.
- The maintenance note now points to ADR 0009 for version and history.

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: guide.
