# Changelog — taganize-design

## [4.0.0] - 2026-12-31

MAJOR: a tag with a place in the tree now starts with `/`, so stored tags, queries and saved queries change.
Upgrade steps: `references/migrations/v3-to-v4.md`. 48 rule IDs, no grade changed, none removed.

- Breaking, new `path.kind` (MUST): `/a/b` is a path tag, `repo` a plain tag that is in no tree, and
  `a/b` is refused with both offers. "Compound tag" is retired; "folder tag" is one node of the tree.
- Breaking: rooted query terms are `/a/b` and `/a` (was `a/b`, `a/`).
- New `op.rename-keyword` (SHOULD): a keyword row renames every folder tag of that name and the plain
  tag in one step; a rename in the tree still touches one node. `op.node-rows-only` allows it, and
  delete, describe and convert of the plain tag alone.
- New `pool.unplaced` (SHOULD): the term `(unplaced)` and a health check for resources with plain tags only.
- New `op.convert` (CONSIDER): plain tag to path tag, or a childless folder tag to a plain tag.
- `view.primary`: with no place picked there is no place filter, in both subtree modes.
  `view.keyword-tiers`: level 0 holds the plain tags. `view.health`: names of both kinds.
- `op.move-copy`: both ends of a move are places; plain tags are never touched by one.
- `scripts/taganize.py`: both kinds, the new terms and edits; the random edits compare a keyword rename and
  a conversion with the replacement in every tag. `audit` reports `path.kind`, `pool.unplaced` and
  `view.health/both-kinds`.

## [3.0.2] - 2026-12-30

- Older entries of this changelog no longer say how much their evidence is worth. No rule changes.

## [3.0.1] - 2026-12-30

- interface.md §Field evidence states what was found, without remarks on how much the evidence is worth. No rule changes.

## [3.0.0] - 2026-12-29

MAJOR: an implementation with two views to switch between no longer complies. Upgrade steps:
`references/migrations/v2-to-v3.md`. Still 44 rule IDs, no grade changed.

- Breaking: `view.primary` asks for one view. The tree (the place) and the keyword list filter one
  resource list together; what the search box takes is free. "Keyword view" is now "keyword list".
- `view.saved-query` stores every filter in force, not only the query text; a place that is gone is
  marked and matches nothing.
- `view.subtree-mode`: only the person changes the switch, and matches below the place are announced.
- `view.filtered-tree`: tree counts leave out the place, which stays at 0; keyword counts are within the whole result.
- `path.escape`: interface code never cuts or joins a path at `/`; the probe covers crumbs, drops and buttons.
- operations.md: with no place selected there is no move, whatever keywords are on.
- interface.md: §One view, stacked filters; a tag chip always opens its place; field evidence.

## [2.3.0] - 2026-12-23

- New rules: `view.saved-query` (CONSIDER: stores the query text, live count over the whole pool,
  not rewritten by a rename, a term that names nothing is marked) and `op.node-rows-only` (SHOULD:
  tag edits only on rows that stand for one node, never on pivot rows, keywords or saved queries).
  44 rule IDs.
- New ungraded `references/hosted-backends.md`, for a service that stores only tag strings: how an
  edit becomes calls that do not catch each other's output, and where empty tags, descriptions and
  saved queries live.
- Clarified, no grade changed: `op.cleanup-empty` ignores the filter; `op.node-ids` is about the
  client's own model; `op.alias` answers paths, not keywords.
- interface.md: one sort choice for resource lists, saved queries and pivot rows, what a clean-up
  says first, which optional features the field evidence covers. model.md Terms: saved query, pivot
  row. audit.md: probes for the new rules and for string-tag backends.
- `scripts/taganize.py`: the self-test covers a stale exclude and a clean-up under a filter.

## [2.2.0] - 2026-12-21

- Interface guidance in a new ungraded `references/interface.md`: the three layers (semantic core;
  tree as folders, keyword view as a query; machine surfaces), where folder parity breaks on
  purpose, the node view, crumbs and drop targets, create where you are, one menu per object,
  Delete vs Remove keys, undo and confirmation, one word per operation (resources: Add tag; nodes:
  Link folder; Remove / Delete / Take out / Browse), and field evidence.
  operations.md §Gestures and names moved there; its suggested words change from "Link here" and
  "Paste as Link" to "Add tag here" and "Paste as tag".
- New rules: `op.node-link` (SHOULD: a link gesture on a node is Link folder, or refused; never
  the target tag on every member), `view.child-rows` (CONSIDER: child node rows first, not
  members), `op.undo` (CONSIDER: every tag edit undoable, snapshot where no inverse, one gesture
  one step, refused over a newer change), `op.mixed-selection` (CONSIDER: nodes and resources in
  one selection, each with its own meaning, one batch and one step). 42 rule IDs.
