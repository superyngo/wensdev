# Migrating from 2.x to 3.0.0

3.0.0 replaces the two primary views with one. No rule ID is added, removed or regraded, and nothing changes
in what an edit does to tags, so stored tags need no migration. An implementation that switches between a tree view
and a keyword view no longer meets `view.primary` (MUST).

## Changed rules

| Rule | 2.x | 3.0.0 |
|---|---|---|
| `view.primary` | A tree view and a keyword view | One view: the place, the keywords and any other filter act on one list together |
| `view.saved-query` | Stores the query text | Stores every filter in force, the place included |
| `view.subtree-mode` | A visible switch | Also: only the person changes it, and matches below are announced |
| `view.filtered-tree` | Pruned, recounted tree | Also: counts leave out the place, which stays with its ancestors at 0 |
| `path.escape` | Escaped in every exchange | Also: interface code never cuts or joins a path at `/` |

"Keyword view" is now "keyword list".

## Update an implementation

1. Put the tree and the keyword list on one screen, or on a small screen one tap apart with both filters
   in force. Remove the switch. The list is place AND keywords AND the rest.
2. Count the tree without the place, and keywords within the whole result. Keep the selected place at 0.
3. A tag chip opens its place. Give the keyword list its own way to add one.
4. Choose what the search box takes. With plain text, show older queries with rooted, fragment or
   second OR terms as chips that can be removed, so nothing saved is lost.
5. Saved queries: keep reading the old text form. Write the new parts so that an older client neither fails nor
   drops them.
6. Search the interface code for splits and joins at `/`, and run the `path.escape` probe
   ([audit](../audit.md)).
7. An implementation that keeps two views for now records that as an open deviation from `view.primary`.

`scripts/taganize.py` does not change: it holds no screen, and a place is a rooted term there.
