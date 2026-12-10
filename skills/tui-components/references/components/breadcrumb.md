# Breadcrumb

The path from a root to the current node on one row, `src › widgets › menu.rs`. Every segment
but the last is a link to that ancestor. Web terms covered: Breadcrumb, Path bar, Location bar.

**Build or buy:** self-write: a pure layout over the segment labels, then one `Span` per
segment. No crate covers the narrow-width folding.

## State

The breadcrumb has no state of its own. It is derived from the focused node of the tree or
list it describes (`ui.single-source`):

```rust
pub fn path(roots: &[TreeNode<String>], id: &str) -> Vec<String>; // ids, root first

pub enum Seg {
    Crumb(usize),       // segment at this depth
    More(Vec<usize>),   // the folded depths behind one `…`
}

/// (segment, x offset, width), separated by " › "; the last entry is the current node.
pub fn layout(labels: &[&str], width: u16) -> Vec<(Seg, u16, u16)>;
```

- Clicking a link moves the *source's* focus (the tree's focused node) to that ancestor; the
  breadcrumb follows on the next frame.

## Geometry

```text
src › widgets › 表單 forms › 日期選擇器 date_picker.rs     fits
src › … › 表單 forms › 日期選擇器 date_picker.rs           first + … + as many trailing as fit
… › 日期選擇器 date_picker.rs                              still too wide: only the current node
… › 日期選                                                 current node cut to fit
```

- Separator ` › ` (3 columns), drawn `muted`. Widths are display widths (C7).
- Folding order: keep the first and the last segment, fold the middle into one `…`; give back
  trailing segments from the end while they fit. When even `first › … › last` is too wide,
  fold everything but the current node; when that is too wide, cut the current node.
- At least one segment is folded whenever `…` shows; `…` never stands for zero segments.

## Render

| Part | Style |
|---|---|
| Link (ancestor) | `accent`; hover adds `hover` |
| `…` | `accent` (it is a control) |
| Current node | panel, bold; not a link |
| ` › ` | `muted` |

## Input

| Event | Effect |
|---|---|
| Click a link | Focus that ancestor in the source |
| `⌫` (Backspace) | Up one level; nothing at a root |
| Click `…` | Dropdown of the folded segments, outermost first; second click closes (`ui.toggle-close`) |
| Pick in the dropdown (`↵` or click) | Focus that ancestor |

- Every click has a keyboard path (C5): `⌫` repeated reaches any ancestor, including the
  folded ones. The dropdown follows [menu-dropdown](menu-dropdown.md).
- Hint ([key-hint-bar](key-hint-bar.md)): `⌫ up` only when the current node has a parent.

## Edge cases

- The source loses its focus (node deleted): the breadcrumb shows the source's new focus; it
  never keeps a stale path.
- A single segment wider than the row: cut, no `…`.
- Width 0 or no focus: nothing drawn, no segment in the hit map.

## Acceptance

- [ ] Layout: everything when it fits; first + `…` + trailing when not; `… › current` when
      tighter; the current node cut when tighter still; CJK counted as two columns.
- [ ] The row shows the source's focused node; every ancestor is a link, the current node is
      not, and the row follows when the source's focus changes.
- [ ] Clicking a link focuses that ancestor in the source, kept in its view.
- [ ] `⌫` goes up one level and does nothing at a root; its hint shows only when it can act.
- [ ] Clicking `…` opens a dropdown of exactly the folded segments; a second click closes it;
      picking one focuses it.
- [ ] Very narrow: the current node stays, and the dropdown lists every ancestor.

Lab ([wens-tui-lab](https://github.com/superyngo/wens-tui-lab)): `src/breadcrumb.rs` (`path`,
`labels`, `layout`, `Seg`, `SEP`, `MORE`), the gallery breadcrumb page (`src/gallery.rs`
`render_crumbs`, `crumb_path`, `crumb_go`, `open_crumb_menu`, `GTarget::Crumb` / `CrumbMore` /
`CrumbBar`, `GAction::Crumb`), toggle-close in `src/app.rs` `overlay_mouse`, hint in
`src/hints.rs` `gallery_hints`. Tests in `src/tests.rs`:
`breadcrumb_layout_folds_the_middle_then_cuts_the_current`,
`breadcrumb_shows_the_tree_focus_with_links_to_ancestors`,
`clicking_a_segment_focuses_that_ancestor`, `backspace_goes_up_and_stops_at_a_root`,
`folded_middle_opens_a_menu_of_hidden_segments`, `very_narrow_breadcrumb_keeps_the_current_node`;
`scripts/pty/s8.json`.

## Reference

Source of the path in the lab: [toggle-tree](toggle-tree.md). Dropdown:
[menu-dropdown](menu-dropdown.md).
