# Operations

What each edit does to tags and nodes, and the invariant it keeps. All of them are local: they
touch one resource or one node, then refresh the ancestor chain ([performance.md](performance.md)).

## Table

| Operation | Semantics | Rule |
|---|---|---|
| Create tag | Create a node, optionally with a description and no member | `pool.empty-tags`, `agent.descriptions` |
| Describe tag | Set or change a node's description | `agent.descriptions` |
| Move | Replace the tag of the source node with the destination's; every other tag stays. Out of the untagged class it is a copy, since the first tag takes the resource out | `op.move-copy` |
| Copy | Add a tag; the others stay | `op.move-copy` |
| Copy (fork) | Create a new resource with the same content and only the destination tag | `op.fork` |
| Remove from folder | Remove that one tag. The last tag removed sends the resource to the untagged class | `pool.untagged-inbox` |
| Delete tag | Remove a node and its subtree. Members lose those tags, never their place in the pool | `op.delete-tag` |
| Delete source | Remove the resource from the pool, with all its tags, into a trash when offered | `op.delete-source` |
| Restore | Bring a deleted resource back onto the nodes it had that still exist | `op.delete-source` |
| Rename tag | Change one node's segment. Every resource below follows | `op.node-ids` |
| Move folder | Reparent a node. The target may be the root, which makes the node a first segment. A child of the target with the same exact name absorbs it | `op.folder-merge` |
| Copy folder | Give every member of a subtree the tag at the same relative path under another node; the source stays | `op.folder-copy` |
| Merge | Fold one node into another: members, then children, recursively merging names. Refused into itself, into its own descendant, and for the root or the untagged class | `op.folder-merge` |
| Clean up empty tags | Remove nodes whose subtree set is empty | `op.cleanup-empty` |

## Rules

### `op.move-copy` (MUST)

Move and copy are two distinct operations. A move takes a resource from one node to another: it
replaces the tag of the node it came from and keeps every other tag, so a move always carries its
source node. A copy adds a tag and removes none. Moving out of the untagged class is a copy, since
the first tag takes the resource out (`pool.untagged-inbox`). The rule fixes what each operation
does to tags; which gesture or command triggers it is guidance ([§Gestures and
names](#gestures-and-names-guidance)).

### `op.fork` (CONSIDER)

An implementation may offer Copy (fork): a new resource with a new ID, a copy of the content, title
and description, and only the destination tag. It suits content that will diverge from the
original, such as a note used as a template. The clone carries one tag because it exists for its
new context; copying every tag would list it beside the original everywhere. Offer it only for
resources whose ID is assigned at creation. When identity comes from content (a normalized URL or a
content hash, `pool.identity`), the clone is a duplicate the next duplicate check merges back, so
the command is not offered. A selection that mixes both kinds is refused whole, naming the
resources that cannot fork. The clone may record the resource it came from (`forked_from`).
Deleting the clone (`op.delete-source`) undoes it.

### `op.delete-tag` (SHOULD)

Deleting a tag removes the node and its whole subtree. Each member loses those tags and keeps its
others; a member left with none goes to the untagged class (`pool.untagged-inbox`). No resource
leaves the pool this way: that is `op.delete-source` alone. The root and the untagged class cannot
be deleted. There is no direct inverse, so before it runs, show how many nodes and resources it
touches and how many will land in the untagged class.

### `op.delete-source` (CONSIDER)

An implementation may offer deleting the resource itself. Make it a distinct command, never the
result of removing tags (that path ends in the untagged class, `pool.untagged-inbox`). It also
resolves duplicates (`pool.identity`): copy the tags of the resource to remove onto the one kept,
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

An implementation may offer copying a folder. Every member of every node in the subtree gains the
tag at the same relative path under the target, and keeps its own tags. Empty nodes and
descriptions come along, so the copy has the source's shape. No resource is duplicated: the copy is
a second place for the same resources. A node that already exists at a target path, spelled exactly
the same, merges as in `op.folder-merge`. Copying a node into itself or its own subtree is refused,
as is copying the root or the untagged class, or copying into the untagged class. Copied onto its
own parent, a node meets itself and nothing changes. Deleting the copy (`op.delete-tag`) undoes it
only when nothing merged.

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

- **Drag:** a plain drag moves; a drag with a modifier (Shift, or the platform's copy key) copies.
  Users meet folders first, and in a file manager a plain drag moves. Zotero chose the other
  default ([prior-art](prior-art.md#lessons)).
- **Cut, Copy, Paste:** Cut remembers the source node, so Paste after Cut is a move. Paste after
  Copy adds a tag. A resource cut from a flat result list has no source node and nothing to
  replace; offer Copy there.
- **Copy (fork):** a menu entry, command or agent call, never a drag. It is not offered for every
  resource (`op.fork`), and a gesture that worked only for some would surprise.
- **Names:** "Copy" for adding a tag and "Copy (fork)" for a new resource keeps the folder word on
  the cheap, reversible operation.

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
the set of live resources unchanged, and a fork starts on exactly one node, its destination.