- model.md Terms: child node, current node, node view, node row, ancestor trail, mixed selection,
  undo step. agent-layer.md: confirm, or undo by snapshot. prior-art.md: Finder conventions.
- `scripts/taganize.py`: `Pool.do`, `Pool.undo`, `Pool.batch`, `Pool.node_view`; the self-test
  runs every random edit as an undo step, with batches and undos interleaved, and checks that a
  refused edit leaves no half edit.

## [2.1.0] - 2026-12-19

- Keyword view: picking a selected keyword removes it; suggested gestures (click includes,
  Alt/Option-click excludes, long press on touch) in operations.md guidance. New
  `view.keyword-tiers` (CONSIDER): the keyword list in sections by shallowest segment position,
  roots first, empty tags included, stable while filtering. New `view.keyword-related` (CONSIDER):
  while filtering, keywords show as selected, related (sharing a path with any include in the
  result), normal or dimmed (count 0). `scripts/taganize.py` adds `Pool.keyword_tiers` and
  `Pool.keyword_levels`, checked against a linear scan in the self-test. 38 rule IDs.

## [2.0.0] - 2026-12-18

- Tags first: a compound tag (`a/b/c`) states its keywords and one tree position and is itself
  one tag, edited freely; the keywords do not imply the position. "Flat view" is now the keyword
  view: the list holds keywords only, the search box takes keywords and compound tags, and both
  share one query.
- New `path.valid` (MUST): NFC, trimmed segments; refused are empty segments (`a//b`), control
  characters, a leading `-` or `+`, a `*` segment and the reserved untagged name; import reports
  every tag it changed instead of dropping empty segments silently.
- Breaking: `view.leaf-placement` is now the default mode, and new `view.subtree-mode`
  (CONSIDER) lists every subtree member once, indirect members marked; a move or removal there
  acts on every tag inside the subtree, with the count shown first.
- Queries: a comma separates terms like a space; `\,` is a literal comma.
- Renamed operations (rule IDs unchanged): Copy (add a tag) is now Link ("Link here", Shift-drag,
  Paste as Link), Copy (fork) is now Copy (a new resource), copy folder is now Link folder.
  Operations split into resource edits (files) and tag edits (folders); the keyword view offers
  adding and removing tags only. 36 rule IDs.
- `scripts/taganize.py`: `clean_path`, `parse_tag`, `listed`, `tags_within`, `move_listed`,
  `remove_listed`; `fork` is now `copy`, `copy_folder` is now `link_folder`; the audit gains a
  `path.valid` finding; the self-test covers all of it. Upgrade steps:
  `references/migrations/v1-to-v2.md`.

## [1.1.1] - 2026-12-17

- `references/prior-art.md` opens with the standard evidence line (skill-anatomy §Document kinds). No rule changes.

## [1.1.0] - 2026-12-17

- Operation parity with folders. New rules: `op.delete-tag` (SHOULD: removes a subtree, never a
  resource, counts shown first), `op.folder-copy` (CONSIDER: adds tags at the same relative
  paths, merges exact names, duplicates nothing) and `op.fork` (CONSIDER: "Copy (fork)", a new
  resource with the destination tag only, offered only for assigned IDs). `op.delete-source` adds
  a recoverable trash: restore follows merges and drops tags whose node was deleted since.
- `op.drag-moves` is renamed `op.move-copy` and now fixes semantics only: a move replaces the
  source node's tag, a copy adds one. Gestures, Cut/Copy/Paste and operation names move to an
  ungraded "Gestures and names" section in `references/operations.md`; audits no longer grade a
  gesture. 34 rule IDs.
- `scripts/taganize.py`: `Pool` gains `delete_tag`, `copy_folder`, `fork`, a trash with
  `restore`; the self-test runs them as random operations and in hand-written cases.

## [1.0.1] - 2026-12-17

- New research reference `references/prior-art.md`: where a tag tree matches folders and where it
  cannot, prior systems checked against primary sources (git-annex views, Zotero, Gmail,
  DEVONthink, Obsidian, Bear, Hydrus, HCL Domino, TMSU, Supertag, Tagsistant, Haiku, macOS Finder,
  SFS, HAC), and lessons. No rule changes; `SKILL.md`, views and operations point to it.

## [1.0.0] - 2026-12-16

- First release (T36), from the approved tag-pool concept spec: one pool classified only by path
  tags, with 31 rule IDs across model, views, query, operations, performance and the agent layer.
  Capabilities are `guide` and `audit`.
- The design lives in the references; `scripts/taganize.py` is a stdlib-only reference core that
  checks it, not code to ship. `selftest` checks queries against a brute-force scan and every
  operation against full recomputation, in both case modes. `audit` prints the health report for
  a JSONL tag export, citing rule IDs.
