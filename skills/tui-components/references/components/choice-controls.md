# Checkbox, Radio and Switch

Rows that each pick one value from a small closed set: a **checkbox** (on / off), a tri-state
**"all" checkbox** over a group, a **radio group** (one of N), a **switch** (on / off read as a
word). Web terms covered: Checkbox, Indeterminate checkbox, Radio button / group, Toggle,
Switch. All follow `wens-dev-principles ui.space-cycles`: Space advances the value.

**Build or buy:** self-write. Each control is a glyph and a label on one row; `tui-checkbox`
covers only the plain checkbox. The cursor and the tri-state rule are the parts to get right.

## State

```rust
pub enum Row { All, Item(usize), Theme, Sync, Telemetry /* disabled */ }
pub enum Tri { Off, Mixed, On }

pub struct Choices {
    pub items: [bool; 3],   // children of "all"
    pub theme: usize,       // radio value, index into its options
    pub sync: bool,         // switch
    pub cursor: usize,      // row index; never a disabled row
}

impl Choices {
    pub fn all(&self) -> Tri;               // derived from items, never stored
    pub fn step(&mut self, delta: isize);   // next enabled row, clamped
    pub fn cycle(&mut self, row: Row);      // Space / Enter / click
    pub fn pick(&mut self, delta: isize);   // ← → on the radio row, clamped
}
```

| Row | Space / `↵` / click | Glyph |
|---|---|---|
| Checkbox | flip | `[x]` / `[ ]` |
| "All" | `[ ]` or `[-]` → every child on; `[x]` → every child off | `[x]` / `[-]` / `[ ]` |
| Radio group | next option, wrapping | `(•)` chosen, `( )` others |
| Switch | flip | `[on ]` / `[off]` |
| Disabled | nothing | its value, `muted` |

- **The parent is derived.** "All" shows `[-]` when some but not all children are on; it has
  no value of its own (`ui.single-source`). Changing a child changes it.
- **A radio group is one row.** Its options sit side by side; the cursor is on the row, Space
  cycles (wrapping), `←` `→` pick the neighbour (clamped), a click on an option picks it.
- **Disabled rows** are drawn `muted`, skipped by `↑` `↓`, and are not in the hit map.

## Geometry

```text
 [-] all options                    tri-state parent
   [x] wrap lines                   children indented two columns
   [ ] show hidden 隱藏檔
   [ ] line numbers
 theme  (•) dark  ( ) light  ( ) auto     radio row: options two columns apart
 [on ] sync                         switch: the word carries the value
 [ ] telemetry (set by policy)      disabled, muted
```

- One row per control, the full width of the area; the whole row is the click target.
- Radio options are shown whole or not at all. When the next option does not fit, a `…`
  takes its place and the rest are reached with keys; never a cut `( ) a`.
- Labels use display width (C7); a CJK label takes two columns per glyph.

## Render

| Part | Style |
|---|---|
| Cursor row, area has focus | `focus` (`ui.focus-visible`) |
| Cursor row, focus elsewhere | panel (no second cursor) |
| Hovered enabled row | `hover` |
| Disabled row | `muted` |

The value is always in the glyph or the word, never only in color (C8).

## Input

| Event | Effect |
|---|---|
| `↑` / `↓` (`k` / `j`) | Previous / next enabled row, clamped |
| Space / `↵` | Advance the cursor row's value |
| `←` / `→` on the radio row | Previous / next option, clamped; elsewhere nothing |
| Click a row | Move the cursor there and advance it; the area takes focus |
| Click a radio option | Move the cursor to the radio row and pick that option |

- Hints ([key-hint-bar](key-hint-bar.md)) name what Space does on the cursor row:
  `space toggle` on a checkbox or switch, `space next` on the radio row, plus `←→ pick` there.
- When the area does not have focus, Space belongs to whatever does.

## Edge cases

- A group with every child disabled: "all" follows only enabled children, or is disabled too.
- A radio group with many options or long labels: switch to one row per option with `↑` `↓`
  and Space to pick, or to a [dropdown](menu-dropdown.md).
- Saved values that no longer exist (an option removed): fall back to the first option.

## Acceptance

- [ ] Space and `↵` advance every kind of row: checkbox flips, radio cycles and wraps, switch
      flips and shows its word.
- [ ] "All" shows `[-]` for a mixed group; Space on `[-]` checks every child, on `[x]` clears
      them; changing a child changes the parent.
- [ ] The cursor skips the disabled row and clamps at both ends; the disabled row is not in the
      hit map.
- [ ] On the radio row `←` `→` pick (clamped) and a click on an option picks it; elsewhere
      `←` `→` do nothing.
- [ ] The cursor row is drawn only while the area has focus; Space then goes elsewhere.
- [ ] The hint names what Space does on the cursor row, and clicking it presses Space.
- [ ] On a narrow row, radio options that do not fit whole are not drawn and a `…` shows.

Lab ([wens-tui-lab](https://github.com/superyngo/wens-tui-lab)): `src/choice.rs` (`Choices`,
`Row`, `ROWS`, `Tri`, `check`, `tri_glyph`, `radio`, `switch`), the gallery form page
(`src/gallery.rs` `render_choices`, `GTarget::ChoiceRow` / `ChoiceOption`), hints in
`src/hints.rs` `gallery_hints`. Tests in `src/tests.rs`: `space_and_enter_cycle_every_control`,
`all_checkbox_is_tri_state`, `disabled_row_is_muted_skipped_and_not_clickable`,
`radio_row_picks_with_arrows_and_clicks`, `choice_cursor_shows_only_while_the_page_has_focus`,
`choice_hints_name_what_space_does`, `narrow_radio_row_clips_options_without_overlap`;
`scripts/pty/s8.json`.

## Reference

Crate: `tui-checkbox` (plain checkbox only). Principle: `wens-dev-principles ui.space-cycles`.
