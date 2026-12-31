---
name: taganize-design
description: Design model for organizers that keep every resource in one pool, classified only by plain tags (`repo`) and path tags in a tree (`/a/b/c`) — implied ancestors, one view of stacked tree and keyword filters, exclusion, pivot/facet/health views, name checks, move/link/copy/rename semantics, mixed selections, undo, folder-like interface guidance, bitmap and subtree-cache performance, and agent calls. Use when designing or reviewing a bookmark, note, file or media organizer that replaces folders with tags, or auditing an existing tag set.
allowed-tools: Read, Grep, Glob, Bash
metadata:
  version: "4.0.0"
  capabilities: "guide audit"
---

# taganize-design

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `guide` | Designing or reviewing a tag-based organizer: data model, views, filters, edits, index, agent API | §Doctrine, §Rules, [references/](references/) |
| `audit` | `/taganize-design audit`: check an implementation against the rules, or a tag export with `scripts/taganize.py audit` | [references/audit.md](references/audit.md) |

## Doctrine

- **One pool.** A resource has no location. It carries tags, and every folder is a view
  computed from them, so a resource sits at many places at once.
- **Two kinds of tag, told apart by a leading `/`.** A path tag `/a/b/c` states the keywords `a`, `b`,
  `c` and one place in the tree. A plain tag `repo` is one name without a place, for flat attributes;
  the tree never shows it. Both are tags that people add, remove and rewrite freely.
  Every tag entered is normalized and checked (`a/b`, `/a//b`, `-x` are refused).
- **Ancestors are implied.** `/a/b/c` answers `/a` and `/a/b`. By default the tree lists the resource
  only at `/a/b/c`, and every count is distinct.
- **One view, stacked filters.** The tree sets a place and is browsed like folders, optionally
  listing whole subtrees; with no place set, nothing is held back. The keyword list filters, where the
  same name is the same keyword anywhere, plain or in a path, and exclusion (`tools -dev`) separates homonyms. Both act on one list at the same time;
  there is no switch between them. Keywords may sit in sections, plain tags first, and light up when related.
- **Edits are local, in two families.** Resource edits work like files: a move replaces one tag, a
  Link adds one, a Copy makes a new resource, and the last tag removed lands in the untagged inbox.
  Tag edits work like folders: a rename touches one node, and renaming a
  keyword is its own edit that touches every node of that name. Operation names and gestures are
  suggestions; the rules fix what an edit does to tags.
- **The tree feels like folders, the keyword list like a query.** Where a folder habit fits, the
  tree keeps it (child rows, clickable crumbs, drops, create where you are); where the model
  differs, a different word says so (Add tag, Remove, Delete, Take out). With undo, one gesture
  is one step; a selection may mix nodes and resources.
- **Speed comes from the representation:** interned node IDs, member bitmaps, and subtree caches
  refreshed along one ancestor chain.
- **Agents get small calls.** Escaped path strings, one level or one operation at a time, plus a
  health view to propose clean-ups from.

## Rules

Grades: MUST (without it, it is not this model), SHOULD (deviate only with a recorded reason),
CONSIDER (optional feature; when offered, build it this way). Audit reports cite these IDs; a rule
with several checks cites `<rule>/<check>`, such as `view.health/near-duplicate`
([views](references/views.md) lists the health checks).

