# Audit

Read-only. Two targets: an implementation (code, UI, API) and a tag data set (an export). An
implementation audit reports every rule in the index of `SKILL.md`; a rule with no evidence either
way is `unknown`, not `pass`. A data audit reports only the rules its findings cite; the rest are
about code and belong to an implementation audit.

## Implementation audit

For each rule ID, find the code that decides it and run its probe. Evidence is a file plus a symbol
(function, class, handler), or the observed result of a probe on the running app.

| Probe | Rules it settles |
|---|---|
| Tag one resource `rust` and another `/rust`. Is the tree without the first, and does the keyword `rust` find both? Read both strings back from an export. Then enter `a/b` as a tag and as a query term: refused with both offers? Import it: kept as one plain tag and reported? | `path.kind`, `agent.path-strings` |
| Give a resource plain tags only: does `(unplaced)` find it, does `(untagged)` leave it out, does the health view list it? | `pool.unplaced`, `pool.untagged-inbox` |
| Clear the place: does the list show a deep, a plain-only and an untagged resource, with the subtree switch off and on? | `view.primary`, `view.subtree-mode` |
| Put `tools` at `/dev/tools` and `/home/tools` and as a plain tag. Rename the keyword with a filter on that hides one: are the three tags listed first, do all of them change, does one undo restore them? Rename `/dev/tools` in the tree: does only that one change? | `op.rename-keyword`, `op.node-ids`, `op.undo` |
| If conversion exists: convert a plain `python` onto an existing `/lang/python`, then a childless folder tag to plain, then one with children (refused) | `op.convert` |
| Tag a resource `/a/b/c` only; filter `a`, then `/a/b` | `path.ancestors-implied` |
| Open `/a` and `/a/b` in the tree: is the resource listed there, or only at `/a/b/c`? | `view.leaf-placement` |
| If a subtree switch exists: tag one resource `/a/b/c` and `/a/b/d`, list `/a` with it on, then remove the resource there. With it off, filter at `/a` for something tagged deeper: does the list say so, and does the switch stay? | `view.subtree-mode` |
| Tag one resource `/a/b/c` and `/a/b/d`; read the count on `/a/b` | `view.distinct-counts` |
| If the keyword list has sections: put `tools` as a second and a third segment, then filter by something unrelated; add the plain tag `tools`: does it move to level 0, marked as also in the tree? | `view.keyword-tiers` |
| If related keywords light up: tag one resource `/lang/python`, `/project/web` and `todo`, include `python`, then `todo` | `view.keyword-related` |
| Import a segment containing `/`, once at the top level and once deeper; read it back in the tree and in a query. Below the deeper one, click its breadcrumb and drop a resource on it; read the name on the remove button; drop the top-level tag on the root, which must do nothing | `path.escape`, `agent.path-strings` |
| Put `tools` under two roots; query `tools`, then `tools -dev` | `query.keywords`, `query.exclude` |
| Query `Tools` against a tag spelled `tools`; look for a case switch | `query.case-fold` |
| Query `/a/b`, `/a` and `*/x/y`; query `a, b` against `a b` | `query.path-terms` |
| Enter `/a//b`, `/a/`, `-x`, `/a/*`, `(unplaced)`, ` café ` (decomposed) and `e-commerce`; import a tag with an empty segment | `path.valid` |
| Remove every tag from a resource; then move or link it out of `(untagged)`; query `(UNTAGGED)` | `pool.untagged-inbox` |
| Move a resource that has two tags to another node; then link it | `op.move-copy` |
| Delete a tag with a subtree; read the untagged class and the number of live resources | `op.delete-tag` |
| Copy a resource with an assigned ID, then one whose ID comes from its URL or hash | `op.fork` |
| Delete a resource, merge or delete one of its nodes, then restore it | `op.delete-source` |
| Link a folder onto a target that has a child of the same name; then link a folder into its own child | `op.folder-copy` |
| Link a node with child nodes, an empty node and a description onto another node (drag with the modifier, paste, menu); if Link folder is not offered, try the same gesture | `op.node-link` |
| Open a node with children in direct mode: are child rows listed before members, and left out of the member count? | `view.child-rows` |
| If undo exists: merge two nodes and undo; delete a tag and undo; drag several resources and undo once; change a resource elsewhere, then undo an earlier edit to it | `op.undo` |
| If a selection can hold nodes and resources: move, link and remove one of each; in subtree mode, select a node and a resource tagged inside it; include a node cycle | `op.mixed-selection` |
| If queries can be saved: save `tools -dev`, rename `dev`, and look for a mark on the saved query; change the filter on screen and read its count; save again under the same name. Save one with a place and each other filter offered, reopen it from the root, then rename the place: is it marked, with no match? | `view.saved-query` |
| On a pivot row and a saved query: open the menu, press the rename and delete-tag keys, drop a node and a resource on it. Does a tag change, here or at the current node? On a keyword that is a plain tag and a folder tag: does delete take the plain tag only, and is a node refused? On one that is only a folder tag: does a dropped resource get a choice of places? | `op.node-rows-only` |
| Rename a node with many members; check that resources were not rewritten one by one | `op.node-ids`, `perf.interning` |
| Move a folder onto a sibling with the same name; move `/x/x` to the top level where `/x` exists; move a folder under its own child | `op.folder-merge` |
| On a backend that stores tag strings: tag three resources `/x/a`, `/x/a/b`, `/x/a/a/b`, move `/x/a` onto `/x`, and read the strings back from the backend; undo | `op.folder-merge`, `op.node-ids`, `op.undo` |
| Call an operation with a case variant of a stored path | `agent.path-strings` |
| Create an empty folder tag and an empty plain tag, with descriptions; run any clean-up, also with a filter on that hides the members of another tag | `pool.empty-tags`, `op.cleanup-empty`, `agent.descriptions` |
| Read how sets and counts are computed: bitmap algebra, or a scan? | `perf.member-bitmaps`, `perf.ancestor-refresh` |
| Pick a node, then a keyword: does one list hold only what matches both, with both still shown? Clear the keyword: does the place stay? | `view.primary` |
| Pick a node, then a keyword nothing in it has: do the node and its ancestors stay with 0, and do other nodes with hits show? | `view.filtered-tree` |
| List the views on offer | `view.primary`, `view.filtered-tree`, `view.derived`, `view.health` |
| List the agent-facing calls | `agent.small-calls` |

