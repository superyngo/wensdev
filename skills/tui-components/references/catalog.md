# Component Catalog

Web UI vocabulary mapped to terminal equivalents. Source list: HyC Wiki UI terminology article
(navigation, overlays, content display, actions/inputs, status/indicators). Disposition:

- **Direct** — same concept, terminal rendering.
- **Adapt** — the need exists; the web form does not fit a character grid.
- **Skip** — no terminal value; do not build.

Spec status: **Specified** (has a spec under `components/`), **Mapped** (row only).

## Adopt or self-write

1. Built-in ratatui widget covers it → use it (`List`, `Table`, `Tabs`, `Scrollbar`, `Gauge`,
   `LineGauge`, `Block`, `Clear`, `Paragraph`).
2. A 0.30-ready crate covers it **and** lets the app own the state the contracts require
   (contracts C1, C9) → adopt it, wrapped behind your own small API so swapping is local.
3. Otherwise self-write to the spec. Most overlays are under 150 lines; the spec is the hard
   part, not the drawing.

Reject a crate that is pinned to an older ratatui, stores app identity by index, or cannot
report the rects it drew (no way to build the frame hit map, C2). Which crates are 0.30-ready, as
of the last check: [ecosystem.md](ecosystem.md).

## Navigation & layout

| Web term | Terminal equivalent | Disposition | Spec / crate | Status |
|---|---|---|---|---|
| Navbar | Top bar or tab bar, one row (two on touch) | Direct | built-in `Tabs`; view switcher = [tabs](components/tabs.md) | Mapped |
| Sidebar | Vertical navigable list, optionally sectioned | Direct | [sidebar-nav](components/sidebar-nav.md) | Specified |
| Breadcrumb | Path line in a header, `a › b › c`, segments clickable | Direct | [breadcrumb](components/breadcrumb.md) | Specified |
| Hamburger menu | Collapsed sidebar (icon/one-char rail) or a launcher button opening a menu | Adapt | [sidebar-nav](components/sidebar-nav.md), [menu-dropdown](components/menu-dropdown.md) | Specified |
| Tab | Tab bar switching panes in one region | Direct | [tabs](components/tabs.md); built-in `Tabs` | Specified |
| Bottom navigation / tab bar | One-row bottom tab bar replacing F-key mode switches on touch | Direct | [mobile-shell](components/mobile-shell.md) | Specified |
| App bar / stack navigation | One-row header with ` ‹ ` back and ` ⋮ ` overflow; full-screen pushed screens | Direct | [mobile-shell](components/mobile-shell.md) | Specified |
| Footer | Status line + key-hint bar | Adapt | self-write | Mapped |

## Overlays & popups

| Web term | Terminal equivalent | Disposition | Spec / crate | Status |
|---|---|---|---|---|
| Pop-up | Any bordered overlay over `Clear` | Direct | [modal-dialog](components/modal-dialog.md) | Specified |
| Modal | Overlay capturing all input until dismissed | Direct | [modal-dialog](components/modal-dialog.md) | Specified |
| Dialog | Modal with message + action buttons; confirm | Direct | [modal-dialog](components/modal-dialog.md) | Specified |
| Tooltip | Hover popup (mouse) or status-line hint for the focused control (keyboard) | Adapt | [tooltip](components/tooltip.md) | Specified |
| Dropdown | Anchored menu below/above its trigger | Direct | [menu-dropdown](components/menu-dropdown.md) | Specified |
| Toast | Corner overlay, auto-expiring, never takes focus | Direct | [toast](components/toast.md); `ratatui-toaster` | Specified |
| Snackbar | Bottom row with one action (UNDO), auto-expiring; replaces confirm dialogs on mobile | Direct | [mobile-shell](components/mobile-shell.md) | Specified |
| Bottom sheet / action sheet | Bottom-anchored menu over a scrim, grabber toggles the detent; context menu on touch | Direct | [bottom-sheet](components/bottom-sheet.md) | Specified |

## Content display

