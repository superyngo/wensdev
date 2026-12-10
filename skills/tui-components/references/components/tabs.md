# Tabs

One row of titles over one region; exactly one tab is active and its pane fills the region.
Web terms covered: Tabs, Tab bar, Segmented navigation (a Navbar that switches views is the
same component in a header). For the phone bottom tab bar see [mobile-shell](mobile-shell.md).

**Build or buy:** built-in `Tabs` draws a fixed row and highlights one title, but it has no
overflow handling and no per-tab hit rects. Self-write the layout below (a pure function) and
draw each tab as a `Span`; the overflow rule is the part to get right.

## State

```rust
pub struct TabsState {
    pub active: usize,
    /// First tab shown when the row overflows; the only scroll state.
    pub first: usize,
}

pub struct Layout {
    /// (tab index, x offset, width); a cut tab only at the far end, never the active one.
    pub tabs: Vec<(usize, u16, u16)>,
    pub left: bool,  // more tabs to the left: draw `‹`
    pub right: bool, // more tabs to the right: draw `›`
    pub first: usize,
}

pub fn layout(titles: &[&str], active: usize, first: usize, width: u16) -> Layout;
```

- **Pure layout.** Render calls `layout` with the stored `first` and draws what it returns; it
  never writes state (`ui.pure-render`). After a key or click changes `active`, the handler
  stores `layout(..).first` back, using the width of the last frame's tab row (C2).
- **Sticky first tab.** `first` moves only when the active tab would leave the view: to the
  active tab when it is left of `first`, otherwise forward just far enough that
  `first..=active` fits (`ui.sticky-cursor`). Moving back inside the view does not scroll.
- **Active is always whole.** Only a tab after the active one may be cut at the far edge. An
  active tab wider than the whole row is the one exception: it is cut to fit.
- No wrap at the ends: `→` on the last tab does nothing.

## Geometry

```text
 overview  設定 settings  logs  permissions  network  ＷＩＤＥ 寬字  about      fits: no markers
‹ permissions  network  ＷＩＤＥ 寬字  about                                   overflow, at the end
  overview  設定 settings  logs  permissions                                 ›  overflow, at the start
```

- A title is drawn as ` title ` (one space each side) and tabs sit side by side; the padding is
  the gap. Widths are display widths (C7): a CJK title takes two columns per glyph.
- All titles fit: no markers, nothing reserved. Overflow: one column at each edge is kept for
  `‹` / `›`, drawn in `accent` only on a side that has more tabs.
- The pane sits below the row (a muted rule between them is optional).

## Render

| Part | Style |
|---|---|
| Active tab, region has focus | `focus` (the region's cursor, `ui.focus-visible`) |
| Active tab, focus elsewhere | `selection` |
| Other tabs | panel; hover adds `hover` |
| `‹` `›` | `accent` |

The active tab keeps a visible mark without color: `focus` and `selection` differ by reverse
or underline under `no_color` (C8).

## Input

| Event | Effect |
|---|---|
| `←` / `→` (aliases `[` / `]`) | Previous / next tab, clamped |
| `1`–`9` | Jump to that tab when it exists; otherwise nothing |
| Click a tab | Activate it; the region takes focus |
| Click `‹` / `›` | Previous / next tab, same as `←` / `→` (so the marker has a keyboard path, C5) |

- Tab / Shift-Tab stay with the app's region focus order (C4); tabs do not take them.
- When the tab row shares the region with other horizontal controls, keep `[` `]` and digits
  and drop `←` `→`.
- Hints ([key-hint-bar](key-hint-bar.md)): `← prev tab` only when there is a previous tab,
  `→ next tab` only when there is a next one.

## Edge cases

- Resize: the stored `first` may be stale; `layout` re-derives a view that shows the active
  tab, so the frame is right before any key is pressed.
- Width 0 or no titles: empty layout, nothing drawn, no tab in the hit map.
- Closing and reordering tabs are not part of this spec. A closable tab row needs the
  close-confirm rules of [modal-dialog](modal-dialog.md) and the reorder index rule
  (`wens-dev-principles ui.reorder-index`).

## Acceptance

- [ ] When all titles fit, every tab is in the hit map, no markers show, and each tab's rect is
      its display width (CJK counted as two).
- [ ] When they overflow, `‹` / `›` show only on a side with more tabs; stepping to the end and
      back keeps the active tab whole and in view, and moving back inside the view does not
      scroll.
- [ ] `←` `→` clamp at the ends, `[` `]` are aliases, digits jump, a digit with no tab does
      nothing.
- [ ] Clicking a tab activates it; clicking `‹` / `›` moves to the previous / next tab.
- [ ] The pane follows the active tab, and after a resize narrower the active tab is still drawn.
- [ ] The active tab is drawn as the cursor only while the region has focus.
- [ ] Hints show only the valid direction, and clicking one presses its key.
- [ ] Tab keys act only where the tab row is.

Lab ([wens-tui-lab](https://github.com/superyngo/wens-tui-lab)): `src/tabs.rs` (`TabsState`,
`layout`, `label`, `TITLES`), the gallery tabs page (`src/gallery.rs` `render_tabs`,
`tab_step`, `tab_follow`, `GTarget::Tab` / `TabMore` / `TabBar`), hints in `src/hints.rs`
`gallery_hints`. Tests in `src/tests.rs`: `tabs_fit_without_markers_when_there_is_room`,
`overflowing_tabs_scroll_and_keep_the_active_tab_in_view`, `tab_keys_clamp_jump_and_alias`,
`clicking_a_tab_or_a_marker_switches`,
`tab_pane_follows_the_active_tab_and_resize_keeps_it_in_view`,
`active_tab_is_the_cursor_only_while_the_page_has_focus`,
`tab_hints_show_only_valid_directions_and_press_their_key`,
`tab_keys_belong_to_the_tabs_page_only`; `scripts/pty/s8.json`.

## Reference

ratatui `Tabs` (fixed row, no overflow). Bottom tab bar on phones:
[mobile-shell](mobile-shell.md).