| ID | Grade | Rule | Reference |
|---|---|---|---|
| `pool.one-pool` | MUST | Resources live in one pool; tags are the only classification | [model](references/model.md) |
| `pool.identity` | SHOULD | Stable IDs; a normalized URL or content hash catches duplicates | [model](references/model.md) |
| `path.kind` | MUST | A leading `/` makes a path tag, which has a place in the tree; anything else is a plain tag, which has none; `a/b` is refused | [model](references/model.md) |
| `path.segments` | MUST | A path tag is segments, each after a `/`; any number of tags of both kinds per resource | [model](references/model.md) |
| `path.escape` | MUST | `\/` and `\\` escape the delimiter, on import and in every exchange; interface code never cuts a path at `/` | [model](references/model.md) |
| `path.valid` | MUST | Tags are NFC with trimmed segments; no empty segment, control character, leading `-` or `+`, `*` segment, or reserved name; import reports what it changed | [model](references/model.md) |
| `path.ancestors-implied` | MUST | `/a/b/c` matches `a`, `/a` and `/a/b`; explicit prefix path tags are redundant | [model](references/model.md) |
| `path.facet-roots` | SHOULD | A first-segment keyword does not reappear as a later segment; a flat attribute is better a plain tag | [model](references/model.md) |
| `pool.untagged-inbox` | MUST | One reserved `(untagged)` class; the last tag removed lands there | [model](references/model.md) |
| `pool.unplaced` | SHOULD | The exact term `(unplaced)` finds resources without a path tag; health lists those with plain tags only | [model](references/model.md) |
| `pool.empty-tags` | MUST | A tag may exist with no member, e.g. with only a description | [model](references/model.md) |
| `view.primary` | MUST | One view: the tree and the keyword list filter one resource list together, never two views to switch between; the tree holds path tags only, the keyword list names only; no place picked, no place filter | [views](references/views.md) |
| `view.leaf-placement` | MUST | By default the tree lists a resource only where it is tagged, never at ancestors | [views](references/views.md) |
| `view.child-rows` | CONSIDER | A node view lists child node rows first, then members; rows are not members | [views](references/views.md) |
| `view.subtree-mode` | CONSIDER | A visible switch lists every subtree member once, indirect ones marked; edits there act on every tag inside the subtree, count shown first; only the person switches it | [views](references/views.md) |
| `view.keyword-tiers` | CONSIDER | The keyword list in sections: level 0 for plain tags, then by shallowest segment position; stable while filtering | [views](references/views.md) |
| `view.keyword-related` | CONSIDER | While filtering: selected, related (shares a path with an include), normal, dimmed (count 0) | [views](references/views.md) |
| `view.distinct-counts` | MUST | A count is the subtree set's size, never a sum of children | [views](references/views.md) |
| `view.filtered-tree` | SHOULD | A filter result shown as a pruned, recounted tree | [views](references/views.md) |
| `view.derived` | CONSIDER | Pivot, facets, saved query, crosstab, timeline | [views](references/views.md) |
| `view.saved-query` | CONSIDER | A named query stores every filter in force, place included; live count over the whole pool; a term or place that names nothing is marked | [views](references/views.md) |
| `view.health` | SHOULD | Inbox, single-member, near-duplicate, identical-member, over-deep, facet reuse, duplicates, empty, plain tags only, names of both kinds | [views](references/views.md) |
| `query.keywords` | MUST | Path tags split into keywords and a plain tag is one; the same name is the same keyword anywhere | [query](references/query.md) |
| `query.exclude` | MUST | Homonyms are narrowed by exclusion, `tools -dev` | [query](references/query.md) |
| `query.path-terms` | CONSIDER | Rooted `/a/b`, fragment `*/x/y`, OR `a\|b`; `a/b` is refused | [query](references/query.md) |
| `query.case-fold` | MUST | Matching ignores case by default; segments stored as written; a case switch is optional | [query](references/query.md) |
| `op.move-copy` | MUST | Move replaces the source node's tag and keeps the rest, plain tags included; Link adds a tag | [operations](references/operations.md) |
| `op.fork` | CONSIDER | Copy makes a new resource with the destination tag only; only for assigned IDs | [operations](references/operations.md) |
| `op.delete-tag` | SHOULD | Deleting a tag removes its subtree, never a resource; counts shown first | [operations](references/operations.md) |
| `op.delete-source` | CONSIDER | Deleting the resource is its own command, recoverable from a trash | [operations](references/operations.md) |
| `op.node-ids` | MUST | Resources refer to node IDs; a rename touches one node | [operations](references/operations.md) |
| `op.folder-merge` | MUST | Moving or renaming onto an existing child's exact name merges; cycles refused | [operations](references/operations.md) |
| `op.folder-copy` | CONSIDER | Link folder adds tags at the same relative paths; no resource is duplicated | [operations](references/operations.md) |
| `op.node-link` | SHOULD | A link gesture on a node is Link folder, or refused; never the target tag on every member | [operations](references/operations.md) |
| `op.rename-keyword` | SHOULD | Renaming a keyword renames every folder tag of that name and the plain tag, whatever the filter; those tags shown first, one step | [operations](references/operations.md) |
| `op.convert` | CONSIDER | A plain tag becomes a path tag on every resource that has it, or a childless folder tag a plain one | [operations](references/operations.md) |
| `op.node-rows-only` | SHOULD | Tag edits only on rows that stand for one node, never on pivot rows or saved queries; a keyword row renames the name everywhere and edits its plain tag | [operations](references/operations.md) |
| `op.undo` | CONSIDER | Every tag edit undoable, by snapshot where no inverse; one gesture one step; refused over a newer change | [operations](references/operations.md) |
| `op.mixed-selection` | CONSIDER | Nodes and resources in one selection, each with its own meaning, one batch and one step | [operations](references/operations.md) |
| `op.cleanup-empty` | CONSIDER | Removing empty tags is a command, never a side effect; it ignores the filter | [operations](references/operations.md) |
| `op.alias` | CONSIDER | A renamed node keeps its old path as an alias | [operations](references/operations.md) |
| `perf.interning` | SHOULD | Integer node IDs, interned segments, hashed child lookup | [performance](references/performance.md) |
| `perf.member-bitmaps` | SHOULD | Direct and subtree bitmaps per node, unions per keyword; queries are set algebra | [performance](references/performance.md) |
| `perf.ancestor-refresh` | SHOULD | Refresh only the edited node's ancestor chain; test against full recompute | [performance](references/performance.md) |
| `perf.tagset-groups` | CONSIDER | Group resources by identical tag set | [performance](references/performance.md) |
| `agent.small-calls` | SHOULD | List children, list plain tags, query, facets, one tag operation, health: each call small | [agent-layer](references/agent-layer.md) |
| `agent.path-strings` | MUST | Agents exchange escaped tag strings, leading `/` included; node IDs stay internal; operations resolve exact spellings | [agent-layer](references/agent-layer.md) |
| `agent.descriptions` | SHOULD | Tag descriptions come with list-children and form the taxonomy | [agent-layer](references/agent-layer.md) |

