# Page Layout

A design page explains an interface; it is not the interface. Make it obvious at a glance what
is drawn UI and what is annotation, which views belong to one group, and which to compare.

## File and structure

- One page per file: `design/system/pages/NN-<slug>.tsx`, default-exporting `(): Markup`.
  `NN` is a unique two-digit order; never reuse a number for two files.
- Copy the structure of an existing page: title, one-line subtitle, sections, margin notes.
  Use the shared `Page` / `Section` / `Row` / `Figure` components rather than re-deriving them.
- Pages under `design/pages/` are build output: never edit, never commit.

## Sheet vs mock-up

Keep the page light, with dark text for its titles, captions and notes. Apply the app theme
only inside mock-ups. Never spread the app background across the page.

## Sections and rows

Give each logical unit one section, such as all states of a component or the menus of one
panel. Open it with a rule on top, a heading and a one-line description.

Put variants meant for comparison in one row. Align their titles, mock-up tops and captions,
even when a caption is long or missing. Build the row as a grid whose children use
`grid-rows-subgrid`; do not nudge items with per-item offsets. Let a long caption wrap and make
the row taller. Never let text overlap.

## Flow, not coordinates

- Sections, rows and mock-up internals use normal flow, flex and grid. Adding a view or a longer
  caption must never require repositioning.
- `absolute` is allowed only for genuine overlays (badges, playheads, popovers anchored to a
  point) and never with fractional pixel offsets.
- Mock-ups have an explicit outer size from tokens or a size prop, so the screenshot is stable.

## Options

When proposing alternatives, draw them on one page, side by side, labelled `A`, `B`, `C`, each
with a one-line trade-off note in the margin, and let the user pick. Delete the losers after the
choice; do not keep dead options in the system.
