# Views

Every view is computed from the trie ([model.md](model.md)); none stores its own copy of the
classification.

## Rules

### `view.primary` (MUST)

One view, not two to switch between. The tag tree and the keyword list are two filters on one
resource list, both computed from the trie:

- **Tree**: the path tags as folders, with a distinct member count per node. A plain tag is never in
  it (`path.kind`). People browse it like a file manager (`op.move-copy`). Picking a node sets the
  **place**. The place can be cleared; the root is no place.
- **Keyword list**: every keyword with its count. `/a/b` and `/b/a` both contribute the keywords `a`
  and `b`, and the plain tag `c` contributes `c`. The list shows names only, never paths. Picking a keyword includes or
  excludes it, picking one already in the filter takes it out (gestures:
  [interface](interface.md#gestures-and-names)).
- **They stack.** The list holds what matches the place AND the keywords AND any other filter
  offered, such as a text search. Setting or clearing one never clears another, and every filter in
  force is visible.
- **No place, no place filter.** With no place picked, the list holds everything the other filters
  match: resources at any depth, with plain tags only, and untagged ones. The subtree switch
  (`view.subtree-mode`) changes nothing there.

On a small screen the parts may open one at a time (a level per screen, the keywords in a sheet), as
long as the filters stay in force together. An inbox, a health page or a pivot may be a place of its own.
What a search box takes, query text ([query.md](query.md)) or plain text, is the implementation's
choice; in both cases it shows the keywords in force.
Ordering the list by depth (`view.keyword-tiers`) and highlighting related keywords while a filter
is on (`view.keyword-related`) are optional.

### `view.leaf-placement` (MUST)

By default the tree lists a resource only at the nodes it is tagged at, never again at their
ancestors. A resource tagged `/a/b/c` appears inside `/a/b/c`; `/a` and `/a/b` include it in their
counts only. A resource that also keeps a redundant `/a` tag is listed at `/a` too, because it is
tagged there; dropping such tags on import avoids that (`path.ancestors-implied`). In this mode an
entry listed at a node carries that node's tag, so removing or moving it there is unambiguous.
Listing every subtree member is an optional second mode with its own edit rule
(`view.subtree-mode`). The rule is about a place; with none picked, nothing is held back
(`view.primary`).

### `view.child-rows` (CONSIDER)

An implementation may list child nodes inside a node's list, as a folder lists its subfolders.
When it does, the node view in direct mode lists the child node rows first, then the members. A
child row opens the child; it is not a member, takes no member count, and its edits are tag edits
(`op.mixed-selection` when selected with resources). Without child rows, the tree beside the list
is the only way down, and the list reads as a folder with its subfolders missing. With no place
picked, the rows of the first segments may come first in the same way. `Pool.node_view`
returns both parts. It is the one interface rule graded here because it fixes what the view lists,
not how it looks ([interface](interface.md)).

### `view.subtree-mode` (CONSIDER)

An implementation may offer a switch on the tree that lists, at a node, every member of its subtree
instead of its direct members. When offered:

- The switch state is visible, and the default stays direct members (`view.leaf-placement`).
- It acts at a place only. With none picked, the list is the same in both modes.
- Only the person changes the switch. When a filter matches more below the place than direct mode
  lists, the list says how many and offers to list them; without that, matches below read as no
  result.
- Each resource is listed once, however many tags it has below the node: the list is the node's
  subtree set, the same set its count measures (`view.distinct-counts`).
- Members not tagged at the node itself look different (dimmed, or marked with their path relative
  to the node), so a person sees which entries are direct.
- Edits act on every tag the resource has inside the viewed subtree: a move replaces all of them
  with the destination, a removal drops all of them, and the resource's other tags stay
  (`op.move-copy`, `pool.untagged-inbox`). When that is more than one tag, the edit shows the count
  first. A Link adds a tag and needs no source.

This is how Zotero resolved the same question once it listed subcollection items in a parent
([prior-art](prior-art.md#lessons)): without one rule for what an edit there touches, users could
not predict it.

### `view.keyword-tiers` (CONSIDER)

The keyword list may be split into sections by the shallowest segment position each keyword holds
in the tag trie: level 0 for plain tags, then first segments (the facet roots, `path.facet-roots`),
then second segments, and so on. A keyword found at several positions is listed once, in its shallowest
section; `tools` in `/dev/tools` and `/a/b/tools` sits with the second segments. A keyword that is a
plain tag and also a folder tag sits in level 0, with a mark that says it is in the tree too.
Sections come from every tag in the pool, empty tags included (`pool.empty-tags`), so a keyword keeps its place while
filters change; only the counts follow the current result. A section is told apart by more than
color (guidance: [interface](interface.md#gestures-and-names)).

### `view.keyword-related` (CONSIDER)

While a filter is on, the list may show how each keyword relates to the result, in four levels:

| Level | Keyword |
|---|---|
| Selected | In the query, as include or as exclude, each with its own mark |
| Related | Shares a path tag with any included keyword, on a resource in the result |
| Normal | Occurs in the result, on other tags only |
| Dimmed | Count 0 in the result: including it empties the result |

A dimmed keyword stays clickable, since excluding it can still matter, and every keyword keeps its
count, so the levels read without brightness. Related needs an included keyword; with excludes or
rooted and fragment terms only, keywords are normal or dimmed. Excluded keywords relate nothing, and a
rooted or fragment term selects no keyword (keyword alternatives beside it, joined by `|`, do). A plain
tag has no path, so it relates nothing and is never related. With `/lang/python` and `/project/web` on one
resource, including `python` makes `lang` related and leaves `web` normal: it still narrows the
result, but on another path.

### `view.distinct-counts` (MUST)

A node's count is the size of its subtree member set. A resource tagged both `/a/b/c` and `/a/b/d`
counts once under `/a/b`. Summing the children's counts overcounts every node whose children share
members. On real collections that is a large share of the internal nodes, so summing is wrong
everywhere, not only at the edges.

### `view.filtered-tree` (SHOULD)

The tree limited to a filter's result: intersect each node's subtree set with the result, prune
nodes with no hit, and show the recomputed counts. This is how a keyword filter reads as folders.
The result here leaves out the place itself, so the tree still shows where else to go. The selected
place and its ancestors stay, with 0, when nothing in them matches. Keyword counts are within the
whole result, place included.

### `view.derived` (CONSIDER)

| View | What it shows | Built from |
|---|---|---|
| Pivot | Every path containing keyword `k`, re-rooted at `k`: its merged descendants, plus the contexts `k` sits in; the plain tag `k` is a context without a path. A folder linked to three places reads as one | Nodes carrying `k` |
| Facets | For the current result, the co-occurring tags of both kinds and their counts, for step-by-step narrowing | Node sets ∩ result |
| Saved query | A named filter with its live count (`view.saved-query`) | A query |
| Crosstab | Two facet roots as rows and columns (topic × status) | Node sets pairwise |
| Timeline | The result ordered by added or last-used date | Resource fields |

A pivot row and a saved query are not nodes, so neither takes a tag edit (`op.node-rows-only`). The
contexts a pivot lists are nodes: each one in the tree links to its place.

### `view.saved-query` (CONSIDER)

An implementation may let people name the filters in force and keep them. When offered:

- It stores every part that decides what matches: the place, the keywords, the text search and its
  mode, and the case switch when there is one (`query.case-fold`). It never stores the resources it matched.
  A filter from outside the tag model, such as a backend's collection, may be left out. Opening it
  replaces the stored parts and runs on the pool as it is now.
- A stored place means its whole subtree in the count, whatever the subtree switch says.
- Its count is live and covers the whole pool, whatever filter or node is on screen.
- A rename, move, merge or conversion does not rewrite it, and neither does a keyword rename
  (`op.rename-keyword`). A keyword can sit at many nodes, so an edit to one node cannot tell whether
  the query meant that one. A kept old path may still answer a rooted
  term (`op.alias`).
- A query with a term that names no keyword or node is marked, and the mark names the term; with
  OR, each alternative is checked. The count alone does not show it. Renaming `dev` takes a stale
  include to 0, but `tools -dev` then matches **more**, and a homonym keeps a stale include above
  0. An empty tag still names something, so it is not marked. A stored place that is gone is marked
  too, and matches nothing; it never falls back to the root.
- Saving under a name in use asks before it replaces. When undo is offered (`op.undo`), saving,
  renaming, updating and deleting a saved query are steps like any other; none changes a tag.

### `view.health` (SHOULD)

The maintenance view, for people and agents alike (`agent.small-calls`). It lists the checks
below. A check with its own rule cites that rule's ID; the others cite `view.health/<check>`.

| Check ID | Check | Why |
|---|---|---|
| `pool.untagged-inbox` | Untagged resources | The inbox to triage |
| `pool.unplaced` | Resources with plain tags only | In no place of the tree, so nobody meets them there |
| `view.health/both-kinds` | A name that is a plain tag and also a folder tag | Convert the plain one (`op.convert`), or keep both on purpose |
| `view.health/single-member` | Single-member leaf tags | Candidates to merge into a sibling or parent |
| `view.health/near-duplicate` | Near-duplicate segments (heuristic below) | Rename candidates (`query.case-fold` already matches case variants as one keyword) |
| `view.health/identical-members` | Tags with identical member sets, across facet roots too | Merge candidates (rule below) |
| `view.health/over-deep` | Leaf paths deeper than a limit | Depth that nobody browses |
| `path.facet-roots` | Facet-root keyword reused below the first segment | One keyword, one dimension |
| `pool.identity` | Duplicate identities | Same resource twice |
| `pool.empty-tags` | Empty tags | Allowed, listed so clean-up is a choice |

The checks cover tags of both kinds, except that depth and facet-root reuse exist for path tags only.

**Near-duplicate heuristic.** Two names are variants when they are equal after case folding,
removing spaces, `-` and `_`, and stripping one trailing `s` from names longer than 3 characters.
It is a candidate list, not a verdict: `news ~ new` is a false positive a person dismisses.

**Identical members.** Report every group of nodes with the same subtree member set. A node and its
own descendant with the same members are one chain, not a group: each chain is represented by its
deepest node, and a group is reported when it still has two or more nodes. Overlap that is
expected (a `/status` value that always goes with one `/type`) is kept and handled with exclusion
filters (`query.exclude`). A view may hide groups below a minimum size as a display filter, as long
as the full list stays one setting away.

Hash each member bitmap to find identical sets in one pass. The reserved untagged node is not a
tag and takes part in no check other than the inbox. `scripts/taganize.py audit` prints this view
for an export ([audit.md](audit.md)).
