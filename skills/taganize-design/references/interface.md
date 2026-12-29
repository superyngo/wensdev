# Interface

How an interface presents the model to people. **Guidance, not rules**: an audit does not grade
this file. Six exceptions are graded rules because they fix what an edit does to the pool or
what a view lists, and they live with their family: `op.node-link`, `op.node-rows-only`,
`op.undo`, `op.mixed-selection` ([operations.md](operations.md)), `view.child-rows` and
`view.saved-query` ([views.md](views.md)).

## Three layers

The skill covers three layers, and the interface sits in the middle one:

1. **Semantic core** (graded): the pool, path tags, the trie, queries, what every edit does to
   tags, and the invariants ([model](model.md), [query](query.md), [operations](operations.md)).
2. **One human view with two filters, each with its own metaphor** (`view.primary`). The tree
   follows folders: open, create, rename, drag, delete. The keyword list follows query building:
   include, exclude, take out. It is a peer of the tree, not a flattened tree, and folder gestures
   do not apply there.
3. **Machine surfaces**: the index ([performance](performance.md)) and the agent calls
   ([agent-layer](agent-layer.md)).

## Folder parity, and where it breaks

People bring folder habits to the tree, so every tree gesture that can mean what it means in a
file manager should. [prior-art](prior-art.md#folder-parity) lists where the semantics match.
Three places break on purpose, and the interface makes the break visible instead of hiding it:

- **A resource is never "linked".** A resource gains a tag (**Add tag**); only a node is linked
  (**Link folder**, `op.node-link`). Putting the folder word on a resource suggests a second copy.
- **Three removals, three words.** **Remove** takes a tag off a resource, or deletes a tag with
  its subtree; no resource leaves the pool. **Delete** removes the resource itself (to the trash,
  `op.delete-source`). **Take out** drops a keyword from the filter; no tag
  changes.
- **Cursor movement is not Move.** Walking the tree or the list is **Browse**; **Move** always
  changes tags.

## Node view

What the tree lists inside a node:

- Child node rows first, then members (`view.child-rows`). A child row opens the child; it is
  not a member and is not counted as one.
- Indentation grows at every depth, never capped, so the shape of the tree stays readable.
- Picking a node row shows the node in the detail panel: its path, description and counts.
  Counts use the concept word ("12 bookmarks in this tag"), not the row word.
- A tag chip on a resource always opens its place. It never edits the keyword filter.
- One sort choice (newest, oldest, title) covers every list of resources: node view, subtree mode
  and query results. It is kept per device. Child rows stay first, by name.
- Names and titles sort with the locale's collation, not by code point.
- A new sort order keeps the cursor and the selection on the same objects, not on the same row
  numbers.
- Think twice about "last updated": in many stores a tag edit counts as an update, so tidying tags
  would reorder the list being tidied. For a manual order there is no rule
  ([prior-art](prior-art.md#folder-parity)).

## One view, stacked filters

- Three groups are enough for keywords: must have, any of, exclude. They read without brackets or a
  chain of and, or, not. Each group has its own look, told apart by more than color.
- With a plain-text box, picked keywords are chips in it, and typing offers the keywords that contain
  the text. No typed character then has a special meaning. The price: fragments and a second OR group
  can no longer be typed; agents keep the full grammar ([query](query.md)).
- "Clear filters" clears keywords and text. The place, the subtree switch and the sort stay.
- A filter whose panel is folded still shows somewhere, so no filter works out of sight.

## Saved queries and pivot rows

- Saved queries get a section of their own beside the tree and the keyword list.
- A pivot row or a saved query offers only what it can do (`op.node-rows-only`): open it, and for a
  saved query rename, update or delete it. The tag entries are absent and the tag keys do nothing.
- An empty pivot or saved query says what is empty: "No bookmarks match this query", not "This tag
  is empty".

## Places and drops

- The current node shows its ancestor trail as clickable crumbs; the root is the first crumb.
  Clicking a crumb opens that node.
- Every place on screen that stands for a node is a drop target: node rows, crumbs, the root.
  The current node is not one, since a drop there changes nothing.
- Every destination a menu offers ("Move to…", "Add tag…", "Link folder to…") is also reachable
  by drag, and the reverse.
- Create defaults to the current node as parent and says so ("New tag in `a/b`"); at the root it
  creates a first segment.

## Selection, menus and keys

- A selection may mix node rows and resources; each item takes its own meaning of the operation,
  as one undo step (`op.mixed-selection`).
- Every object (node, keyword, resource) has a context menu everywhere it appears. The
  menu lists what that spot allows for that object; an entry that does not apply is absent, not
  disabled. Buttons in the detail panel mirror the same entries and their keys.
- In the node view, the plain Delete key is **Remove**, in direct and subtree mode alike.
  **Delete** (the resource) gets its own key, such as Cmd/Ctrl-Delete, and its menu entry names
  what goes: "Delete 3 bookmarks". macOS Finder uses Command-Delete for "move to the Trash"
  ([prior-art](prior-art.md#file-manager-conventions)).

## Undo and confirmation

- Every tag edit can be undone (`op.undo`). One gesture is one step: a drag of ten items, a
  mixed-selection batch, a Link folder.
- An undo that would overwrite a newer change (another window, a sync, an agent) is refused and
  says why.
- What cannot be undone is listed in the interface's help, and those edits confirm first, with
  counts (`op.delete-tag`).
- With undo in place, everyday edits (move, add tag, remove, rename) need no confirmation.
- Clean-up (`op.cleanup-empty`) acts on tags nobody is looking at, so it says how many tags go and
  how many of them have a description, even when undo covers it. It is one step.

## Words

One UI word per operation per locale, kept in the implementation's glossary; a word never names
two operations. A starting point:

| Concept | Model term | UI word | Avoid |
|---|---|---|---|
| A place in the trie | Node | Tag, or Folder where folder words help | Node (internal) |
| What a resource carries | Tag (path tag) | Tag, or Path tag beside "Tag" for nodes | — |
| A segment in the keyword list | Keyword | Keyword | Tag, when nodes are already called tags |
| A node directly below the current one | Child node | Child tag, Subfolder | — |
| A child node as a line in the list | Node row | Folder row | Item (that is a resource) |
| Add a tag to a resource | Link (`op.move-copy`) | Add tag; on a drop target "Add tag here" | Link, Copy Link |
| Give a subtree a second place | Link folder (`op.folder-copy`) | Link folder, Link to… | Copy folder |
| New resource from a resource | Copy (`op.fork`) | Copy, Duplicate | — |
| Take a tag off a resource; delete a tag | Remove tag; Delete tag | Remove | Delete |
| Remove the resource from the pool | Delete source | Delete, Move to Trash | Remove |
| Drop a term from the query | — | Take out | Remove, Delete |
| Move the cursor | — | Browse, select | Move |

The model terms stay as rule IDs and audit vocabulary. A data model that calls nodes "tags" and
the carried strings "path tags" is consistent with this table; keep one mapping and use it
everywhere.

## Gestures and names

Starting points for the gestures. They are suggestions; the rules fix what each operation does to
tags.

- **Names:** the file-manager words keep their file meaning. "Copy" makes a new resource, as
  copying a file makes a second file. Adding a tag puts the same resource in one more place, as a
  hard link does; the menu reads "Add tag here", the folder form "Link folder" (§Words). Avoid
  "Copy Link": in a bookmark manager, and in a browser, it means copying the URL to the
  clipboard.
- **Drag:** a plain drag moves; a Shift-drag adds the tag, with a badge on the cursor while
  dragging. Users meet folders first, and in a file manager a plain drag moves. Zotero chose the
  other default ([prior-art](prior-art.md#lessons)). On Windows and GNOME, Shift-drag forces a
  move; the surprise is harmless here, because a plain drag already moves and the edit can be
  undone (`op.undo`). A node dragged with the modifier is linked as a folder (`op.node-link`).
- **Copy:** a menu entry, command or agent call, never a drag. It is not offered for every resource
  (`op.fork`), and a gesture that worked only for some would surprise.
- **Cut, Copy, Paste:** Cut remembers the source node, so Paste after Cut is a move. After Copy,
  "Paste as tag" adds a tag; a plain Paste makes new resources (Copy), only for resources that
  can be copied (`op.fork`). A resource cut with no place selected has no source node and
  nothing to replace; offer Paste as tag there.
- **Keyword list:** a click includes a keyword, Alt/Option-click excludes it, and a click on a
  keyword already in the query takes it out; on touch, a long press offers include or exclude.
  Depth sections (`view.keyword-tiers`) get headings, with color at most as an extra cue, and
  their colors differ from the include and exclude marks.
- **Subtree mode:** an indirect entry looks different from a direct one, and an edit that touches
  more than one of its tags says how many first (`view.subtree-mode`).

## Field evidence

The guidance above, and the six graded rules it points to, come from building one bookmark
manager on this model (2026-12): one implementation and one owner, so treat it as a strong first
data point, not a survey. What it showed:

- People bring file-manager habits: most findings were a tree that behaved unlike folders (child
  rows missing from the node view, crumbs that could not be clicked or dropped on, a Create that
  ignored the current node).
- A link gesture on a node that fell back to adding the target tag to every member lost the
  source's shape (child tags, empty tags, descriptions); the user expected a folder link.
- One word on two operations confused: "Link" on resources and on nodes, and "Delete" for both
  taking a tag off and deleting the bookmark.
- Until undo existed, Link folder had to be confirmed every time. Snapshot undo then covered
  merge and delete tag too, one gesture per step, refused over a newer change; only deleting
  resources stayed outside it.
- Of the optional features, the owner took clean-up, the pivot and saved queries. Copy, aliases and
  the crosstab were turned down; facets and the timeline got no view of their own.
- The two views to switch between, which this skill required until 3.0.0, did not feel intuitive after about 12
  days of use: both filter the same bookmarks, but only one showed. One view replaced them on desktop
  and phone. It went live on 2026-12-29, so there is no long use behind it yet.
- In direct mode a search at the root listed nothing while matches sat below. The owner refused an
  automatic switch and took a line with a button.
- Generic layout lessons (resizable panes, truncation, clearing a selection) belong to the host
  UI, not to this model; see `wens-dev-principles`.
