# Model

The data model every other reference builds on: one pool, plain tags and path tags, a tag trie.

## Terms

| Term | Meaning |
|---|---|
| **Resource** | One item in the pool (a bookmark, a note, a file), with a stable identity |
| **Pool** | The flat set of all resources. Classification lives only in tags |
| **Tag** | What a resource carries: a plain tag or a path tag (`path.kind`) |
| **Plain tag** | One name without a leading `/`: `repo`. A flat attribute; it has no place in the tree |
| **Path tag** | A tag that starts with `/`: `/ai`, `/lang/rust`. It states its keywords and one place in the tree, and is itself one tag |
| **Folder tag** | One node of the tree, as people meet it: `/lang` and `/lang/rust` are two. Never a plain tag |
| **Segment** | One name between the delimiters of a path tag, stored as written after normalization (`path.valid`) |
| **Node** | One position in the tag trie (the path `/a/b` is one node), addressed internally by an ID. In the tree, the same thing as a folder tag |
| **Keyword** | A name as the keyword list shows and filters it, wherever it occurs: as a plain tag, and on any folder tag. An interface names it with one word of its own ([interface](interface.md#words)) |
| **Facet root** | Any first segment of a path tag, best used as a dimension: `/topic`, `/type`, `/status`, `/source` |
| **Untagged class** | The single reserved class holding every resource with no tag; the inbox |
| **Unplaced** | A resource without a path tag, the untagged ones included (`pool.unplaced`) |
| **Direct members** | Resources tagged exactly at a node |
| **Subtree members** | Direct members of a node and of every node below it |
| **Child node** | A node directly below another; its folder counterpart is a subfolder |
| **Current node** | The node picked in the tree, also called the place; the default parent of Create. With none picked there is no place filter |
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

### `path.kind` (MUST)

A leading `/` decides what a tag is. With it, the tag is a **path tag** and has a place in the tree,
also when it has one segment (`/ai`). Without it, the tag is a **plain tag**: one name and no place.
`rust` and `/rust` are two different tags and one keyword, and a resource may carry both.

The tree holds path tags only. That is what the mark is for: without it, a flat attribute such as
`repo` and a subject such as `ai` that has no children yet are the same string, and the tree fills
with roots nobody browses.

`a/b` without a leading `/` is neither kind. Typed by a person or an agent it is refused, with both
offers named: `/a/b` for the path, `a\/b` for one name with a slash. Import never guesses: it keeps
the string as one plain tag, `a\/b`, and reports it.

### `path.segments` (MUST)

A path tag is a sequence of segments, each after a `/`. A resource carries any number of tags of
both kinds. Two path tags that share segments share nodes: `/a/b` and `/a/c` both sit under node
`/a`.

A path tag carries two kinds of information: its keywords and its place in the tree. The
keywords do not imply the place. A resource tagged `/x/b` and `/a/y` answers the query `a b` but is
not at `/a/b`; `/a/b` and `/b/a` have the same keywords and sit at different places. A path tag is
still one tag: people add, remove and rewrite it on a resource like any other, and the views
regroup afterwards.

### `path.escape` (MUST)

Real names contain the delimiter (a folder named `I/O`). The exchange format escapes it: `\/` is a
literal slash inside a name and `\\` a literal backslash. A plain tag needs it too: the name `/etc`
is written `\/etc`, and `I/O` is `I\/O`. Import applies the escape, and every
display, query and agent call uses the same escaped form. A path placed in a query takes the query
escapes on top (`\|`, `\,`, a leading `\*`, [query.md](query.md)); otherwise a name such as
`Smith, J` splits into two terms. A collection imported without the escape silently grows false
hierarchy.

Interface code carries the stored path or the node ID. It never splits a path at every `/`, nor
joins one from shown names: a crumb, a button or a drop target built that way points at another tag.

### `path.valid` (MUST)

Every tag a person or agent enters is normalized, then checked segment by segment. Normalization:
Unicode NFC (macOS file names often arrive decomposed, and two spellings of `café` would be two
tags), and whitespace trimmed at both ends of each segment; spaces inside a segment stay. A plain
tag is one segment here. A tag is refused, naming the segment at fault, when it has:

| Check | Refused | Why |
|---|---|---|
| Empty segment | `/a//b`, `/a/`, `/`, an empty tag | No name to show or match |
| `/` without a leading one | `a/b`, `a/` | Neither kind (`path.kind`) |
| Control character or line break | `a<TAB>b`, a newline inside | Breaks display and exchange |
| Segment starting with `-` or `+` | `-x`, `/a/+1` | Query operators (`query.exclude`) |
| Segment that is exactly `*` | `/a/*` | The fragment wildcard (`query.path-terms`) |
| A reserved name as a plain tag or first segment | `(untagged)`, `/(unplaced)/x` | `pool.untagged-inbox`, `pool.unplaced` |

`-` and `+` inside a name stay legal (`e-commerce`, `C++`), as do commas and other punctuation;
the query grammar escapes what it needs ([query.md](query.md)). A rename checks the new segment the
same way. Import applies the same normalization and drops empty segments, but never silently: it
reports every tag it changed or that breaks a check, and a person fixes them by rename.
`scripts/taganize.py audit` lists them under `path.valid`.

### `path.ancestors-implied` (MUST)

A resource tagged `/a/b/c` matches the filters `a`, `/a` and `/a/b`; nobody adds `/a` next to `/a/b`
by hand. A path tag that is a strict prefix of another one on the same resource is redundant and can be dropped
on import, since it changes no query result. The tree shows the resource at `/a/b/c`, and at `/a`
only if a redundant `/a` tag was kept (`view.leaf-placement`); counts roll up as distinct counts
(`view.distinct-counts`).

This is about path tags. A plain `rust` beside `/lang/rust` is not dropped: it is another tag, and
someone may have meant it. The health view lists such names (`view.health/both-kinds`).

### `path.facet-roots` (SHOULD)

A first segment works best as a dimension (`/topic`, `/status`). Recommendation, not a constraint:
a facet-root keyword should not reappear as a later segment (`/topic/x/status`), or the keyword
`status` stops meaning one dimension. The health view reports reuse (`view.health`).

A flat attribute with nothing below it (`repo`, `to-read`) is no dimension. It is better a plain tag
than a root, and becomes a path tag when it gains a place (`op.convert`).

### `pool.untagged-inbox` (MUST)

One reserved node, written `(untagged)`, holds exactly the resources that carry no tag of
either kind.
Removing a resource's last tag drops it there, never out of the pool; adding any tag takes it out.
The untagged class is the inbox to triage. Its name is reserved: no user tag may be it or start with it
(`path.valid`), and it is not a keyword, so only the exact query term `(untagged)` reaches it.

### `pool.unplaced` (SHOULD)

A resource with plain tags only is tagged, so it is not in the untagged class, and it is at no node,
so the tree never shows it. The exact query term `(unplaced)` finds every resource without a path
tag. It includes the untagged ones; `(unplaced) -(untagged)` is those with plain tags only, and the
health view lists them. It is a query term, not a second inbox and not a node, and its name is
reserved like `(untagged)`.

### `pool.empty-tags` (MUST)

A tag of either kind may exist with no member, for example a planned category carrying only a description
(`agent.descriptions`). Empty tags stay until someone removes them; clean-up is optional
(`op.cleanup-empty`). A backend that stores tags only on resources has nowhere to keep them; see
[hosted-backends](hosted-backends.md#a-home-for-what-tags-cannot-hold).

## The trie

Each node keeps:

- its parent and its segment as written;
- its children, keyed by exact segment (hash lookup);
- a direct member set;
- a cached subtree member set: direct ∪ the children's subtree sets.

Plain tags are nodes too, with an ID and members but no children. They sit beside the root, as the
untagged node does, never below it: no view of the tree reaches them.

Per keyword (the name after case folding, `query.case-fold`): the nodes carrying it, plain ones included, and the
union of their subtree sets. Resources keep the set of node IDs they are tagged at, never path
strings (`op.node-ids`).

The reference core (`scripts/taganize.py`, class `Pool`) is an executable check of this model.
