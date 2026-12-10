# Command palette

A fuzzy-filtered list of every action valid right now, opened over any mode with one key.
Web terms covered: Command palette. Terminal-only component (no web-list row).

**Build or buy:** no ratatui widget does fuzzy matching, query editing, or an action registry.
Self-write over [menu-dropdown](menu-dropdown.md)'s existing registry (the status-bar context
menu's items) plus a small subsequence matcher and a text cursor.

## State

```rust
pub struct PaletteState {
    pub query: String,
    /// Char index (not byte) into `query`.
    pub cursor: usize,
    /// Index into the current filtered list, not into the full entry list.
    pub highlighted: usize,
}

/// `(score, matched char positions in the label)`; lower score is better. `None` when `query`
/// is not a subsequence of the label (case-insensitive).
pub fn score(label: &str, query: &str) -> Option<(i32, Vec<usize>)>;
pub fn filter(entries: &[MenuItem<Action>], query: &str) -> Vec<(usize, Vec<usize>)>;
```

- **Registry.** The entries are the status-bar context menu's items (every mode switch, plus
  `Layout…` in tile mode and `New window`/`Tile windows`/`Cascade windows` in desk mode,
  `Quit` last) — the same `MenuItem<Action>` list, not a parallel one, so the palette never
  drifts from the menu it mirrors.
- **Matching.** Case-insensitive subsequence match: every character of `query`, in order,
  somewhere in the label. Score rewards a contiguous run and an earlier start
  (`gaps * 10 + first_match_index`); ties keep the registry's order. An empty query matches
  everything with equal score, so the full list shows before typing.
- **Navigation.** `highlighted` indexes the filtered list, not the registry; `↑`/`↓` skip
  disabled entries and clamp (no wrap, unlike the context menu it mirrors — closing the
  palette on an unreachable edge would be surprising).
- **Query editing is a deliberate baseline**, not the full `ui.text-editing` contract:
  `←`/`→`, Home/End, `ctrl-a`/`ctrl-e`, Backspace/Delete, `ctrl-u` (clear to start),
  `ctrl-w` (delete word back). No selection, no clipboard, no undo — recorded here as a known
  gap against the Input catalog row, not silently missing.

## Geometry

A bordered overlay centered near the top third of the screen (`geom::centered_rect`), wide
enough for the longest label plus its key hint, tall enough for the query line plus a handful
of rows; it clamps into the screen like every other dialog in this skill.

```text
┌ palette ─────────────────────────────────────────────┐
│ > lay                                                 │
│                                                        │
│  Layout…                                           L  │
│                                                        │
└────────────────────────────────────────────────────────┘
```

## Render

| Part | Style |
|---|---|
| Query line | `panel`; the cursor cell is reversed |
| Highlighted row | `focus` |
| Other enabled rows | `panel`, matched characters bold |
| Disabled rows | `panel` + `muted`, still shown (never hidden) but not reachable |
| Key hint | right-aligned, `muted` unless the row is highlighted |

A disabled row stays visible (so the user sees what exists and why it is unavailable) but is
muted and skipped by both the cursor and a click, same convention as every other disabled
control in this skill.

## Input

| Event | Effect |
|---|---|
| `ctrl-p` (no overlay open, not mobile) | Opens the palette over tile, desk, or gallery, query empty |
| Typing | Filters by the fuzzy match; resets `highlighted` to the top of the new list |
| `↑` / `↓` | Move `highlighted`, skipping disabled rows, clamped |
| `↵` or a click on a row | Runs the entry's action if enabled, then closes; a disabled row does nothing but still consumes the click (does not close) |
| Esc | Clears a non-empty query first; closes on the next press (or immediately on an empty query) |
| Click outside the list | Closes without running anything |

- Not available on mobile: the mobile shell has its own navigation ([mobile-shell](mobile-shell.md)); `ctrl-p` is left for the terminal to use.
- Hints ([key-hint-bar](key-hint-bar.md)): `ctrl-p palette` shown whenever no overlay is open
  (outside mobile); `esc close`, `↵ run`, `↑↓ move` while the palette itself is open.

## Edge cases

- No matches: the list is empty, the query line still edits normally.
- Running an action that opens another overlay (e.g. `Layout…`) replaces the palette with it,
  same as choosing it from the context menu.
- The registry is read fresh on every keystroke and every open, so a mode switch while
  filtering (via a run action) immediately reflects the new mode's entries if reopened.

## Acceptance

- [ ] `ctrl-p` opens an overlay listing every action valid in the current mode with its key;
      available in tile, desk and gallery; not on mobile.
- [ ] Typing filters by a case-insensitive fuzzy subsequence match; matched characters are
      highlighted; a contiguous or earlier match sorts first.
- [ ] `↑↓` move the highlighted row, skipping disabled entries, clamped with no wrap; `↵` runs
      the highlighted entry when enabled and closes the palette; a disabled entry is muted and
      not reachable by `↵` or a click.
- [ ] The query is editable with `←→`, Home/End, `ctrl-a`/`ctrl-e`, Backspace/Delete, `ctrl-u`,
      `ctrl-w`; no selection, clipboard, or undo.
- [ ] Esc clears a non-empty query first; a second Esc, or Esc on an empty query, closes the
      palette.
- [ ] Clicking a row runs it, same as `↵`; clicking outside the list closes the palette without
      running anything.

Lab ([wens-tui-lab](https://github.com/superyngo/wens-tui-lab)): `src/palette.rs`
(`PaletteState`, `PaletteHit`, `score`, `filter`), `App::palette_entries` and the `ctrl-p` key,
`Overlay::Palette`/`Target::Palette` handling in `src/app.rs` (`overlay_key`, `overlay_mouse`),
`render_palette` in `src/ui.rs`, the gallery command-palette page (`src/gallery.rs`
`PALETTE_PAGE`, `GTarget::OpenPalette`, `open_palette`), hints in `src/hints.rs`
`bar`/`gallery_hints`. Tests in `src/tests.rs`:
`ctrl_p_opens_a_registry_scoped_to_the_mode_not_on_mobile`,
`typing_filters_by_fuzzy_subsequence_and_highlights_matches`,
`arrows_skip_disabled_entries_and_enter_runs_and_closes`,
`esc_clears_the_query_first_then_closes_on_the_next_press`, `clicking_a_row_runs_it`,
`clicking_outside_the_palette_closes_it_without_acting`; `scripts/pty/s11.json`.

## Reference

No ratatui widget. Builds on [menu-dropdown](menu-dropdown.md) (the registry it mirrors) and
the Input catalog row (`ui.text-editing`, the contract this spec's query editing is a baseline
subset of).
