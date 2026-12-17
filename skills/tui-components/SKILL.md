---
name: tui-components
description: Use when building, reviewing, or choosing Rust ratatui TUI components — menu, dropdown, modal/confirm, toggle tree, sidebar, split panes with draggable dividers, floating windows, mobile view (bottom sheet, swipe, tab bar), toast, tabs, key-hint bar — or mapping web UI vocabulary to terminal equivalents. Covers state/render/hit-test contracts, keyboard, mouse and touch behavior, CJK width, theming, and crate-vs-self-write.
allowed-tools: Read, Grep, Glob
metadata:
  version: "1.4.2"
  capabilities: "audit guide"
---

# TUI Components (ratatui)

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `audit` | `/tui-components audit`, or reviewing a ratatui app's components | §Audit |
| `guide` | Building, reviewing, or choosing a ratatui component | §Component index, §References |

## Overview

Specifications for standard terminal UI components on ratatui 0.30 + crossterm, distilled from
herdr (a mouse-first ratatui app) and the maintained ratatui ecosystem. Each spec fixes the
*behavior* — state, geometry, keys, mouse, edge cases, acceptance — so every project's menu or
tree behaves the same; the code is yours or a crate's.

This file is a **router**. Read [references/contracts.md](references/contracts.md) once per
project, then the spec of the component you are building.

## The doctrine

**A component is four separable parts: State, Geometry, Render, Input.**

- **State** is plain data owned by the app (`highlighted`, `scroll`, `collapsed: HashSet<Id>`).
  No terminal handles, no widgets stored in state.
- **Geometry** is a pure function `(area, state, content) -> rects`, saturating and clamped,
  returning `None` when the area is too small. It runs once per frame.
- **Render** draws from state + geometry and emits a **frame hit map** (rect → target). It
  never mutates app state.
- **Input** maps keys and mouse events to state transitions; mouse hits resolve against the
  hit map of the frame the user actually saw.

## Component index

| Component | Spec | Status |
|---|---|---|
| Menu / dropdown / context menu | [references/components/menu-dropdown.md](references/components/menu-dropdown.md) | Specified |
| Modal / dialog / confirm | [references/components/modal-dialog.md](references/components/modal-dialog.md) | Specified |
| Toggle tree (accordion, collapsible groups) | [references/components/toggle-tree.md](references/components/toggle-tree.md) | Specified |
| Sidebar list navigation | [references/components/sidebar-nav.md](references/components/sidebar-nav.md) | Specified |
| Split panes / tiling workspace (drag dividers, preset layouts) | [references/components/split-panes.md](references/components/split-panes.md) | Specified |
| Floating windows / desktop (z-order, move, resize, snap, taskbar) | [references/components/floating-windows.md](references/components/floating-windows.md) | Specified |
| Mobile shell (phone terminals: app bar, tab bar, FAB, snackbar undo, pull-to-refresh) | [references/components/mobile-shell.md](references/components/mobile-shell.md) | Specified |
| Bottom sheet / action sheet | [references/components/bottom-sheet.md](references/components/bottom-sheet.md) | Specified |
| Swipe actions (row reveal) | [references/components/swipe-actions.md](references/components/swipe-actions.md) | Specified |
| Key-hint bar (status-line key legend, clickable hints) | [references/components/key-hint-bar.md](references/components/key-hint-bar.md) | Specified |
| Toast (corner notices, expiry, sticky errors) | [references/components/toast.md](references/components/toast.md) | Specified |
| Progress bar / spinner (job state, unknown vs known size) | [references/components/progress-spinner.md](references/components/progress-spinner.md) | Specified |
| Tabs (overflow markers, sticky scroll) | [references/components/tabs.md](references/components/tabs.md) | Specified |
| Checkbox / radio / switch (tri-state "all", one-row radio) | [references/components/choice-controls.md](references/components/choice-controls.md) | Specified |
| Breadcrumb (links to ancestors, middle fold) | [references/components/breadcrumb.md](references/components/breadcrumb.md) | Specified |
| Tooltip (hover dwell, status-line hint) | [references/components/tooltip.md](references/components/tooltip.md) | Specified |
| Table (column layout, priority drop, sort) | [references/components/table.md](references/components/table.md) | Specified |
| Command palette (fuzzy action filter) | [references/components/command-palette.md](references/components/command-palette.md) | Specified |
| Everything else in the web UI vocabulary | [references/catalog.md](references/catalog.md) | Mapped, not yet specified |