## How to use

- **Designing:** read [model](references/model.md), then [views](references/views.md),
  [query](references/query.md) and [operations](references/operations.md). Read
  [performance](references/performance.md) when choosing storage and the index, and
  [agent-layer](references/agent-layer.md) when exposing the pool to agents, and
  [interface](references/interface.md) (ungraded) when building the screens. Read
  [hosted-backends](references/hosted-backends.md) (ungraded) when the service behind the client
  stores only tag strings on resources. Read
  [prior-art](references/prior-art.md) for where a tag tree matches folders, where it cannot, and
  which systems did this before.
- **Checking a design:** the design lives in the references. `scripts/taganize.py` (standard
  library, Python 3.10 or later; class `Pool`: trie, bitmaps, queries, every operation, mixed
  batches, undo, `verify`)
  is an executable check of it, not code to ship:
  `uv run --no-python-downloads scripts/taganize.py selftest` shows the rules hold together by
  checking queries against a brute-force scan and every operation against full recomputation.
  An implementation in any language can replay its hand-written cases as a yardstick.
- **Auditing:** follow [audit](references/audit.md), for code or for a JSONL tag export.
- **Upgrading:** from 1.x follow [migrations/v1-to-v2.md](references/migrations/v1-to-v2.md), then
  from 2.x [migrations/v2-to-v3.md](references/migrations/v2-to-v3.md), then from 3.x
  [migrations/v3-to-v4.md](references/migrations/v3-to-v4.md).

Out of scope: storage schema, sync (`wens-dev-principles`), the visual design of the views (`ui-design`), and generic
layout such as panes and truncation (`wens-dev-principles`).

## Related skills

- `ui-design`: the visual design of the tree, keyword list and facets.
- `tui-components`: the toggle tree and list components for a terminal host.
- `wens-dev-principles`: keyboard, list and drag behavior for the UI that hosts these views;
  its `sync` domain for a client that keeps a local copy of remote data.
