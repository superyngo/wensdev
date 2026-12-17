# Model

The data model every other reference builds on: one pool, path tags, a tag trie.

## Terms

| Term | Meaning |
|---|---|
| **Resource** | One item in the pool (a bookmark, a note, a file), with a stable identity |
| **Pool** | The flat set of all resources. Classification lives only in tags |
| **Path tag** | A tag made of segments joined by `/`: `a`, `a/d`, `a/b/c`, `b/a/d` |
| **Segment** | One name between delimiters, stored as written |
| **Node** | One position in the tag trie (the path `a/b` is one node), addressed internally by an ID |
| **Keyword** | A segment as the flat view uses it, wherever it sits in a path |
| **Facet root** | Any first segment of a path, best used as a dimension: `topic/`, `type/`, `status/`, `source/` |
| **Untagged class** | The single reserved class holding every resource with no tag; the inbox |
| **Direct members** | Resources tagged exactly at a node |
| **Subtree members** | Direct members of a node and of every node below it |

## Rules

### `pool.one-pool` (MUST)

Every resource sits in one pool. A resource has no location; it carries tags, and every
folder-like structure is a view computed from them. A resource can therefore appear at many places
in the tree at once, and no place is its "real" one.

### `pool.identity` (SHOULD)

A resource is keyed by a stable ID that survives renames of its tags. Where content allows, a hash
of it also catches duplicates: a normalized URL for bookmarks (scheme, host case, trailing slash),
a content hash (BLAKE3 or SHA-256) for files. For content that changes, such as notes, the ID is
assigned at creation and the hash is only a duplicate check at import time. Only an assigned ID
allows Copy (fork) (`op.fork`).

### `path.segments` (MUST)

A tag is a sequence of segments joined by `/`. A resource carries any number of path tags. Two tags
that share segments share nodes: `a/b` and `a/c` both sit under node `a`.

### `path.escape` (MUST)

Real names contain the delimiter (a folder named `I/O`). The exchange format escapes it: `\/` is a
literal slash inside a segment and `\\` a literal backslash. Import applies the escape, and every
display, query and agent call uses the same escaped form. A collection imported without it silently
grows false hierarchy.

### `path.ancestors-implied` (MUST)

A resource tagged `a/b/c` matches the filters `a` and `a/b`; nobody adds `a` next to `a/b` by hand.
A tag that is a strict prefix of another tag on the same resource is redundant and can be dropped
on import, since it changes no query result. The tree shows the resource at `a/b/c`, and at `a`
only if a redundant `a` tag was kept (`view.leaf-placement`); counts roll up as distinct counts
(`view.distinct-counts`).

### `path.facet-roots` (SHOULD)

A first segment works best as a dimension (`topic/`, `status/`). Recommendation, not a constraint:
a facet-root keyword should not reappear as a later segment (`topic/x/status`), or the keyword
`status` stops meaning one dimension. The health view reports reuse (`view.health`).

### `pool.untagged-inbox` (MUST)

One reserved node, written `(untagged)`, holds exactly the resources that carry no other tag.
Removing a resource's last tag drops it there, never out of the pool; adding any tag takes it out.
The untagged class is the inbox to triage. Its name is reserved: no user tag may start with it, and
it is not a keyword, so only the exact query term `(untagged)` reaches it.

### `pool.empty-tags` (MUST)

A node may exist with no member, for example a planned category carrying only a description
(`agent.descriptions`). Empty nodes stay until someone removes them; clean-up is optional
(`op.cleanup-empty`).

## The trie

Each node keeps:

- its parent and its segment as written;
- its children, keyed by exact segment (hash lookup);
- a direct member set;
- a cached subtree member set: direct ∪ the children's subtree sets.

Per keyword (the segment after case folding, `query.case-fold`): the nodes carrying it and the
union of their subtree sets. Resources keep the set of node IDs they are tagged at, never path
strings (`op.node-ids`).

The reference core (`scripts/taganize.py`, class `Pool`) is an executable check of this model.
