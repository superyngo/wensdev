# Migrating from 3.x to 4.0.0

4.0.0 splits tags in two kinds: a **path tag** starts with `/` and has a place in the tree, a **plain
tag** has neither (`path.kind`). `a/b` without the leading `/`, legal in 3.x, is now refused. So stored
tags, queries and saved queries change. No rule ID is removed or regraded; four are new:
`path.kind` (MUST), `pool.unplaced` and `op.rename-keyword` (SHOULD), `op.convert` (CONSIDER).

## Renamed terms

| 3.x | 4.0.0 |
|---|---|
| Tag, path tag (`a`, `a/b`) | Path tag (`/a`, `/a/b`); "tag" now covers both kinds |
| Compound tag | Path tag; the number of segments no longer has a word |
| Node, in what people read | Folder tag |
| Rooted term `a/b`, `a/` | `/a/b`, `/a` |

## Order

The client first, the data second, scripts that write tags last. A 3.x client drops the empty segment, so
it reads `/a/b` as `a/b` and looks right, but it writes `a/b` back when it edits: do not edit with an old
client after the data has changed. A 4.0 client reads the old `a/b` as one plain name and would write it
back as `a\/b`: do not edit with it before step 2 below has run on all data.

## Migrate the data

1. Back up the export. Rename a first segment called `(unplaced)`: the name was free in 3.x and is now
   reserved, as a query term too.
2. **Put `/` before every tag**, one-segment tags too, except `(untagged)`. On an export for `taganize.py audit`:
   `jq -c '.tags = [(.tags // [])[] | if . == "(untagged)" then . else "/" + . end]' old.jsonl > new.jsonl`. After this step the tree, every count and
   every query are what they were, since every 3.x tag was a path. On a service that stores strings, this
   is a rename per tag string; no 3.x tag starts with `/`, so no call meets another's output
   ([hosted-backends](../hosted-backends.md#edits-as-calls)). Try one resource first: the service must keep the `/`.
3. The same prefix goes on rooted terms in saved queries and notes (`a/b` to `/a/b`, `a/` to `/a`),
   on stored places, on aliases, and on the keys of a catalog with descriptions. Keywords, `*/x/y` and
   `(untagged)` stay.
4. **Convert the flat attributes** (`op.convert`): first segments with no child that name a kind or a
   state (`/repo`, `/to-read`) become plain tags. A subject with no child yet (`/ai`) stays a path tag. A
   person decides per tag. The candidates are the first segments without children; `leaf_depth` in the
   audit says how many there are.

## Update an implementation

1. Parse and write both kinds. Refuse `a/b` with both offers; import keeps it as one plain tag and reports it.
2. Build the tree from path tags only. Give the place a visible way to be cleared; without a place, the
   list shows everything the other filters match, whatever the subtree switch says.
3. Keyword list: plain tags count as keywords; when it has sections, they are level 0.
4. Query terms: `/a/b` and `/a` are rooted, `(unplaced)` is new, `a/b` is refused.
5. Keyword rows: rename everywhere (`op.rename-keyword`), with the tags it changes shown first. Delete, describe
   and convert there act on the plain tag alone (`op.node-rows-only`).
6. Moves need a place at both ends; a drop of an unplaced resource on a node is a Link.
7. Health: resources with plain tags only, and names of both kinds.
8. Run the probes for the four new rules ([audit](../audit.md)).

## Update the reference core

`scripts/taganize.py`: a plain tag is the tuple `("", "repo")`, a path tag stays `("lang", "rust")`.
`parse_path`, `parse_tag`, `format_path` and `format_term` read and write the leading `/`. New: `parse_name`,
`Pool.is_plain`, `Pool.is_place`, `Pool.both_kinds`, `Pool.keyword_tags`, `Pool.rename_keyword`,
`Pool.convert`. `Pool.query` raises `ValueError` on `a/b`; `Pool.listed` at the root is the whole pool.
