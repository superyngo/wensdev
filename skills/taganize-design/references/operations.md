# Operations

What each edit does to tags and nodes, and the invariant it keeps. All of them are local: they
touch one resource or one node (a keyword rename, every node of the name), then refresh the ancestor chain ([performance.md](performance.md)).

## Two families

Edits come in two families, and an interface keeps them apart:

- **Resource edits** change which tags one resource carries. They match what people do with files:
  move a file, copy it, link it into a second folder, take it out.
- **Tag edits** change a node, and with it every resource below. They match what people do with
  folders: create, rename, move, link, merge, delete. A keyword rename changes every node of one name
  (`op.rename-keyword`).

The match is with the mental model only. Nothing here mirrors a disk; a resource still has no
location (`pool.one-pool`).

In the tree both families take file-manager gestures ([interface](interface.md#gestures-and-names)). The keyword list offers adding
or removing a tag of either kind on the selected resources, and what `op.node-rows-only` allows on a row. A move needs a source
node, which is the place: with no place selected there is no move and no Remove by key, whatever
keywords are on; filters never change which tag an edit acts on. Every tag entered is checked first (`path.valid`). A selection may mix nodes and
resources (`op.mixed-selection`), and every edit can be undone when the interface offers undo
(`op.undo`).

## Resource edits

| Operation | Semantics | Rule |
|---|---|---|
| Move | Replace the tag of the source node with the destination's; every other tag stays. For a resource at no place it is a Link | `op.move-copy` |
| Link | Add a tag; the others stay. The same resource is now in one more place | `op.move-copy` |
| Copy | Create a new resource with the same content and only the destination tag | `op.fork` |
| Remove tag (remove from folder) | Remove that one tag. The last tag removed sends the resource to the untagged class | `pool.untagged-inbox` |
| Move or remove in subtree mode | Act on every tag the resource has inside the viewed subtree | `view.subtree-mode` |
| Delete source | Remove the resource from the pool, with all its tags, into a trash when offered | `op.delete-source` |
| Restore | Bring a deleted resource back onto the nodes it had that still exist | `op.delete-source` |

## Tag edits

| Operation | Semantics | Rule |
|---|---|---|
| Create tag | Create a folder tag or a plain tag, optionally with a description and no member | `pool.empty-tags`, `agent.descriptions` |
| Describe tag | Set or change a node's description | `agent.descriptions` |
| Rename tag | Change one node's segment. Every resource below follows | `op.node-ids` |
| Rename keyword | Rename every folder tag with that name and the plain tag, in one edit | `op.rename-keyword` |
| Convert | Turn a plain tag into a path tag on every resource that has it, or the reverse | `op.convert` |
| Move folder | Reparent a node. The target may be the root, which makes the node a first segment. A child of the target with the same exact name absorbs it | `op.folder-merge` |
| Link folder | Give every member of a subtree the tag at the same relative path under another node; the source stays | `op.folder-copy` |
| Merge | Fold one node into another: members, then children, recursively merging names. Refused into itself, into its own descendant, and for the root or the untagged class | `op.folder-merge` |
| Delete tag | Remove a node and its subtree. Members lose those tags, never their place in the pool | `op.delete-tag` |
| Clean up empty tags | Remove nodes whose subtree set is empty, whatever filter is on | `op.cleanup-empty` |

Rule IDs keep their 1.x names (`op.move-copy`, `op.fork`, `op.folder-copy`) so that earlier audit
reports still resolve; the operations they govern are now called Link, Copy and Link folder.

## Rules

### `op.move-copy` (MUST)

Move and Link are two distinct operations. A move takes a resource from one node to another: it
replaces the tag of the node it came from and keeps every other tag, so a move always carries its
source node. A Link adds a tag and removes none.

Both ends of a move are places. A plain tag is no place, so a move never touches the plain tags of a
resource, and a resource that is at no place has nothing to replace: putting it on a node is a Link.
From the untagged class, the first tag takes the resource out (`pool.untagged-inbox`); an unplaced
resource with plain tags keeps them. The rule fixes what each operation
does to tags; which gesture or command triggers it is guidance ([interface](interface.md#gestures-and-names)).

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

Deleting a folder tag removes the node and its whole subtree; deleting a plain tag removes that tag
alone, never a folder tag of the same name. Each member loses those tags and keeps its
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
Paths are computed for display and exchange only (`agent.path-strings`). A backend that can only
store tag strings does not lift this: the client's own model keeps node IDs, and the strings are an
exchange form whose edits need a plan ([hosted-backends](hosted-backends.md)).

### `op.folder-merge` (MUST)

Moving or renaming a node onto a name that already exists, spelled exactly the same, among the
target's children merges the two. Members join the surviving node, and children move over with the
same rule, recursively. Renaming a case variant to the existing spelling (`Rust` to `rust`) is how
variants merge. Moving a folder up onto its own ancestor's name (`/x/x` to the top level, where `/x`
exists) is a legal merge. Moving a node under itself is refused. The reserved untagged class can be
neither moved, renamed, merged, nor used as a target. A plain tag is never moved, linked or merged
into the tree, nor a folder tag into it: that is `op.convert`. Two plain tags may merge.

### `op.folder-copy` (CONSIDER)

An implementation may offer Link folder. Every member of every node in the subtree gains the tag at
the same relative path under the target, and keeps its own tags. Empty nodes and descriptions come
along, so the link has the source's shape. No resource is duplicated: the link is a second place
for the same resources; copying a folder's resources as new resources is not offered. A node that
already exists at a target path, spelled exactly the same, merges as in `op.folder-merge`. Linking
a node into itself or its own subtree is refused, as is linking the root or the untagged class, or
linking into the untagged class. Linked onto its own parent, a node meets itself and nothing
changes. Deleting the link (`op.delete-tag`) undoes it only when nothing merged.

### `op.node-link` (SHOULD)

A link gesture or command applied to a node (a modifier-drag, Paste as tag, "Link to…") means
Link folder (`op.folder-copy`): the subtree gains a second place with its shape. When Link folder
is not offered, the gesture is refused on nodes. It never falls back to adding the target's tag to
the members: that loses the child nodes, empty nodes and descriptions, and gives every member one
flat tag nobody asked for. Adding a tag to the members stays available as an explicit resource
edit on a selection of them.

### `op.rename-keyword` (SHOULD)

A name used at many places can be corrected in one edit. Renaming a keyword renames every folder tag
with that name and the plain tag, in the whole pool, whatever filter is on. Renaming a node in the
tree stays the other operation: it touches that node only (`op.node-ids`).

- The result equals replacing the name in every tag that has it, so the order does not matter. Names
  that meet merge, as in `op.folder-merge`. It is one edit and one undo step (`op.undo`).
- Names match as in a query (`query.case-fold`): with case ignored, `Rust` and `rust` both get the
  new spelling.
- **Homonyms change together.** With `/dev/tools` and `/home/tools`, both are renamed. So before it
  runs, show how many tags and resources it touches, and list the tags, the plain one included. When only one was meant,
  rename that one in the tree.
- The new name is one name, checked by `path.valid`. A path is refused here: that is `op.convert`.

`Pool.keyword_tags` gives the list, `Pool.rename_keyword` does the edit.

### `op.convert` (CONSIDER)

An implementation may offer turning one kind of tag into the other:

- **Plain to path**: every resource with the plain tag gets the path tag in its place (`python` to
  `/lang/python`). This is how a flat attribute gains a place later.
- **Folder to plain**: every resource tagged at that node gets the plain tag of its last segment.
  Its ancestors' keywords go with the path, so say that before it runs. A folder tag with children is
  refused: they would have no parent.

An existing target absorbs the converted tag. The description comes along. A folder tag with the
same name elsewhere is not touched.

### `op.node-rows-only` (SHOULD)

A tag edit acts on rows that each stand for exactly one node. A pivot row merges every place a
keyword occurs, and a saved query stands for none (`view.derived`, `view.saved-query`), so rename,
move, link, merge and delete tag are not offered there, and no node is dropped there. A resource
dropped on one is refused too: there is no one tag to add.

A keyword row stands for a name, so it takes the one edit that is about a name: `op.rename-keyword`.
Where the plain tag exists, the row may also delete, describe or convert it. Those act on the plain
tag alone, and the entry says so, since the same name in the tree stays. Moving, linking, merging and
deleting folder tags are not offered on it, and no node is dropped there. A resource dropped on it
gets the plain tag. When only folder tags carry the name, the row offers those places to choose from,
and never picks one or creates a plain tag by itself.

This holds for every way in: menu, key, drag and agent call.
Such an edit never falls back to a node shown elsewhere, such as the current node or the one in the
detail panel: the person pointed at another row, and a tag they were not looking at would change.
To edit, open one of the nodes the row links to. Editing a saved query itself (its name, its filters)
is not a tag edit.

### `op.undo` (CONSIDER)

An implementation may offer undo. When offered:

- Every tag edit can be undone: those with a direct inverse (move, adding or removing a tag,
  rename, move folder without a merge) and the others too, from a snapshot taken before the edit
  of what it touches: the tag sets of the resources involved, and the nodes with their
  descriptions. Merge, delete tag, Link folder, a keyword rename and a conversion are undone this way.
- One gesture is one step, however many objects it acts on: a drag of ten resources, a
  mixed-selection batch (`op.mixed-selection`), a Link folder, a keyword rename.
- A step whose resources or nodes changed since, outside the undo history (another window, a
  sync, an agent), is refused with the reason, never applied over the newer change.
- Delete source is undone by restoring from the trash (`op.delete-source`). Whatever the undo
  does not cover is listed, and those edits confirm first with counts, as without undo
  (`op.delete-tag`, [agent-layer](agent-layer.md)).

`Pool.do` and `Pool.undo` in the reference core snapshot the whole pool; an implementation
snapshots only what the edit touches.

### `op.mixed-selection` (CONSIDER)

An implementation may let one selection hold both node rows and resources. When offered, each
item takes its own meaning of the operation:

| Operation | On a node | On a resource |
|---|---|---|
| Move to a node | Move folder (`op.folder-merge`) | Move from the viewed node (`op.move-copy`, `view.subtree-mode`) |
| Link or add tag | Link folder (`op.node-link`) | Add the target's tag |
| Remove | Delete tag (`op.delete-tag`) | Remove the tag of the viewed node |

The batch runs as one edit and one undo step (`op.undo`). Every item is resolved against the state
before the batch. A resource tag that lies inside a selected node's subtree is left to the node's
operation, and a resource with nothing else to act on is skipped and named in the result, so no
tag is acted on twice. If any item is refused (a cycle, a node selected inside another selected
node, a reserved node, a resource the view does not list), the whole batch is refused, naming the
item; nothing changes. Copy (`op.fork`) is not a mixed operation: a node has no Copy.
With no place picked, resources can only be linked: there is no tag of the viewed node to move or remove.

### `op.cleanup-empty` (CONSIDER)

An implementation may offer removing every node with no member anywhere below it, plain tags
included. Members are
counted in the whole pool: a filter that hides them does not make a node empty. It removes
children before parents, so a branch that becomes empty goes in one pass. Empty nodes are legal
(`pool.empty-tags`), so this is a command someone runs, never a side effect of another edit.

### `op.alias` (CONSIDER)

A renamed or merged node may keep its old path as an alias, so saved queries, links and agent
notes that name the old path still resolve. An alias answers a path, not a keyword: a saved query
with the bare old name still goes stale and is marked (`view.saved-query`).

## Gestures and names (guidance)

Moved to [interface.md](interface.md#gestures-and-names), with the node view, drop targets,
menus, undo and the word for each operation. None of it is graded.

## Invariants

After every operation:

- every live resource has at least one node; the untagged node never sits beside another tag;
- a plain tag has no children, and no path tag passes through one;
- no resource sits on a node that is no longer in the trie;
- every node's subtree set equals its direct set ∪ its children's subtree sets;
- every keyword set equals the union of the subtree sets of the nodes carrying it;
- a deleted resource has no node;
- an undo leaves the pool exactly as it was before the step (`op.undo`), and a refused edit or
  batch leaves it exactly as it was before the edit.

`Pool.verify` in the reference core recomputes all of this from scratch, and the self-test runs it
after each random operation. An implementation's tests are strongest with an equivalent check.
Undo and mixed selections are checked the same way: the random edits run as undo steps, some of
them batches, with undos interleaved. A keyword rename and a conversion are compared with the replacement of the string in every tag. Two
operations add a check of their own, covered by the hand-written cases: deleting a tag leaves
the set of live resources unchanged, and a Copy starts on exactly one node, its destination.
Every tag a resource gains passes `path.valid` first.
