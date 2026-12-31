# Prior art and folder parity

**Evidence**, checked 2026-12-17 against primary sources (product documentation, specifications,
project sites). Notes, not rules: the rules live in [SKILL.md](../SKILL.md) §Rules. Products
change, so re-check a source before relying on a detail.

## Folder parity

A tag tree has the shape of a folder tree when two conditions hold:

- every resource carries at most one tag, so no redundant ancestor tag can sit beside it
  (`path.ancestors-implied`);
- a node can exist with no member (`pool.empty-tags`).

Under those conditions, nearly every folder gesture means the same thing; name collisions remain
the exception (table below). The point of tags is the first condition's absence, and many tags per
resource give hard-link semantics: one item, many names. In POSIX, `unlink` removes one directory
entry, and the file itself goes only when its link count reaches 0
([unlink](https://pubs.opengroup.org/onlinepubs/9799919799/functions/unlink.html)). This
design differs at that last step: the last tag removed sends the resource to `(untagged)`, never
out of the pool (`pool.untagged-inbox`).

The comparison is about path tags. A plain tag has no folder counterpart; it is what a file manager
calls a tag or a label (`path.kind`).

**Gestures that keep their folder meaning:**

| Gesture | Tag-tree meaning | Rule |
|---|---|---|
| Browse, open, new subfolder | Walk the trie, create a node | `view.primary`, `pool.empty-tags` |
| Rename or move a folder | Rewrite one node's path; members follow | `op.node-ids`, `op.folder-merge` |
| Move or rename onto an existing name | Merge, where a file manager would ask about a conflict | `op.folder-merge` |
| Drag an item to another folder | Replace the tag of the node it was dragged from | `op.move-copy` |

**Gaps that do not close:**

| Gap | Why | How this design handles it |
|---|---|---|
| Delete | "Remove from here" and "delete the resource" differ. A user who removes the last tag sees the item again in the inbox | Removing a tag never deletes (`pool.untagged-inbox`); deleting a tag removes its subtree but no resource (`op.delete-tag`); deleting the resource, when offered, is its own command and goes to a trash (`op.delete-source`) |
| Copy | "Also file here" adds a tag to one resource; a duplicate is a second resource. Editing one instance of a tagged resource changes every instance. Copying a folder duplicates its files | Link adds a tag (`op.move-copy`); Link folder adds tags and duplicates nothing (`op.folder-copy`); Copy makes a real duplicate, offered only where IDs are assigned (`op.fork`) |
| One item, many places | Selection, highlighting and multi-item drags meet the same resource at several nodes, each with its own source node | A move carries its source node (`op.move-copy`); the agent layer names paths, not node IDs (`agent.path-strings`) |
| Counts | A parent's count is not the sum of its children's | Distinct counts (`view.distinct-counts`) |
| Manual order | A folder keeps one order of its items; a resource sits in several nodes | No rule. An implementation that needs it stores a position per resource and node |
| Name collisions | A folder refuses two items with one name; a tag does not care | Resources have IDs; duplicates are an identity check (`pool.identity`) |

## File-manager conventions

The interface guidance ([interface](interface.md)) borrows these from macOS Finder, checked
2026-12-21 against [Mac keyboard shortcuts](https://support.apple.com/en-us/102650) and
[Get file, folder, and disk information](https://support.apple.com/guide/mac-help/get-file-folder-and-disk-information-on-mac-mchlp1774/mac):

| Convention | Finder | Here |
|---|---|---|
| Deleting an item has its own key | Command-Delete moves the selected item to the Trash | Delete source on Cmd/Ctrl-Delete, to the trash; the plain key removes a tag |
| New folder where you are | Shift-Command-N creates a new folder in the Finder | Create defaults to the current node |
| The path is a row of clickable folders | View > Show Path Bar (Option-Command-P); clicking a folder in the path bar shows its contents | The ancestor trail as clickable crumbs, also drop targets |

## Prior art

### Tag views edited like folders

| System | What matches | What differs | Source |
|---|---|---|---|
| git-annex views | Metadata becomes a branch of directories, and one file appears in several. `git mv` between view directories, then commit, rewrites the tags (`tag-=urgent`, `tag+=done`) | Directory levels come from chosen fields or tag sets, not from path tags; edits apply at commit | [metadata driven views](https://git-annex.branchable.com/tips/metadata_driven_views/) |
| Zotero collections | Hierarchical; one item in many collections ("more like music playlists than folders"). "Unfiled Items" lists items in no collection. Delete in a collection removes from it; Cmd/Ctrl-Delete sends to the trash | A plain drag adds; Cmd (Mac) or Shift (Windows, Linux) moves, the reverse of the drag suggested with `op.move-copy` | [Collections and Tags](https://www.zotero.org/support/collections_and_tags) |
| Gmail labels | "Labels are different from folders". A label can be nested under another, an email can move to another label, and deleting an email removes it from every label | Gmail treats labels as folders for IMAP, and a setting decides what happens when a message is expunged from the last visible folder | [Create and manage labels](https://support.google.com/mail/answer/118708), [IMAP extensions](https://developers.google.com/workspace/gmail/imap/imap-extensions), [ImapSettings](https://developers.google.com/workspace/gmail/api/reference/rest/v1/ImapSettings) |
| DEVONthink replicants | A replicant is another instance of one item, filed in another group; editing any instance changes all of them | Groups are folders that allow replicants; an item cannot be replicated twice into one group | [Duplicates and replicants](https://www.devontechnologies.com/blog/20230524-duplicates-replicants) |

### Hierarchical tags with implied ancestors

| System | What matches | What differs | Source |
|---|---|---|---|
| Obsidian nested tags | `/` nests tags; search `tag:inbox` matches `#inbox/to-read`; the tags view lists nested tags under their parent; tags ignore case | A note is filed by folder too; tags are a second axis | [Tags](https://obsidian.md/help/tags) |
| Bear nested tags | `/` nests tags without a depth limit, shown as a sidebar tree. Exporting a tag writes nested tags as folders, and a note tagged `#workout` and `#workout/cardio` lands only in the cardio folder | — | [Nested tags](https://bear.app/faq/nested-tags), [Export](https://bear.app/faq/export-your-tags/) |
| Hydrus tag parents | `C->P` means every file with C appears to have P, and a search for P includes C. Parents are virtual, a tag may have several, loops are refused | Implication is a declared graph between flat tags, not derived from the tag's own path | [Tag parents](https://hydrusnetwork.github.io/hydrus/advanced_parents.html) |
| HCL Domino categories | A `\` in a category value makes a subcategory, indented under its parent, up to 32 levels | A view's categorized column, rebuilt by the view index, not an edited tree | [Generating category names](https://help.hcl-software.com/dom_designer/14.5.0/basic/H_EXAMPLES_GENERATING_CATEGORY_NAMES_EX.html) |

### Tag and query file systems

| System | What matches | What differs | Source |
|---|---|---|---|
| TMSU | Tags files and mounts a virtual file system that gives other programs a tag view | Paths are queries over flat tags | [tmsu.org](https://www.tmsu.org/) |
| Supertag | Tag-based file system; files "filtered by folders" | `/A/B/C` is the intersection of A, B and C, in any order: the keyword list with include filters, not a hierarchy | [Supertag](https://amoffat.github.io/supertag/) |
| Tagsistant | Directories under `tags/` are tags; copying a file into `store/<tag>/@` tags it | Paths are tag lists closed by `@` | [tagsistant.net](http://www.tagsistant.net/) |
| Haiku queries | A saved query reruns on open, its results are live, and it can be drilled into like a folder | Queries over indexed file attributes, not tags | [Queries](https://www.haiku-os.org/docs/userguide/en/queries.html) |
| macOS Finder | A file or folder takes several tags; a Smart Folder lists files matching saved criteria | Tags are flat | [Tags](https://support.apple.com/guide/mac-help/tag-files-and-folders-mchlp15236/mac), [Smart Folders](https://support.apple.com/guide/mac-help/create-or-change-smart-folders-mchlp2804/mac) |
| Semantic File Systems (SOSP 1991) | Virtual directories whose contents are query results | Attributes extracted from file content | [ACM](https://dl.acm.org/doi/10.1145/121132.121138) |
| HAC (OSDI 1999) | Semantic directories: queries mapped onto a hierarchical name space | Starts from hierarchical names and adds queries | [Semantic directories](https://www.usenix.org/legacy/publications/library/proceedings/osdi99/full_papers/gopal/gopal_html/node4.html) |

## Lessons

- **Listing subtree members needs its own edit rule.** Zotero can show subcollection items in a
  parent. With that on, "remove from collection" now removes from the collection and all its
  subcollections. A forum reply gives the reason: with the earlier behavior, users could not
  predict where an item would be removed from
  ([forum thread](https://forums.zotero.org/discussion/101537/)). `view.leaf-placement` keeps the
  default free of the question: an item listed at a node carries that node's tag. The optional
  `view.subtree-mode` takes Zotero's answer: an edit there acts on every tag inside the subtree.
- **Ancestors follow from the path.** Bear's export drops the parent copy when a note also carries
  a child tag, the same result as `path.ancestors-implied`. Hydrus declares implications between
  flat tags. Path tags need no declaration, because the path already states them.
- **The drag default is a choice.** Zotero adds on a plain drag; this design suggests a move
  (`op.move-copy`), because users meet folders first. Either way, the other action sits on a
  modifier.
- **A folder gesture on a node acts on the whole folder.** In a bookmark manager built on this
  model (2026-12, [interface](interface.md#field-evidence)), a link gesture on a node that tagged
  the members instead lost the subtree's shape; `op.node-link` now refuses that fallback.
- **Deleting needs a name per meaning.** Gmail's IMAP setting for the last visible folder and
  POSIX link counts both show that "delete" over many names needs a rule for the last name.
  Here the last tag goes to `(untagged)`, and deleting the resource, when offered, is a separate
  command that goes to a trash, as Zotero's does.
