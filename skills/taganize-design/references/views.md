# Views

Every view is computed from the trie ([model.md](model.md)); none stores its own copy of the
classification.

## Rules

### `view.primary` (MUST)

Two primary views:

- **Tree**: the tag trie as folders, with a distinct member count per node. People browse it like a
  file manager (`op.drag-moves`).
- **Flat**: every keyword with its count, plus include and exclude filters over them
  ([query.md](query.md)). `a/b` and `b/a` both contribute the keywords `a` and `b`.

### `view.leaf-placement` (MUST)

The tree lists a resource only at the nodes it is tagged at, never again at their ancestors. A
resource tagged `a/b/c` appears inside `a/b/c`; `a` and `a/b` include it in their counts only. A
resource that also keeps a redundant `a` tag is listed at `a` too, because it is tagged there;
dropping such tags on import avoids that (`path.ancestors-implied`). Zotero's experience with
listing subcollection items in a parent shows why ([prior-art](prior-art.md#lessons)).

### `view.distinct-counts` (MUST)

A node's count is the size of its subtree member set. A resource tagged both `a/b/c` and `a/b/d`
counts once under `a/b`. Summing the children's counts overcounts every node whose children share
members. On real collections that is a large share of the internal nodes, so summing is wrong
everywhere, not only at the edges.

### `view.filtered-tree` (SHOULD)

The tree limited to a filter's result: intersect each node's subtree set with the result, prune
nodes with no hit, and show the recomputed counts. This is how a flat filter reads as folders.

### `view.derived` (CONSIDER)

| View | What it shows | Built from |
|---|---|---|
| Pivot | Every path containing keyword `k`, re-rooted at `k`: its merged descendants, plus the contexts `k` sits in. A folder copied to three places reads as one | Nodes carrying `k` |
| Facets | For the current result, the co-occurring tags and their counts, for step-by-step narrowing | Node sets ∩ result |
| Saved query | A named filter shown as a virtual folder | A query |
| Crosstab | Two facet roots as rows and columns (topic × status) | Node sets pairwise |
| Timeline | The result ordered by added or last-used date | Resource fields |

### `view.health` (SHOULD)

The maintenance view, for people and agents alike (`agent.small-calls`). It lists the checks
below. A check with its own rule cites that rule's ID; the others cite `view.health/<check>`.

| Check ID | Check | Why |
|---|---|---|
| `pool.untagged-inbox` | Untagged resources | The inbox to triage |
| `view.health/single-member` | Single-member leaf tags | Candidates to merge into a sibling or parent |
| `view.health/near-duplicate` | Near-duplicate segments (heuristic below) | Rename candidates (`query.case-fold` already matches case variants as one keyword) |
| `view.health/identical-members` | Tags with identical member sets, across facet roots too | Merge candidates (rule below) |
| `view.health/over-deep` | Leaf paths deeper than a limit | Depth that nobody browses |
| `path.facet-roots` | Facet-root keyword reused below the first segment | One keyword, one dimension |
| `pool.identity` | Duplicate identities | Same resource twice |
| `pool.empty-tags` | Empty tags | Allowed, listed so clean-up is a choice |

**Near-duplicate heuristic.** Two segments are variants when they are equal after case folding,
removing spaces, `-` and `_`, and stripping one trailing `s` from names longer than 3 characters.
It is a candidate list, not a verdict: `news ~ new` is a false positive a person dismisses.

**Identical members.** Report every group of nodes with the same subtree member set. A node and its
own descendant with the same members are one chain, not a group: each chain is represented by its
deepest node, and a group is reported when it still has two or more nodes. Overlap that is
expected (a `status/` value that always goes with one `type/`) is kept and handled with exclusion
filters (`query.exclude`). A view may hide groups below a minimum size as a display filter, as long
as the full list stays one setting away.

Hash each member bitmap to find identical sets in one pass. The reserved untagged node is not a
tag and takes part in no check other than the inbox. `scripts/taganize.py audit` prints this view
for an export ([audit.md](audit.md)).
