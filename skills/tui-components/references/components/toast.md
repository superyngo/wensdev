# Toast

A short notice in a corner of the screen ("settings saved", "build failed") that never takes
focus and, unless it is an error, goes away on its own. Web terms covered: Toast,
Notification, Alert (non-modal).

**Build or buy:** `ratatui-toaster` for a drop-in. Self-write when toasts must share your hit
map, theme roles and tick loop; the model below is small. On a phone-sized layout use the
[mobile-shell](mobile-shell.md) snackbar instead: one notice, full width, with an undo button.

## State

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Level { Info, Warning, Error }

pub struct Toast {
    pub id: u64,             // stable: hit targets and hover refer to it
    pub level: Level,
    pub text: String,
    pub ticks_left: Option<u16>, // None = sticky
}

/// Oldest first.
pub struct Toasts { pub items: Vec<Toast>, next_id: u64 }
```

| Level | Glyph | Lifetime (100 ms ticks) | Border role |
|---|---|---|---|
| Info | `i` | 30 (3 s) | `muted` |
| Warning | `!` | 50 (5 s) | `accent` |
| Error | `✗` | until dismissed | `danger`, bold |

- **Cap:** at most 3. A fourth drops the oldest **non-error**; only if all are errors does the
  oldest error go. An unread error outlives newer, less important notices.
- **Countdown:** each tick decrements every timed toast except the one under the pointer
  (reading pauses it). Ask the loop for ticks only while a timed toast exists; a sticky error
  alone needs none.
- **Desktop view only:** in the mobile view toasts are neither drawn nor counted down; they
  stay queued and appear when the desktop view returns.

## Geometry

The stack sits in the bottom-right of the **work area** (above the status bar), one column
from the right edge. The newest is nearest the corner; older ones stack upward.

```text
                                  ┌──────────────────────────────────────┐
                                  │ ✗ build failed: 3 errors in src/ＷＩ │
                                  │ ＤＥ.rs (click to dismiss)           │
                                  └──────────────────────────────────────┘
                                                      ┌──────────────────┐
                                                      │ i settings saved │
 F1 tile  F2 desk  …  q quit  ctrl-x dismiss toast    └──────────────────┘
```

- Width = `width(glyph + " " + text) + 4` (borders + one column padding each side), clamped
  to 12..=40 and to the area width − 1.
- Text wraps by display width (C7) to at most 2 lines; when longer, the second line ends in
  `…`. A wide glyph is never split across lines.
- Height = lines + 2. Walk newest → oldest; stop at the first toast that does not fit whole
  above the previous one. Nothing older is drawn either.
- Area narrower than 13 columns (minimum width + margin): draw no toast (they stay queued).

## Render

- Draw toasts **after content and the status bar, before any overlay**. Menus and dialogs
  cover them; toasts never cover a dialog.
- `Clear` the rect, bordered block in the level's role on the `panel` background (C8), the
  glyph first so the level reads without color (`ui.degrade`).
- Hovered toast: thick border.
- Push each toast's rect as `Toast(id)` (C2), after content and before overlays, so an
  overlay's targets win where they overlap.

## Input

| Event | Effect |
|---|---|
| Left click on a toast (no overlay open) | Dismiss that toast |
| Pointer over a toast | Pause its countdown; thick border |
| `ctrl-x` (no overlay open) | Dismiss the newest toast |
| Any other key, including Esc | Not the toast's; goes to the app as if no toast were shown |
| Any click while an overlay is open | The overlay's (C3), even over a toast |

Toasts never take focus, so they get one global key instead of a focus stop. `ctrl-x` is the
keyboard path C5 requires; its hint (`ctrl-x dismiss toast`, see [key-hint-bar](key-hint-bar.md))
shows only while a toast is up. Bind it before mode keys, so `ctrl-x` never reaches a plain
`x` handler. Esc stays with the focus layer (`ui.global-keys`).

## Edge cases

- A burst of notices: the cap and the error rule keep the stack readable. Coalesce identical
  texts upstream if bursts are normal.
- Resize: positions come from the current area each frame; nothing to fix up.
- A toast as the only report of a failure must be an error, so it cannot expire unread
  (`ui.keep-work`).
- A notice that needs an action (undo, retry) is not a toast: use a snackbar with a button,
  or a dialog.

## Acceptance

- [ ] The newest toast sits in the bottom-right corner just above the status bar; older ones
      stack above it.
- [ ] A toast never takes focus: keys still reach the app, and Esc does not dismiss it.
- [ ] Info expires after 3 s and warning after 5 s; an error stays until dismissed, and a
      lone error asks for no ticks.
- [ ] A click dismisses a toast; `ctrl-x` dismisses the newest, and its hint shows only
      while a toast is up; `ctrl-x` never acts as a plain `x`.
- [ ] Pointing at a toast pauses its countdown.
- [ ] A fourth toast drops the oldest non-error.
- [ ] A menu opened over a toast is drawn and hit on top of it; a click on the uncovered part
      of the toast closes the menu and leaves the toast.
- [ ] The level is readable without color, and wide text wraps by display width to 2 lines
      with `…`.
- [ ] A short area draws only the newest toasts that fit whole; an area that is too narrow
      draws none; no toast leaves the work area.
- [ ] The mobile view draws no toast and does not count down.

Lab ([wens-tui-lab](https://github.com/superyngo/wens-tui-lab)): `src/toast.rs` (`Toasts`: `push`, `dismiss`, `dismiss_newest`,
`tick`, `wants_tick`; `wrap`, `layout`), `src/ui.rs` `render_toasts`, the countdown in
`src/mobile.rs` `tick`, and the gallery toast page (`src/gallery.rs` `demo_toast`, `i` / `w` / `e`).
Tests: in `src/toast.rs` `a_fourth_toast_drops_the_oldest_but_not_an_error`,
`info_and_warning_expire_on_time_and_an_error_never_does`, `the_hovered_toast_does_not_count_down`,
`newest_sits_in_the_corner_and_older_ones_stack_above`, `a_short_area_draws_only_the_newest_that_fit_whole`,
`a_narrow_area_draws_none_and_width_never_exceeds_the_cap`,
`wrap_caps_lines_ends_in_an_ellipsis_and_keeps_wide_glyphs_whole`; in `src/tests.rs`
`a_toast_shows_in_the_bottom_right_corner_above_the_status_bar`, `a_toast_never_takes_focus_and_esc_leaves_it`,
`info_expires_by_ticks_and_an_error_stays_until_clicked`, `pointing_at_a_toast_pauses_its_countdown`,
`an_overlay_covers_a_toast_and_owns_the_mouse`, `levels_read_without_color_and_wide_text_stays_whole`,
`the_mobile_view_draws_no_toast_and_keeps_it_queued`, `toasts_fit_small_desktop_screens`,
`ctrl_x_dismisses_the_newest_toast_and_its_hint_shows_only_with_a_toast`; `scripts/pty/s7.json`.

## Reference

Crate: `ratatui-toaster`. Snackbar with undo: [mobile-shell](mobile-shell.md).