To check behavior, replay the hand-written cases in `check_known` from `scripts/taganize.py`
against the implementation; an equivalent of `Pool.verify` run after every operation in its tests
is the strongest evidence for the `op.*` rules. A data audit cannot see `op.node-link`,
`op.node-rows-only`, `op.undo`, `op.mixed-selection`, `view.child-rows` or `view.saved-query`; they
are settled by the probes above only.

## Data audit

1. Export the collection to JSONL, one resource per line:
   `{"id": "…", "tags": ["/topic/dev/web", "/list/Reading/I\\/O", "to-read"], "key": "https://example.org/x"}`.
   - Path tags start with `/`, plain tags do not (`path.kind`). Both use `path.escape`. `key` is optional (normalized URL or content hash, `pool.identity`).
   - Map tool-specific forms to path tags: a `namespace:value` tag becomes `/namespace/value`, and
     nested folder or list membership becomes `/list/<parent>/…/<child>`.
   - An export of a 3.x pool needs a `/` before every tag first
     ([v3-to-v4](migrations/v3-to-v4.md)); without it every path reads as one plain name.
2. Run `uv run --no-python-downloads scripts/taganize.py audit export.jsonl` (Python 3.10 or
   later). Options:
   - `--examples N`: examples per finding (default 5);
   - `--min-members N`: smallest identical-member group shown (default 2; 1 shows every group);
   - `--max-depth N`: depth limit for over-deep leaves (default 6);
   - `--case-sensitive`: the data with the case switch on;
   - `--json`: machine-readable output.

   Exit 0 is a report; exit 2 is an unreadable file or a malformed line, named by line number.
