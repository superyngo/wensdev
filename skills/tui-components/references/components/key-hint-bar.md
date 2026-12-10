# Key-hint Bar

A row (usually part of the status line) listing the keys that work right now: `q quit  tab
focus  x close`. It is the persistent key surface `wens-dev-principles ui.global-keys` asks
for. Web terms covered: Footer hints, keyboard-shortcut legend, toolbar hints.

**Build or buy:** self-write. It is one row of spans plus a priority layout; the important
part is that the hints come from the same state the key handlers branch on.

## State

The bar stores nothing. Each frame it is derived from app state:

```rust
use crossterm::event::KeyEvent;

#[derive(Debug, Clone, PartialEq)]
pub struct Hint {
    pub key: &'static str,   // "q", "↵", "ctrl-b", "↑↓"
    pub label: &'static str, // "quit"
    /// The key a click sends; None for a key family ("↑↓", "arrows").
    pub press: Option<KeyEvent>,
    /// 0 stays longest; higher numbers are dropped first.
    pub priority: u8,
}

pub struct Bar {
    /// Drag state ("resizing 50%") or the last action's result ("closed editor #1").
    pub message: Option<String>,
    pub hints: Vec<Hint>,
}

pub fn bar(app: &App) -> Bar; // one branch per state: drag, overlay kind, mode, page
```

Rules for `bar`:

- **Only valid keys.** Mirror the key handler's own conditions. A key that does nothing now is
  absent, not muted: the window keys disappear when no window is focused, `cancel` disappears
  when nothing is running.
- **Innermost state wins.** Drag session, then the open overlay, then the mode/page. While a
  menu is open the bar lists the menu's keys (`esc close  ↵ choose  ↑↓ move`), not the mode's.
- **Priorities.** 0 for the way out (`q quit`, `esc close`/`esc back`), 1 for the primary
  action (`↵`, `tab`), 2+ for the rest. Ties keep their listed order.
- **Message.** A result message lasts until the next key or click. Clear it at the top of
  key and mouse-down handling, then let the handler set a new one.

## Geometry

Hint width = `width(key) + 1 + width(label)` in display columns (C7). Two columns between
hints and between the message and the first hint.

```text
 F1 tile   F2 desk   L layout  closed editor #1  q quit  tab focus  | split right
└──── other bar contents ────┘└─ message ──────┘└─ hints, kept by priority ─────┘
```

```rust
/// Kept hints in listed order, with x offsets; the message's width (0 = hidden).
pub fn layout(message: Option<&str>, hints: &[Hint], width: u16) -> Placed;
```

1. Sort hint indices by priority (stable). The **priority-0 width** is the run of priority-0
   hints that fits.
2. The message gets `width − priority-0 width − gap`, truncated with `…` (C7). It never pushes
   out a priority-0 hint.
3. Fill the remaining width with hints in priority order and **stop at the first one that
   does not fit**. A lower-priority hint never shows while a higher one is hidden. A hint is
   whole or absent, never cut.
4. Kept hints are drawn in their listed order, not priority order.
5. Other contents of the same row (mode tabs, taskbar) stop short of the priority-0 width, so
   `q quit` stays visible with a full taskbar.
6. If even the first priority-0 hint does not fit, show no hint.

## Render

- Key in `accent` + bold, label in `muted`, on the bar's `panel` background (C8). Without
  color the bold key still separates the two.
- A hovered clickable hint gets the hover treatment (underline; italic without color), never
  the focus style (`ui.focus-visible`).
- Each clickable hint's rect goes in the hit map as `Hint(KeyEvent)` (C2). Family hints and
  the message are not hit targets; clicks there land on the bar itself.

## Input

| Event | Effect |
|---|---|
| Left click on a hint with `press` | Handle it exactly as that key event, modifiers included |
| Left click on a family hint or the message | Whatever a click on the bar does (nothing) |
| Right click on a hint | The bar's context menu |
| Pointer moves over a hint | Hover style |

A click on a hint while a modal is open is still a keystroke, and the modal receives it (C3):
the bar only lists keys the modal accepts, so `esc cancel` closes it and nothing reaches
the layer underneath.

## Edge cases

- Labels that change with state (`↵ start` / `↵ pause` / `↵ resume`) are separate static
  labels picked per state, not formatted strings.
- Mobile/touch layouts have no hint bar; their actions are visible tap targets (C12).
- A hint whose key the app remaps must come from the same keymap table, or the bar lies.
- Very narrow bars: other row contents shrink to zero width and take no gap.

## Acceptance

- [ ] The bar lists only keys valid now: opening a menu replaces the mode hints with the
      menu's, and the window keys vanish when no window is focused.
- [ ] A narrow bar drops whole hints, lowest priority first; a lower-priority hint never
      shows while a higher one is hidden; no hint is cut.
- [ ] Priority-0 hints survive a long message (the message is truncated) and a full taskbar.
- [ ] Too narrow for the first priority-0 hint, the bar shows no hint.
- [ ] Clicking a hint sends its key, modifiers included; with a confirm open, clicking
      `esc cancel` closes it.
- [ ] Family hints (`↑↓`, `arrows`) are not clickable.
- [ ] A hovered hint gets the hover style; keys are bold.
- [ ] A result message stays until the next key or click.
- [ ] During a divider drag the bar shows the drag state and `esc restore`.
- [ ] Wide-glyph keys and labels are measured in display columns.

Lab ([wens-tui-lab](https://github.com/superyngo/wens-tui-lab)): `src/hints.rs` (`Hint`, `Bar`, `bar`, `layout`, `reserved`),
`src/ui.rs` `render_bar`, `Target::Hint` in `src/app.rs` `on_mouse`. Tests: in `src/hints.rs`
`wide_bar_keeps_every_hint_in_listed_order`, `narrow_bar_drops_lowest_priority_whole_hints_first`,
`a_lower_priority_hint_never_shows_while_a_higher_one_is_hidden`,
`the_message_is_truncated_before_a_priority_zero_hint_is_dropped`,
`too_narrow_for_the_top_hint_shows_no_hint_at_all`, `wide_glyph_keys_and_labels_are_measured_in_columns`;
in `src/tests.rs` `hints_follow_the_state_they_describe`, `desk_window_keys_vanish_when_no_window_is_focused`,
`a_narrow_bar_shows_only_whole_hints_and_keeps_quit`, `a_full_taskbar_never_pushes_out_quit`,
`clicking_a_hint_sends_its_key_even_over_a_modal`, `a_family_hint_is_not_clickable_and_a_ctrl_hint_sends_the_modifier`,
`a_hovered_hint_gets_the_hover_style_and_keys_are_bold`,
`a_result_message_lasts_until_the_next_key_and_never_pushes_out_quit`,
`a_divider_drag_shows_its_state_and_the_esc_hint`; `scripts/pty/s7.json`.

## Reference

`wens-dev-principles ui.global-keys` (consistent keys, persistent key-hint footer).
