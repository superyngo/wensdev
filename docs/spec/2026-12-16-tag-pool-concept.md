# Tag pool: resources classified only by path tags, with tree and flat views
Status: Approved
Summary: Define a design concept in which resources sit in one pool and are classified only by hierarchical path tags, browsed through derived tree and flat views, and check it with a script-level proof of concept on about 9,900 real bookmarks before it becomes a skill.

## Goal

One way to organize a personal collection of resources (bookmarks first, then a personal
knowledge base, later files) that works as a shared information layer: a person browses it like
folders, and an agent queries and edits it through small tag operations. Folders force one place
per resource. Here a resource has no place. It carries tags, and every folder-like structure is
a view computed from those tags.

T36. Source: the owner's request and answers of 2026-12-16.

## Non-goals

- An implementation, app, storage format, or UI. This is a design concept, not a dev principle.
- The skill itself. It is extracted once this spec is approved ([§Next steps](#next-steps)).
- Changes to any existing collection. The proof of concept only reads its data.

## Terms

- **Resource**: one item in the pool (a bookmark, a note, a file), with a stable identity.
- **Pool**: the flat set of all resources. Classification lives only in tags.
- **Path tag**: a tag made of segments joined by `/` (`a`, `a/d`, `a/b/c`, `b/a/d`). A resource may
  carry any number of them, so it can appear at many places in the tree.
- **Segment**: one name between `/` delimiters.
- **Node**: one position in the tag tree (the path `a/b` is one node). Internally a node has an ID;
  the path string is only how people and agents write it.
- **Keyword**: a segment used in the flat view, regardless of where it sits in a path.
- **Untagged class**: the single class holding every resource with no tag.
- **Facet root**: a first segment used as a dimension (`topic/`, `type/`, `status/`, `source/`).

## Decisions

Owner, 2026-12-16.

| # | Decision |
|---|---|
| D1 | **Ancestors are implied.** A resource tagged `a/b/c` matches the filters `a` and `a/b`. The tree shows it only at `a/b/c`, and counts roll up to the ancestors |
| D2 | **The flat view splits paths into keywords** (`a/b` and `b/a` both give `a`, `b`). Path-aware terms are an extra: rooted `a/b` and fragment `*/x/y` |
| D3 | **Same segment name = same keyword**, wherever it sits. Narrow it down by excluding the other context (`+tools -dev`) instead of qualifying the keyword |
| D4 | **Facet roots are a recommendation, not a rule:** a first-segment keyword should not reappear in a later segment |
| D5 | **Dragging in the tree moves** (replaces that one tag). Copying (adds a tag) uses a modifier such as Shift, depending on the implementation. Implementations may also offer *delete source*, which removes the resource from the pool |
| D6 | **Empty tags may exist** (a node with no resource, possibly with a description). Implementations may offer *clean up empty tags* |
| D7 | **The untagged class acts as the inbox:** removing a resource's last tag drops it there, never out of the pool |
| D8 | **Two primary views (tree and flat) plus derived views:** filtered tree, pivot, facets, saved queries, crosstab, timeline, health |
| D9 | **Performance comes from the representation:** node IDs, interned segments, per-node member sets, subtree caches, and hashing for identity |
| D10 | **Verification stops at a script-level proof of concept.** Its script, data, and output stay in uncommitted scratch and are never pushed |
| D11 | **Keyword matching ignores case by default; segments are stored as written.** The health view lists case variants so they can be renamed. Implementations may offer a case-sensitive switch (resolves O1) |
| D12 | **The health view reports every group of tags with identical members, across facet roots too.** Overlap that is expected gets handled with exclusion filters, as in D3 (resolves O2) |

## Model

- **Identity.** A resource is keyed by a stable ID. Where content allows, a hash of it avoids
  duplicates: a normalized URL for bookmarks, a content hash (for example BLAKE3) for files.
- **Path tags.** Implied ancestors (D1) mean nobody has to add `a` next to `a/b` by hand. A tag that
  is a strict prefix of another tag on the same resource is redundant and can be dropped without
  changing any query result.
- **Delimiter escaping.** Real names contain `/` (folder names like `I/O`). A segment needs an
  escape for the delimiter, and import must apply it.
- **Tag tree.** A trie of nodes. Each node keeps its parent, its segment, its children, a *direct*
  member set (resources tagged exactly there), and a cached *subtree* member set (direct ∪
  children's subtree sets).
- **Keyword sets.** For each segment, the union of the subtree sets of every node carrying it.
- **Untagged class.** A reserved node. A resource sits there exactly when it has no other tag (D7).

## Views

| View | What it shows | Built from |
|---|---|---|
| Tree | The tag trie, with distinct member counts per node | Subtree sets |
| Flat | Keywords with counts; include and exclude filters over them | Keyword sets |
| Filtered tree | The tree limited to a filter's result: nodes with no hit are pruned and counts are recomputed | Subtree set ∩ result |
| Pivot | Every path containing segment `k`, re-rooted at `k`: its merged descendants, plus the contexts `k` sits in | Nodes carrying `k` |
| Facets | For the current result, the co-occurring tags and their counts, for step-by-step narrowing | Node sets ∩ result |
| Saved query | A named filter shown as a virtual folder | Query |
| Crosstab | Two facet roots as rows and columns (for example topic × status) | Node sets pairwise |
| Timeline | The result ordered by added or last-used date | Resource fields |
| Health | Untagged resources, single-member tags, near-duplicate segments, over-deep paths, tags with identical member sets, first-segment reuse (D4), duplicate identities | All of the above |

Counts are always **distinct**. A resource at `a/b/c` and `a/b/d` counts once under `a/b`, never
twice.

## Query terms

Space-separated terms are ANDed; `-` excludes; `|` inside a term ORs.

| Term | Matches |
|---|---|
| `k` | Keyword: any path containing segment `k` (D2, D3) |
| `a/b` | Rooted path: tagged `a/b` or anything below it (D1) |
| `*/x/y` | Path fragment: any path containing `x/y` consecutively |
| `(untagged)` | The untagged class |

Example: `tools -dev` is every resource under any `tools` node except those that also carry `dev`
anywhere.

## Operations

| Operation | Semantics |
|---|---|
| Move | Replace one tag with another on a resource (default drag, D5) |
| Copy | Add a tag; existing tags stay (modifier drag, D5) |
| Remove from folder | Remove that one tag. The last tag removed sends the resource to the untagged class (D7) |
| Delete source | Remove the resource from the pool. Optional, per implementation (D5) |
| Rename tag | Change one node's segment. Every resource below follows, because resources refer to node IDs, not strings |
| Move folder | Reparent a node. If a sibling of the same name exists, merge into it |
| Clean up empty tags | Remove nodes whose subtree set is empty. Optional, per implementation (D6) |

## Performance model

- Segments interned to integers; children looked up by hash.
- Member sets as bitmaps: roaring bitmaps in a real implementation, plain big integers in the
  proof of concept. Include is AND, exclude is AND NOT, OR is OR.
- Subtree sets cached per node and refreshed only along the edited node's ancestor chain.
  Alternatives:
  - pre-order interval numbering, so a subtree becomes an ID range;
  - materialized paths in SQLite, so a subtree becomes the prefix range `path >= 'a/b/' AND path < 'a/b0'`.
- Grouping resources by identical tag set (hash of the set): views can then compute over sets
  instead of resources.
- Hashing member bitmaps finds tags with identical members, which the health view reports.

## Human and agent layer

- **People** browse the tree and pivot views as if they were folders. Drag means move, the
  modifier means copy, and the untagged class is the inbox.
- **Agents** never need the whole tree. They:
  - list a node's children with counts;
  - run a query and read IDs;
  - apply one tag operation at a time;
  - read the health view to propose clean-ups.
  Path strings are the exchange format; node IDs stay internal.
- **Tag descriptions** on nodes (D6) double as the taxonomy document an agent reads before tagging.
  A renamed tag may keep its old path as an alias, so older references still resolve.

## Proof of concept (2026-12-16)

**Method.** The input was a Markdown export of a Karakeep bookmark collection (9,863 resources),
read-only. The script lives in uncommitted scratch and is not part of this repo (D10). Mapping:
- a `namespace:value` tag becomes the path tag `namespace/value…`;
- each nested list membership becomes `list/<parent>/…/<child>`;
- explicit ancestor tags were stripped, to test D1.

The bitmap index was checked against a brute-force linear scan. Every mutation was checked
against a full recomputation.

**Results** (Apple Silicon Mac, Python 3.14, standard library only):

| Check | Result |
|---|---|
| Index | 834 nodes, 669 distinct segments, 47,824 tag assignments after stripping; build 17 ms; bitmaps ≈ 1.7 MB |
| D1 ancestors implied | 10,303 explicit ancestor tags were redundant. For all 15 area tags, the implied result equals the hand-maintained one (0 mismatches) |
| D2/D3 filters | 1,000 random include/exclude/OR/rooted/fragment queries: 0 mismatches with the scan. Median 0.004 ms (p99 0.011 ms) against 2.9 ms for the scan, about 790× faster |
| D3 homonyms | Segment `tools` sits under two areas. The keyword plus one exclusion separates them, as decided |
| Distinct counts | 45 of 166 internal nodes would be overcounted by summing children (up to 1.9× on a real folder) |
| Tree views | Depth-2 tree 0.05 ms; filtered tree 0.05 ms, pruned to 166 of 834 nodes |
| Pivot | A folder copied to three places merges into one re-rooted view (12 distinct members); 0.02 ms |
| Facets | Co-occurring tags for one area: 0.3 ms |
| Health | 0 first-segment reuses (D4); 59 single-member leaves; 25 near-duplicate segment groups, mostly case variants; 53 groups of tags with identical members; leaf depth up to 11; 1 duplicate URL; 138 segments needed delimiter escaping |
| Operations | Move 0.02 ms, copy 0.01 ms, rename of a 2,016-member subtree 0.003 ms, folder move with merge 0.15 ms, delete source 0.02 ms, empty-tag clean-up 0.07 ms; every step equals a full recomputation; removing the last tag lands in the untagged class |
| Scale ×10 | 98,630 resources: build 125 ms; median query 0.005 ms (p99 0.014 ms); depth-2 tree 0.12 ms; bitmaps ≈ 19 MB |

**Findings.**
- The model fits real data without changes. A collection whose tool lacks implied ancestors
  carries about one redundant tag per resource. Nested folders map directly to path tags, and a
  resource that sits in several folders keeps all of them.
- For personal scale (10⁴–10⁵ resources), per-node bitmaps leave no performance question. Query
  and view cost stays below a millisecond, even with an interpreted language.
- Escaping the delimiter is required, not optional.

## Open

Both questions were answered by the owner on 2026-12-16; nothing remains open.

- **O1 Case folding of keywords.** 25 near-duplicate groups (`Foo`/`foo`) come from different
  sources. Should the flat view fold case? Answer: yes, with an optional case-sensitive switch (D11).
- **O2 Identical-member tags.** Two facet values can have identical members. Should pairs from
  different facet roots be left out? Answer: no; report every group, and use exclusion filters for
  finer control (D12).

## Next steps

Once the owner approves this spec, extract a new skill (name to be chosen: `tag-pool`,
`tagged-pool`, `tag-tree-views`). It would hold the design model for building such a system and the
operating protocol for agents using one. It would gain its own spec entry or plan when started.
`ui-design` and `tui-components` may later point to it for the view components.

## Acceptance

- The owner approves D1–D12 (done 2026-12-16).
- The proof-of-concept results above came from a run on 2026-12-16. No bookmark title, URL, or
  list name appears in this repo.
