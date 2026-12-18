# Migrating from 1.x to 2.0.0

2.0.0 puts tags first and renames operations to their file-manager meaning. Every 1.x rule ID
keeps its ID and grade except `view.leaf-placement`, whose MUST now covers the default mode only.
Two rules are new: `path.valid` (MUST) and `view.subtree-mode` (CONSIDER).

## Renamed terms and operations

| 1.x | 2.0.0 | Rule ID (unchanged) |
|---|---|---|
| Path tag | Tag; a tag of two or more segments is a compound tag | `path.segments` |
| Flat view | Keyword view | `view.primary` |
| Copy (add a tag) | Link ("Link here", Shift-drag, Paste as Link) | `op.move-copy` |
| Copy (fork) | Copy (a new resource) | `op.fork` |
| Copy folder | Link folder | `op.folder-copy` |
| `forked_from` | `copied_from` | `op.fork` |

## Update an implementation

1. Check every tag a person or agent enters against `path.valid`; run
   `scripts/taganize.py audit` on an export and rename what it lists under `path.valid`
   (segments starting with `-` or `+`, a `*` segment, control characters).
2. Query parsing: treat an unescaped comma as a term separator, `\,` as a literal comma.
3. Relabel the operations as in the table. Where a plain drag with a modifier added a tag, keep
   the behavior and call it Link. Copy, the new resource, stays off drags.
4. A subtree switch on the tree, if offered, follows `view.subtree-mode`.
5. Audit reports citing 1.x IDs stay valid; re-audit to pick up `path.valid` and
   `view.subtree-mode`.

## Update the reference core

`scripts/taganize.py`: `Pool.fork` is now `Pool.copy`, `Pool.copy_folder` is now
`Pool.link_folder`, `Pool.forked_from` is now `Pool.copied_from`. `add_tag` (Link) keeps its name.
New: `clean_path`, `parse_tag`, `Pool.listed`, `Pool.tags_within`, `Pool.move_listed`,
`Pool.remove_listed`.
