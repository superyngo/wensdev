# Operations

What each edit does to tags and nodes, and the invariant it keeps. All of them are local: they
touch one resource or one node, then refresh the ancestor chain ([performance.md](performance.md)).

## Two families

Edits come in two families, and an interface keeps them apart:

- **Resource edits** change which tags one resource carries. They match what people do with files:
  move a file, copy it, link it into a second folder, take it out.
- **Tag edits** change a node, and with it every resource below. They match what people do with
  folders: create, rename, move, link, merge, delete.

The match is with the mental model only. Nothing here mirrors a disk; a resource still has no
location (`pool.one-pool`).

In the tree both families take file-manager gestures ([§Gestures and
names](#gestures-and-names-guidance)). The keyword view offers resource edits only, as adding or
removing a tag (a keyword or a compound tag) on the selected resources; it has no source node, so
it has no move. Every tag entered is checked first (`path.valid`).

## Resource edits

| Operation | Semantics | Rule |
|---|---|---|
| Move | Replace the tag of the source node with the destination's; every other tag stays. Out of the untagged class it is a Link, since the first tag takes the resource out | `op.move-copy` |
| Link | Add a tag; the others stay. The same resource is now in one more place | `op.move-copy` |
| Copy | Create a new resource with the same content and only the destination tag | `op.fork` |
| Remove tag (remove from folder) | Remove that one tag. The last tag removed sends the resource to the untagged class | `pool.untagged-inbox` |
| Move or remove in subtree mode | Act on every tag the resource has inside the viewed subtree | `view.subtree-mode` |
| Delete source | Remove the resource from the pool, with all its tags, into a trash when offered | `op.delete-source` |
| Restore | Bring a deleted resource back onto the nodes it had that still exist | `op.delete-source` |

## Tag edits

| Operation | Semantics | Rule |
|---|---|---|
| Create tag | Create a node, optionally with a description and no member | `pool.empty-tags`, `agent.descriptions` |
| Describe tag | Set or change a node's description | `agent.descriptions` |
| Rename tag | Change one node's segment. Every resource below follows | `op.node-ids` |
| Move folder | Reparent a node. The target may be the root, which makes the node a first segment. A child of the target with the same exact name absorbs it | `op.folder-merge` |
| Link folder | Give every member of a subtree the tag at the same relative path under another node; the source stays | `op.folder-copy` |
| Merge | Fold one node into another: members, then children, recursively merging names. Refused into itself, into its own descendant, and for the root or the untagged class | `op.folder-merge` |
| Delete tag | Remove a node and its subtree. Members lose those tags, never their place in the pool | `op.delete-tag` |
| Clean up empty tags | Remove nodes whose subtree set is empty | `op.cleanup-empty` |

Rule IDs keep their 1.x names (`op.move-copy`, `op.fork`, `op.folder-copy`) so that earlier audit
reports still resolve; the operations they govern are now called Link, Copy and Link folder.

## Rules

### `op.move-copy` (MUST)

Move and Link are two distinct operations. A move takes a resource from one node to another: it
replaces the tag of the node it came from and keeps every other tag, so a move always carries its
source node. A Link adds a tag and removes none. Moving out of the untagged class is a Link, since
the first tag takes the resource out (`pool.untagged-inbox`). The rule fixes what each operation
does to tags; which gesture or command triggers it is guidance ([§Gestures and
names](#gestures-and-names-guidance)).

### `op.fork` (CONSIDER)

An implementation may offer Copy: a new resource with a new ID, a copy of the content, title and
description, and only the destination tag, as copying a file makes a second file. It suits content
that will diverge from the original, such as a note used as a template. The clone carries one tag
because it exists for its new context; copying every tag would list it beside the original
everywhere. Offer it only for resources whose ID is assigned at creation. When identity comes from
content (a normalized URL or a content hash, `pool.identity`), the clone is a duplicate the next
duplicate check merges back, so the command is not offered. A selection that mixes both kinds is
refused whole, naming the resources that cannot be copied. The clone may record the resource it
came from (`copied_from`). Deleting the clone (`op.delete-source`) undoes it.

### `op.delete-tag` (SHOULD)

Deleting a tag removes the node and its whole subtree. Each member loses those tags and keeps its
others; a member left with none goes to the untagged class (`pool.untagged-inbox`). No resource
leaves the pool this way: that is `op.delete-source` alone. The root and the untagged class cannot
be deleted. There is no direct inverse, so before it runs, show how many nodes and resources it
touches and how many will land in the untagged class.

### `op.delete-source` (CONSIDER)

An implementation may offer deleting the resource itself. Make it a distinct command, never the
result of removing tags (that path ends in the untagged class, `pool.untagged-inbox`). It also
resolves duplicates (`pool.identity`): add the tags of the resource to remove to the one kept,
then delete the other.

When offered, make deletion recoverable. The resource goes to a trash, out of every view and query,
and keeps the list of nodes it had. Restore reattaches the nodes that still exist, following
renames, moves and merges. A tag whose node was deleted since (`op.delete-tag`, `op.cleanup-empty`)
is dropped, and a resource left with none goes to the untagged class. A node whose only members are
in the trash counts as empty.

### `op.node-ids` (MUST)

Resources refer to node IDs, never to path strings. Renaming a node changes one segment, and every
resource below follows without being touched, so a rename costs the same for 2 members or 2,000.
Paths are computed for display and exchange only (`agent.path-strings`).

### `op.folder-merge` (MUST)

Moving or renaming a node onto a name that already exists, spelled exactly the same, among the
target's children merges the two. Members join the surviving node, and children move over with the
same rule, recursively. Renaming a case variant to the existing spelling (`Rust` to `rust`) is how
variants merge. Moving a folder up onto its own ancestor's name (`x/x` to the top level, where `x`
exists) is a legal merge. Moving a node under itself is refused. The reserved untagged class can be
neither moved, renamed, merged, nor used as a target.

### `op.folder-copy` (CONSIDER)

An implementation may offer Link folder. Every member of every node in the subtree gains the tag at
the same relative path under the target, and keeps its own tags. Empty nodes and descriptions come
along, so the link has the source's shape. No resource is duplicated: the link is a second place
for the same resources; copying a folder's resources as new resources is not offered. A node that
already exists at a target path, spelled exactly the same, merges as in `op.folder-merge`. Linking
a node into itself or its own subtree is refused, as is linking the root or the untagged class, or
linking into the untagged class. Linked onto its own parent, a node meets itself and nothing
changes. Deleting the link (`op.delete-tag`) undoes it only when nothing merged.

### `op.cleanup-empty` (CONSIDER)

An implementation may offer removing every node with no member anywhere below it. It removes
children before parents, so a branch that becomes empty goes in one pass. Empty nodes are legal
(`pool.empty-tags`), so this is a command someone runs, never a side effect of another edit.

### `op.alias` (CONSIDER)

A renamed or merged node may keep its old path as an alias, so saved queries, links and agent
notes that name the old path still resolve.

## Gestures and names (guidance)

The operation names in this file and the gestures below are a starting point for an interface, not
rules, and an audit does not grade them. What it grades is what each operation does to tags.

- **Names:** the file-manager words keep their file meaning. "Copy" makes a new resource, as
  copying a file makes a second file. "Link" puts the same resource in one more place, as a hard
  link does; the menu entry reads "Link here", the folder form "Link folder". Avoid "Copy Link":
  in a bookmark manager, and in a browser, it means copying the URL to the clipboard.
- **Drag:** a plain drag moves; a Shift-drag links, with a link badge on the cursor while dragging.
  Users meet folders first, and in a file manager a plain drag moves. Zotero chose the other
  default ([prior-art](prior-art.md#lessons)). On Windows and GNOME, Shift-drag forces a move; the
  surprise is harmless here, because a plain drag already moves and a Link is cheap to undo.
- **Copy:** a menu entry, command or agent call, never a drag. It is not offered for every resource
  (`op.fork`), and a gesture that worked only for some would surprise.
- **Cut, Copy, Paste:** Cut remembers the source node, so Paste after Cut is a move. After Copy,
  "Paste as Link" adds a tag; a plain Paste makes new resources (Copy), only for resources that
  can be copied (`op.fork`). A resource cut from a keyword-view result list has no source node and
  nothing to replace; offer Paste as Link there.
- **Keyword list:** a click includes a keyword, Alt/Option-click excludes it, and a click on a
  keyword already in the query removes it; on touch, a long press offers include or exclude.
  Depth sections (`view.keyword-tiers`) get headings, with color at most as an extra cue, and
  their colors differ from the include and exclude marks.
- **Subtree mode:** an indirect entry looks different from a direct one, and an edit that touches
  more than one of its tags says how many first (`view.subtree-mode`).

## Invariants

After every operation:

- every live resource has at least one node; the untagged node never sits beside another tag;
- no resource sits on a node that is no longer in the trie;
- every node's subtree set equals its direct set ∪ its children's subtree sets;
- every keyword set equals the union of the subtree sets of the nodes carrying it;
- a deleted resource has no node.

`Pool.verify` in the reference core recomputes all of this from scratch, and the self-test runs it
after each random operation. An implementation's tests are strongest with an equivalent check.
Two operations add a check of their own, covered by the hand-written cases: deleting a tag leaves
the set of live resources unchanged, and a Copy starts on exactly one node, its destination.
Every tag a resource gains passes `path.valid` first.
