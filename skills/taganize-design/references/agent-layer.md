# Agent layer

The interface an implementation offers to agents. People browse the tree; agents read and edit the
pool through a few small calls, and never need the whole tree in context.

## Rules

### `agent.small-calls` (SHOULD)

Expose these calls, each answering in a size an agent can hold:

| Call | Answers |
|---|---|
| List children of a node | Child segments with distinct counts and descriptions; one level, never the subtree |
| Query | Resource IDs for a query ([query.md](query.md)), with a total and paging |
| Facets (when facets are offered, `view.derived`) | The co-occurring tags of a result, with counts |
| Tag operation | One operation from [operations.md](operations.md) per call: create or describe a tag, move, Link, remove, rename, move folder, merge, delete tag, and, when offered, Copy, Link folder, delete source and restore. Every tag sent passes `path.valid`; a refusal names the segment at fault |
| Health | The findings of `view.health`, each with the paths involved |

One operation per call keeps every edit reviewable and lets the caller check the result before the
next one. Move, Link, remove and rename each have a direct inverse, and deleting the clone undoes a
Copy. Merge, delete tag and delete source do not, so the interface asks a person to confirm them,
unless it offers undo for them (`op.undo`: a snapshot, refused over a newer change); a recoverable
delete source still names what it removes. Link folder only adds tags. An undo call, when offered,
undoes one step and reports a refusal with its reason.

### `agent.path-strings` (MUST)

Agents send and receive escaped path strings (`path.escape`), never node IDs. IDs are internal and
change meaning across stores; a path is readable in a log and portable between tools. Read and
query calls fold case like queries (`query.case-fold`). Operations resolve the stored spelling
exactly; when the exact path does not exist, the call refuses and lists the case variants that do.
Results always carry the stored spelling. A path string reused as a query term takes the query
escapes too (`path.escape`); the reference core's `format_term` applies them.

### `agent.descriptions` (SHOULD)

A node may carry a description (it may be empty of members, `pool.empty-tags`). The list-children
call returns descriptions, so the descriptions of the facet roots and their children form the
taxonomy an agent reads before it tags. An agent that finds no fitting node sees the existing
choices first, instead of inventing a near-duplicate that the health view would later flag.

## A tagging round, as the interface supports it

1. List the facet roots, then the children of the relevant ones, with their descriptions.
2. Query `(untagged)` for the inbox.
3. For each resource: one Link call per chosen tag. The resource leaves the untagged class on the
   first.
4. Read the health view and propose renames or merges as single operations for a person to
   approve.