| Web term | Terminal equivalent | Disposition | Spec / crate | Status |
|---|---|---|---|---|
| Card | Bordered `Block` grouping a record | Adapt | built-in `Block` | Mapped |
| Carousel / Slider | — | Skip | — | — |
| Accordion | Toggle tree / collapsible sections | Direct | [toggle-tree](components/toggle-tree.md) | Specified |
| Hero | — | Skip | — | — |
| Skeleton | Dim placeholder rows or a spinner while loading | Adapt | `throbber-widgets-tui` | Mapped |

## Actions & inputs

| Web term | Terminal equivalent | Disposition | Spec / crate | Status |
|---|---|---|---|---|
| Button | Bracketed label ` ↵ continue ` with a hit rect and a key hint | Adapt | self-write ([modal-dialog](components/modal-dialog.md) action row) | Specified |
| FAB | 7×3 rounded `+` box over the list's bottom-right corner (mobile view only), lifted above the snackbar | Adapt | [mobile-shell](components/mobile-shell.md) | Specified |
| Swipe actions | Row slides aside to reveal buttons; tap ` ⋯ ` / `←` paths, real drag as an enhancement | Adapt | [swipe-actions](components/swipe-actions.md) | Specified |
| Pull to refresh | Wheel-up overscroll at the list top, threshold-triggered | Adapt | [mobile-shell](components/mobile-shell.md) | Specified |
| Checkbox / Radio | `[x]` / `(•)` rows; Space toggles (`wens-dev-principles ui.space-cycles`) | Direct | [choice-controls](components/choice-controls.md); `tui-checkbox` | Specified |
| Toggle / Switch | `on`/`off` value cycled by Space | Direct | [choice-controls](components/choice-controls.md) | Specified |
| Input / Text field | Single-line or multi-line editor honoring `wens-dev-principles ui.text-editing` | Direct | `tui-input`, `ratatui-textarea` | Mapped |

## Status & indicators

| Web term | Terminal equivalent | Disposition | Spec / crate | Status |
|---|---|---|---|---|
| Badge | One-cell glyph (`●`, count) beside a label | Direct | self-write | Mapped |
| Chip / Tag | Short styled span, optionally clickable filter | Direct | self-write | Mapped |
| Progress bar / Spinner | `Gauge` / `LineGauge`; throbber | Direct | [progress-spinner](components/progress-spinner.md); built-in, `throbber-widgets-tui` | Specified |
| Avatar | — | Skip | — | — |

## Terminal-only components (not in the web list)

These carry most of a TUI's usability and have no web-list row.

| Component | Purpose | Spec / crate | Status |
|---|---|---|---|
| Key-hint bar | Persistent list of currently valid keys (`wens-dev-principles ui.global-keys`) | [key-hint-bar](components/key-hint-bar.md) | Specified |
| Command palette | Fuzzy-filtered list of every action | [command-palette](components/command-palette.md) over [menu-dropdown](components/menu-dropdown.md) + input | Specified |
| Focus cycling | Tab/Shift-Tab between regions; one visible focus (`ui.focus-visible`) | `rat-focus` or self-write | Mapped |
| Scroll viewport + scrollbar | Sticky-cursor list scrolling (`ui.sticky-cursor`) | built-in `Scrollbar`, `tui-scrollview` | Mapped |
| Table | Column-aligned rows with a header | [table](components/table.md); built-in `Table` | Specified |
| Search / filter | Inline query narrowing a list | `tui-input` + self-write filter | Mapped |
| Split / resizable panes | Split tree with draggable one-cell dividers, preset layouts | [split-panes](components/split-panes.md) | Specified |
| Floating window / desktop | Overlapping windows in z-order: move, resize, grid and edge snap, min/max/close | [floating-windows](components/floating-windows.md) | Specified |
| Taskbar | One button per window in creation order; click raises / minimizes the active one | [floating-windows](components/floating-windows.md) | Specified |
| Inline confirm | Destructive action confirmed in place (`ui.confirm-destructive`) | [modal-dialog](components/modal-dialog.md) | Specified |
