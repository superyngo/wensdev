# Model

The data model every other reference builds on: one pool, tags that are paths, a tag trie.

## Terms

| Term | Meaning |
|---|---|
| **Resource** | One item in the pool (a bookmark, a note, a file), with a stable identity |
| **Pool** | The flat set of all resources. Classification lives only in tags |
| **Tag** | What a resource carries: one or more segments joined by `/`: `a`, `a/d`, `a/b/c`. Also called a path tag |
| **Compound tag** | A tag of two or more segments, `a/b/c`. It states its keywords and one place in the tree, and is itself one tag |
| **Segment** | One name between delimiters, stored as written after normalization (`path.valid`) |
| **Node** | One position in the tag trie (the path `a/b` is one node), addressed internally by an ID |
| **Keyword** | A segment as the keyword list shows and filters it, wherever it sits in a path. An interface names it with one word of its own ([interface](interface.md#words)) |
| **Facet root** | Any first segment of a path, best used as a dimension: `topic/`, `type/`, `status/`, `source/` |
| **Untagged class** | The single reserved class holding every resource with no tag; the inbox |
| **Direct members** | Resources tagged exactly at a node |
| **Subtree members** | Direct members of a node and of every node below it |
| **Child node** | A node directly below another; its folder counterpart is a subfolder |
| **Current node** | The node picked in the tree, also called the place; the default parent of Create |
| **Node view** | The list shown for the current node: child node rows, then members (`view.child-rows`) |
| **Node row** | A child node as one line in the node view. It opens the child and is not a member |
| **Ancestor trail** | The current node's ancestors from the root, shown as clickable crumbs |
| **Mixed selection** | A selection holding node rows and resources together (`op.mixed-selection`) |
| **Saved query** | The filters in force kept under a name; it stores the filters, not the matches (`view.saved-query`) |
| **Pivot row** | A row of the pivot view: every node carrying one keyword, merged. Not a node (`op.node-rows-only`) |
| **Undo step** | What one gesture changed, undone as one (`op.undo`) |

Interface words for these concepts (Add tag, Remove, Delete, Take out, Browse) are guidance:
[interface.md](interface.md#words).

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
allows Copy, a new resource (`op.fork`).

### `path.segments` (MUST)

A tag is a sequence of segments joined by `/`. A resource carries any number of tags. Two tags
that share segments share nodes: `a/b` and `a/c` both sit under node `a`.

A compound tag carries two kinds of information: its keywords and its place in the tree. The
keywords do not imply the place. A resource tagged `x/b` and `a/y` answers the query `a b` but is
not at `a/b`; `a/b` and `b/a` have the same keywords and sit at different places. A compound tag is
still one tag: people add, remove and rewrite it on a resource like any other, and the views
regroup afterwards.

### `path.escape` (MUST)

Real names contain the delimiter (a folder named `I/O`). The exchange format escapes it: `\/` is a
literal slash inside a segment and `\\` a literal backslash. Import applies the escape, and every
display, query and agent call uses the same escaped form. A path placed in a query takes the query
escapes on top (`\|`, `\,`, a leading `\*`, [query.md](query.md)); otherwise a name such as
`Smith, J` splits into two terms. A collection imported without the escape silently grows false
hierarchy.

Interface code carries the stored path or the node ID. It never splits a path at every `/`, nor
joins one from shown names: a crumb, a button or a drop target built that way points at another tag.

### `path.valid` (MUST)

Every tag a person or agent enters is normalized, then checked segment by segment. Normalization:
Unicode NFC (macOS file names often arrive decomposed, and two spellings of `café` would be two
tags), and whitespace trimmed at both ends of each segment; spaces inside a segment stay. A tag is
refused, naming the segment at fault, when it has:

| Check | Refused | Why |
|---|---|---|
| Empty segment | `a//b`, `/a`, `a/`, an empty tag | No name to show or match |
| Control character or line break | `a<TAB>b`, a newline inside | Breaks display and exchange |
| Segment starting with `-` or `+` | `-x`, `a/+1` | Query operators (`query.exclude`) |
| Segment that is exactly `*` | `a/*` | The fragment wildcard (`query.path-terms`) |
| The reserved untagged name as first segment | `(untagged)/x` | `pool.untagged-inbox` |

`-` and `+` inside a name stay legal (`e-commerce`, `C++`), as do commas and other punctuation;
the query grammar escapes what it needs ([query.md](query.md)). A rename checks the new segment the
same way. Import applies the same normalization and drops empty segments, but never silently: it
reports every tag it changed or that breaks a check, and a person fixes them by rename.
`scripts/taganize.py audit` lists them under `path.valid`.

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
The untagged class is the inbox to triage. Its name is reserved: no user tag may start with it
(`path.valid`), and it is not a keyword, so only the exact query term `(untagged)` reaches it.

### `pool.empty-tags` (MUST)

A node may exist with no member, for example a planned category carrying only a description
(`agent.descriptions`). Empty nodes stay until someone removes them; clean-up is optional
(`op.cleanup-empty`). A backend that stores tags only on resources has nowhere to keep them; see
[hosted-backends](hosted-backends.md#a-home-for-what-tags-cannot-hold).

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