## References

- **[wens-tui-lab](https://github.com/superyngo/wens-tui-lab)** — runnable worked example of
  the specs (tile, desk, gallery, mobile modes) with TestBackend and pty tests. Each component
  spec ends its Acceptance with a `Lab:` paragraph naming the lab files, symbols, and tests.
- **[references/contracts.md](references/contracts.md)** — rules every component obeys:
  anatomy, frame hit map, overlay stack and focus, baseline keymap, mouse, geometry safety,
  CJK width, theme roles, persisting UI state by identity, testing, drag sessions, touch input.
- **[references/catalog.md](references/catalog.md)** — web UI term →
  terminal equivalent → disposition (direct / adapt / skip) → spec or crate; plus
  terminal-only components the web list lacks, and the adopt-or-self-write rule.
- **[references/ecosystem.md](references/ecosystem.md)** — evidence: maintained crates checked
  against ratatui 0.30, and herdr as a reference application.

## Companion skills

- `wens-dev-principles` (`ui` domain) owns the surface-independent rules these specs cite by
  number: focus visibility (`ui.focus-visible`), sticky-cursor scrolling (`ui.sticky-cursor`, deep reference
  `scrollable-list-viewport.md`), confirm + preserve state (`ui.confirm-destructive`), text-field contract
  (`ui.text-editing`), Esc peels one layer (`ui.global-keys`), second-click toggle (`ui.toggle-close`), pure render (`ui.pure-render`),
  resize-aware (`ui.resize-aware`), `NO_COLOR` (`ui.degrade`). This skill does not restate them.
- `rust-crossplatform-app` owns where the TUI host sits in the workspace (thin host over a
  headless core); components here live in that host crate.
- `taganize-design` owns the tag-pool model a toggle tree may browse (path tags, implied
  ancestors, distinct counts, drag moves and copies); the toggle-tree spec here owns the component.

## Common Mistakes

- Storing a `ratatui` widget or a `ListState` copy in app state and letting the two drift
  (violates the State part; keep one source).
- Recomputing geometry in the mouse handler with different inputs than render used — clicks
  land on the wrong row after a resize (use the frame hit map).
- `area.width - 2` on a zero-width area: panic in debug, wrap in release (use `saturating_sub`).
- Measuring labels with `str::len()` or `chars().count()` — CJK and emoji overflow the popup
  (use display width).
- Collapsing a tree group that contains the focused row and losing the cursor (`ui.focus-visible`).
- Keying collapsed/expanded state by row index — a reload expands the wrong group (`ui.confirm-destructive`).
- A modal that lets keys fall through to the pane underneath.
- Pushing a container's hit rect after its rows: the hit map is last-wins, so the body swallows
  every row click (push body first, C2).
- Re-running layout in the mouse handler during a drag; capture the target geometry at press and
  let the session own the pointer until release (C11).

## Audit

Read-only: check a ratatui app's components, and change nothing. Report each finding with its
file and symbol and the contract or spec section it breaks.

1. Map each component in the code to its row in §Component index. A component the catalog only
   maps gets the contracts, not a spec.
2. Check every component against [contracts.md](references/contracts.md) C1–C12, in particular:
   no widget or `ListState` copy in app state (C1); mouse hits resolved against the rendered
   frame's hit map, body pushed before rows (C2); a modal swallows keys (C3); saturating
   geometry (C6); display width, never `len()` (C7); state keyed by identity (C9); a drag
   session owns the pointer until release (C11).
3. Check each specified component against its spec's `## Acceptance` list.
4. Check §Common Mistakes and the `wens-dev-principles` `ui` rules cited in §Companion skills.
