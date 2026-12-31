# Query

The filter language agents call ([agent-layer.md](agent-layer.md)), and one form in which keyword
filters can be kept. A search box may take it too, or take plain text and leave keywords to the
list (`view.primary`).

## Grammar

Terms separated by spaces or commas are ANDed: `a b` and `a, b` are the same query. A term in
double quotes may contain spaces and commas. Inside a term, the escapes of `path.escape` apply,
plus `\|` for a literal `|`, `\,` for a literal comma, and a backslash before a leading `-`, `+`,
`*` or `(` that belongs to the name. Entered names never start with `-` or `+` (`path.valid`); the
escape remains for imported names not yet renamed.

| Term | Matches |
|---|---|
| `k` | Keyword: any resource with the plain tag `k`, or a path tag with the segment `k` anywhere |
| `/a/b` | Rooted path: tagged `/a/b` or anything below it (`path.ancestors-implied`) |
| `*/x/y` | Path fragment: any path tag containing `x/y` as consecutive segments |
| `a\|b` (inside one term) | OR of the alternatives |
| `-t` | Excludes what `t` matches |
| `+t` | Explicit include, same as `t` |
| `(untagged)` | The untagged class (exact term only; it is not a keyword) |
| `(unplaced)` | No path tag: plain tags only, or no tag at all (exact term only; `pool.unplaced`) |

A term is written like the tag it names: with a leading `/` it is rooted, without any `/` it is a
keyword. `/a` matches what is tagged `/a` or below, not every `a` anywhere. A rooted term with no
segment (`/`) matches nothing. `a/b` and `a/` are refused as terms, as they are as tags, with the
offers (`path.kind`): read as a path it would hide the mistake, read as a keyword it would find
nothing. A fragment of one name sees path tags only, so `*/rust` finds what has
`rust` in a path tag, and not what has only the plain `rust`.

Example: `tools -dev` is every resource under any `tools` node except those that also carry
`dev` anywhere.

## Rules

### `query.keywords` (MUST)

The keyword list splits every path tag into keywords, and a plain tag is one. The same name is the
same keyword wherever it sits: `/dev/tools`, `/software/tools` and the plain `tools` all answer `tools`. Keywords are never qualified by
position in the keyword list; that is what rooted and fragment terms are for.

### `query.exclude` (MUST)

Narrow a homonym by excluding its other context (`tools -dev`) instead of qualifying the keyword.
Exclusion is AND NOT over the member sets, so it costs the same as an include.

### `query.path-terms` (CONSIDER)

An extra on top of keywords: rooted terms (`/a/b`), fragment terms (`*/x/y`), and OR inside a
term. Rooted terms give the folder meaning back when it matters; fragments find a pair of segments
under any root.

### `query.case-fold` (MUST)

Matching ignores case by default; segments are stored and displayed as written. `Tools` and `tools`
answer the same keyword, and `/A/B` finds `/a/b`. Fold with full Unicode case folding (`casefold`),
not ASCII lowercasing. The health view lists the variants so they can be renamed to one spelling
(`view.health`). Implementations may offer a case-sensitive switch (CONSIDER); with it on, every
term compares exactly.

## Evaluation

Start from all live resources and apply each term as set algebra on bitmaps:

| Term | Set |
|---|---|
| Keyword | The keyword's union of subtree sets, one lookup |
| Rooted | Union of the subtree sets of the matching nodes (several nodes when case folding joins variants) |
| Fragment | For each node of the tree carrying the last segment, its subtree set if its path ends with the fragment |
| `(unplaced)` | The live resources minus the union of the first segments' subtree sets |
| OR | Union |
| Include / exclude | AND / AND NOT |

The reference `Pool.term` and `Pool.query` implement this table; `Brute` in the same script is the
linear-scan definition they are checked against.
