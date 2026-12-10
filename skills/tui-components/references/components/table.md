# Table

Column-aligned rows with a header; a sticky cursor over the data rows, sortable by column, and
columns dropped by priority when the width runs out. Web terms covered: Table, Data grid.

**Build or buy:** the built-in `Table`/`Row`/`Cell` widgets draw columns and a header; they do
not decide widths, priority drop, or sort order. Self-write that state and feed the result to
the built-in widget for drawing.

## State

```rust
pub struct Column {
    pub title: &'static str,
    pub width: u16,
    /// Lower drops first when the row is too narrow for every column.
    pub priority: u8,
}

#[derive(Clone, Copy, PartialEq, Eq)]
pub enum Dir { Asc, Desc }

pub struct TableState {
    pub cursor: usize,
    pub scroll: usize,
    pub sort_col: usize,
    pub dir: Dir,
    /// Row indices in display order after the last sort.
    pub order: Vec<usize>,
}

pub fn visible_columns(cols: &[Column], width: u16) -> Vec<usize>;
pub fn column_x(cols: &[Column]) -> Vec<u16>;
```

- `cursor` indexes into `order` (display position), not the row's identity — sorting resets
  both `cursor` and `scroll` to 0, since the row under the old cursor index is no longer the
  same row (surprise otherwise).
- `step`/`edge` move `cursor` and clamp (no wrap), same shape as every other list cursor in
  this skill. `follow()` keeps `scroll` sticky to `cursor` (`ui.sticky-cursor`) against the
  number of visible data rows (the viewport height **minus the header row**).
- `sort_by(col)`: same column → flip `dir`; a different column → that column, `Dir::Asc`.
  `sort_next()`/`sort_reverse()` are the keyboard equivalents (cycle the sorted column forward,
  flip the current one).
- The first column never drops (it is the row's identity); `visible_columns` walks the rest in
  priority order, removing the lowest first, until what remains fits `width`.

## Geometry

```text
 Name                   Owner     Status    Updated      header always first
 日期選擇器 date-picker  wen       ready     2 days ago   CJK counted at 2 cols, cut with …
 ...
```

- Column x-offsets (`column_x`) are the running sum of visible columns' widths plus one gap
  column between them. A cell too long for its column is cut with `…` at display width (C7).
- Narrower than every column's minimum: `visible_columns` drops by ascending priority until it
  fits, the first column surviving down to the smallest width that still shows something.

## Render

| Part | Style |
|---|---|
| Header cell | `accent`; sortable column also shows `▲`/`▼` for the active sort |
| Cursor row | `focus` (`ui.focus-visible`) |
| Other rows | `panel`; alternating shade optional |

## Input

| Event | Effect |
|---|---|
| `↑` / `↓`, `PageUp` / `PageDown`, `Home` / `End` | Move the cursor over data rows, clamped |
| Click a data row | Cursor to that row |
| Click a header cell | Sort by that column: ascending, a second click reverses |
| `s` / `S` | Keyboard sort: next column ascending / reverse the current column |
| Wheel over the body | Scroll without moving the cursor, clamped |

- Sorting resets the cursor to the top row of the new order (surprise otherwise, since "row 3"
  is a different record after a sort).
- Hints ([key-hint-bar](key-hint-bar.md)): `↑↓ move`, `s sort`, `S reverse`.

## Edge cases

- Too narrow for every column including the first: the first column still draws, cut to
  whatever width remains; never fully dropped.
- Zero data rows: header only, no cursor, no crash.
- Resize while sorted: `order` is unaffected (it only changes on a sort), `visible_columns`
  re-derives from the new width every frame (`ui.pure-render`).

## Acceptance

- [ ] `↑↓` `PageUp`/`PageDown` `Home`/`End` and a row click all move the cursor, clamped, with
      no wrap.
- [ ] The view is sticky: scrolling a short viewport never loses the cursor row.
- [ ] A header click sorts ascending; a second click on the same header reverses; `s`/`S` do
      the same from the keyboard; any sort resets the cursor to the top.
- [ ] A cell too long for its column is cut with `…`; the full value is never required to fit.
- [ ] Too narrow for every column drops the lowest-priority ones first; the first column is
      never dropped.

Lab ([wens-tui-lab](https://github.com/superyngo/wens-tui-lab)): `src/table.rs` (`Column`,
`COLUMNS`, `DROP_ORDER`, `ROWS`, `Dir`, `TableState`, `step`/`edge`/`sort_by`/`sort_next`/
`sort_reverse`/`resort`/`follow`/`visible_columns`/`column_x`/`cell`), the gallery table page
(`src/gallery.rs` `TABLE_PAGE`, `GTarget::TableHeader`/`TableRow`/`TableBody`, `table_rows`,
`table_follow`, `render_table`), hints in `src/hints.rs` `gallery_hints`. Tests in
`src/tests.rs`: `cursor_moves_with_arrows_pgup_pgdn_home_end_clamped`,
`the_cursor_is_sticky_when_the_view_is_shorter_than_every_row`,
`a_header_click_sorts_ascending_then_a_second_click_reverses_and_resets_the_cursor`,
`s_cycles_columns_ascending_and_shift_s_reverses`,
`a_cell_too_narrow_for_its_text_is_cut_with_an_ellipsis`,
`too_narrow_for_every_column_drops_low_priority_ones_but_never_the_first`;
`scripts/pty/s10.json`.

## Reference

ratatui `Table`/`Row`/`Cell` (drawing only, no sort/priority-drop state).
