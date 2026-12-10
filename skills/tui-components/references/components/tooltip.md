# Tooltip

A one-line popup that appears under a hovered control after a short dwell, or the same text
on the status line for a keyboard-focused control. Web terms covered: Tooltip.

**Build or buy:** no ratatui widget does hover dwell or popup placement. Self-write: a tick
counter for the dwell, a placement function (`menu-dropdown`'s `rect` pattern), and a render
that never registers a hit (so the popup can never block the click it floats over).

## State

```rust
/// Ticks since the hovered target last changed; 0 means "not dwelling" or "just changed".
pub hover_ticks: u16;
pub const DWELL_TICKS: u16 = 5; // ~500 ms at the app's 100 ms tick

pub fn place(anchor: Rect, text: &str, screen: Rect) -> Option<Rect>;
```

- One popup at a time, tied to whatever `hover` currently targets. `hover_ticks` increments
  only while the hovered target is unchanged and has a tip; reaching `DWELL_TICKS` shows it.
- **Resets to 0** on: the hovered target changing (including to none), any key, any mouse
  button event, and a resize. Dwelling again after a reset re-arms it from zero.
- No separate overlay state: the popup is derived each frame from `hover` + `hover_ticks`, so
  it never needs its own `Option<Overlay>` slot (`ui.pure-render`).

## Geometry

`place` anchors directly under the hovered rect's left edge, flips above when the row below
has no room, and clamps into `screen` (`geom::clamp_into`) so a popup near an edge never runs
off it. Width is the text's display width plus 2 (one cell of padding each side), clamped to
the screen; height is 1.

## Render

| Part | Style |
|---|---|
| Popup text | `panel`, on `accent`-bordered single-line `Block` (or a plain styled `Line` if a border is too wide for 1-line content) |

Drawn after everything else in the frame except overlays (`toast.md` is the only thing drawn
above content that should still sit below it — a popup from hovering through a toast is out of
scope). **Never pushed into the hit map**: the cell under it still resolves to whatever is
really there, so a click through the popup reaches it (`ui.overflow-scrolls` neighbor rule:
nothing transient blocks real content).

## Input

| Event | Effect |
|---|---|
| Hover (mouse move) over a tip-bearing control, unchanged for `DWELL_TICKS` | Popup appears under it |
| Move, any key, any mouse button, resize | Popup hides at once; `hover_ticks` resets to 0 |
| Keyboard focus on a tip-bearing control (no popup target) | Its tip shows on the status line instead ([key-hint-bar](key-hint-bar.md) message slot), replacing a transient result message while focus stays there |

- A mouse-only feature: on mobile there is no hover, so the keyboard/status-line path is the
  only one and should be reachable without a pointer.
- A click lands on whatever the popup covers, never the popup itself (no `Target` for it).

## Edge cases

- The anchor's own label may be truncated (`geom::truncate_to_width`) for its row width; the
  tip is always the untruncated text, in the popup or on the status line.
- No room anywhere on screen (anchor fills it): `place` returns `None`, nothing drawn.
- Losing focus or navigating away drops the status-line tip immediately, same as any key.

## Acceptance

- [ ] Hovering a tip-bearing control for the dwell shows a one-line popup under it; shorter
      than the dwell shows nothing yet.
- [ ] The popup is never in the hit map: a click where it is drawn reaches what is really
      there, not the popup.
- [ ] Moving off, any key, a mouse click, or a resize hides the popup at once; hovering again
      re-arms the dwell from zero.
- [ ] A keyboard-focused control shows its tip on the status line, not a popup.
- [ ] A row whose own label is truncated still reports its full tip text, in either form.
- [ ] A popup with no room below flips above; one that still cannot fit anywhere is not drawn.

Lab ([wens-tui-lab](https://github.com/superyngo/wens-tui-lab)): `src/tooltip.rs` (`place`,
`DWELL_TICKS`, demo `ROWS`/`label`/`tip`/`text`), `App::hover_ticks` and its resets in
`src/app.rs` (`on_resize`, `on_key`, `on_mouse`), `src/mobile.rs` (`wants_tick`, `tick`), the
gallery tooltip page (`src/gallery.rs` `TOOLTIP_PAGE`, `GTarget::TipRow`, `render_tooltip_rows`,
`tip_for`, `tip_status`), `render_tooltip` in `src/ui.rs`. Tests in `src/tests.rs`:
`hovering_a_row_shows_its_tip_only_after_the_dwell`,
`the_popup_does_not_block_a_click_on_what_it_covers`,
`moving_off_a_key_a_click_or_a_resize_hides_the_popup_and_dwelling_again_rearms_it`,
`the_focused_row_shows_its_tip_in_the_status_line_not_a_popup`,
`a_row_too_long_for_its_width_is_truncated_but_its_tip_is_the_full_text`;
`scripts/pty/s9.json`.

## Reference

No ratatui widget; adjacent patterns: [menu-dropdown](menu-dropdown.md) (anchored popup
placement), [key-hint-bar](key-hint-bar.md) (the status-line message slot reused here).