3. Read the header numbers. All count the pool after import (redundant ancestor tags dropped,
   untagged node excluded) unless noted:

   | Number | Counts |
   |---|---|
   | `resources`, `untagged` | Resources, and those in the inbox |
   | `plain_only` | Resources with plain tags only |
   | `plain_tags` | Distinct plain tags |
   | `nodes`, `leaves` | Nodes of the tree, and those with no child |
   | `segments`, `keywords` | Distinct names as written, plain tags included, and after case folding |
   | `facet_roots` | Distinct first segments (any first segment is a facet root) |
   | `max_leaf_depth`, `leaf_depth` | Deepest leaf, and leaves per depth |
   | `tags_in`, `tag_assignments` | Tags in the file, and tags kept after import |

4. Read each finding row. The unit is what the count counts:

   | Finding | Count unit | Examples | Typical action |
   |---|---|---|---|
   | `path.ancestors-implied` | Redundant tags | Resource IDs | Drop them on import; nothing is lost |
   | `path.kind` | Tags | Tags as written in the file | Decide per tag: `/a/b`, or one name `a\/b` |
   | `path.escape` | Escaped segment occurrences | Tag paths | Check the paths read as intended (below) |
   | `path.valid` | Tags | Tags as written in the file | Normalized and empty segments dropped on import; rename what still breaks a check (leading `-` or `+`, `*`, control characters) |
   | `pool.identity` | Duplicate IDs + shared keys | `id … on lines …`, or IDs sharing a key | Add its tags to the one kept, then delete source (`op.delete-source`) |
   | `pool.untagged-inbox` | Resources | Resource IDs | Triage |
   | `pool.untagged-inbox/reserved-name` | Tags | Resource IDs | Rename: `(untagged)` and `(unplaced)` are reserved, so these tags were dropped |
   | `pool.unplaced` | Resources | Resource IDs | Add a path tag, or leave them |
   | `path.facet-roots` | Nodes | Tag paths | Move the misplaced node (the root is a valid target), or rename it |
   | `view.health/single-member` | Leaves and plain tags | Tag paths | Merge into a sibling or parent, or keep on purpose |
   | `view.health/near-duplicate` | Groups | `a ~ b` | Rename to one exact spelling, which merges them ([views](views.md) has the heuristic) |
   | `view.health/identical-members` | Groups | `a = b`, one node per chain | Merge, or keep and use exclusion filters |
   | `view.health/both-kinds` | Names | `/a/b = b` | Convert the plain tag (`op.convert`), or keep both |
   | `view.health/over-deep` | Leaves | Tag paths | Flatten |
   | `pool.empty-tags` | Nodes | Tag paths | Keep or clean up; never appears in an export of resources |

   `path.escape` can only see delimiters that were escaped. A `/` the exporter failed to escape has
   already become false hierarchy; look for it in the paths themselves (`I/O` showing up as a
   folder `I` with a child `O`).

   Findings overlap: a misspelled leaf is both near-duplicate and single-member. Fix facet reuse
   and near-duplicates first, re-run, then read single-member and identical-member findings.
5. Propose each change as one tag operation (`agent.small-calls`), for a person to approve.

The report prints tag paths for tag findings and resource IDs for resource findings, never keys,
titles or URLs. Tag names and IDs can still be private: keep the report where the data lives.

## Report format

```
| Rule | Grade | Verdict | Evidence | Fix |
|---|---|---|---|---|
| `path.ancestors-implied` | MUST | fail | `store/filter.py` `match_tag` compares whole strings | Match on prefix segments |
```

Verdict is `pass`, `fail`, `partial`, `n/a` (the implementation does not offer the feature a
CONSIDER rule describes), or `unknown`. List MUST failures first.
