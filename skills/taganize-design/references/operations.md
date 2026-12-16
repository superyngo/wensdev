# Operations

What each edit does to tags and nodes, and the invariant it keeps. All of them are local: they
touch one resource or one node, then refresh the ancestor chain ([performance.md](performance.md)).

## Table

| Operation | Semantics | Rule |
|---|---|---|
| Create tag | Create a node, optionally with a description and no member | `pool.empty-tags`, `agent.descriptions` |
| Describe tag | Set or change a node's description | `agent.descriptions` |
| Move | Replace one tag with another on a resource. The default drag in the tree. A drag out of the untagged class is a copy, since the first tag takes the resource out | `op.drag-moves` |
| Copy | Add a tag; the others stay. A drag with a modifier (Shift, or the platform's copy key) | `op.drag-moves` |
| Remove from folder | Remove that one tag. The last tag removed sends the resource to the untagged class | `pool.untagged-inbox` |
| Delete source | Remove the resource from the pool, with all its tags | `op.delete-source` |
| Rename tag | Change one node's segment. Every resource below follows | `op.node-ids` |
| Move folder | Reparent a node. The target may be the root, which makes the node a first segment. A child of the target with the same exact name absorbs it | `op.folder-merge` |
| Merge | Fold one node into another: members, then children, recursively merging names. Refused into itself, into its own descendant, and for the root or the untagged class | `op.folder-merge` |
| Clean up empty tags | Remove nodes whose subtree set is empty | `op.cleanup-empty` |

## Rules

### `op.drag-moves` (MUST)

Dragging a resource from one node to another in the tree is a move: it replaces the tag of the
node it was dragged from, and keeps every other tag. Copying, which adds a tag, uses a modifier.
Users meet folders first, and in a file manager a plain drag moves. Zotero chose the other default
([prior-art](prior-art.md#lessons)).

### `op.delete-source` (CONSIDER)

An implementation may offer deleting the resource itself. Make it a distinct command, never the
result of removing tags (that path ends in the untagged class, `pool.untagged-inbox`). It also
resolves duplicates (`pool.identity`): copy the tags of the resource to remove onto the one kept,
then delete the other.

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

### `op.cleanup-empty` (CONSIDER)

An implementation may offer removing every node with no member anywhere below it. It removes
children before parents, so a branch that becomes empty goes in one pass. Empty nodes are legal
(`pool.empty-tags`), so this is a command someone runs, never a side effect of another edit.

### `op.alias` (CONSIDER)

A renamed or merged node may keep its old path as an alias, so saved queries, links and agent
notes that name the old path still resolve.

## Invariants

After every operation:

- every live resource has at least one node; the untagged node never sits beside another tag;
- no resource sits on a node that is no longer in the trie;
- every node's subtree set equals its direct set ∪ its children's subtree sets;
- every keyword set equals the union of the subtree sets of the nodes carrying it;
- a deleted resource has no node.

`Pool.verify` in the reference core recomputes all of this from scratch, and the self-test runs it
after each random operation. An implementation's tests are strongest with an equivalent check.
