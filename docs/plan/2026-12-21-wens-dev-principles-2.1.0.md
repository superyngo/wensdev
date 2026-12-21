# Plan: wens-dev-principles 2.1.0 — generic layout lessons (T41)

Status: Shipped (2026-12-21)
Summary: Six generic layout lessons from one tag-organizer implementation become two UI
principles, three reference items in `wens-dev-principles`, and a split-panes section in
`tui-components`.

Backlog row: T41, opened by the taganize-design 2.2.0 plan
([2026-12-21-taganize-design-2.2.0.md](2026-12-21-taganize-design-2.2.0.md)). Owner decisions
2026-12-21: grades as recommended; tui-components split-panes gets collapse and persistence too.

## Tasks

| Lesson | Placement | Grade |
|---|---|---|
| Side panes resize, collapse, reset, persist; main content keeps a minimum | `ui.panes-adjustable`, ui/principles.md §F | SHOULD |
| Long text truncates with full text on hover; title floor, secondary items cap first | `ui.truncate-not-push`, §F | SHOULD |
| Click on empty list space clears the selection; cursor stays | list-selection-model.md §Clear all | ungraded |
| Double-click toggles a tree row | pointer-ui-gotchas.md item 20 | ungraded |
| Indentation grows at every depth | pointer-ui-gotchas.md item 21 | ungraded |
| Terminal side panes: toggle key, divider double-click reset, main minimum, persistence | tui-components split-panes.md §Collapse, reset, persistence | spec |

Versions: wens-dev-principles 2.1.0, tui-components 1.5.0, each with its CHANGELOG line.

## Checks

- `uv run --no-python-downloads scripts/check_structure.py` passes.
- The two new IDs appear in the index, the body and the Common Mistakes; the skills name no
  private repo or backlog ID.
