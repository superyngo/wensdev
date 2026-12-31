# Plan: taganize-design 4.0.0, plain tags and path tags (T85)
Status: Shipped (2026-12-31)
Summary: A leading `/` tells a path tag, which has a place in the tree, from a plain tag, which has none; a keyword can be renamed everywhere at once.

## Why

A string cannot say today whether `ai` is a subject with a place in the tree or `repo` a flat attribute: both are one segment
without children. In one real collection of about 9,600 bookmarks, flat attributes are 16% of all tag assignments and
9 of the 26 first segments; as plain tags they leave 17 roots.

Owner, 2026-12-31: a path tag must start with `/`; the tree shows path tags only; the tree selection can be cleared, which means no
place filter; the keyword list gets a level 0 for plain tags; path tags still flatten into keywords; a keyword row of any
level renames that name everywhere, and a rename in the tree still touches one node; the recommendations below on `a/b`,
`(unplaced)`, level 0 and conversion are accepted.

MAJOR: `a/b` changes meaning, so stored tags, queries and saved queries need a migration.

## Checked before planning

| Claim | Result |
|---|---|
| `/a` is free syntax | Yes. `parse_tag` refuses it as an empty segment; import drops the empty segment and reads `/a/b` as `a/b` |
| A keyword rename is well defined | Yes. Renaming every node of a keyword one by one gives the same tags as replacing the segment in every path: 16,000 random runs, both orders, both case modes, 10,718 with a merge, 0 differences |
| A hosted service keeps the leading `/` | Raindrop does (owner's test with `/test`, 2026-12-31). A bulk rename to such a name was not tested |
| `tagname-design` reads such tags | Yes. Its audit checks the names in `/lang/rust` as before |

## Terms

| Term | Meaning |
|---|---|
| **Tag** | What a resource carries: a plain tag or a path tag |
| **Plain tag** | One name without a leading `/`: `repo`. No place in the tree |
| **Path tag** | Starts with `/`: `/ai`, `/programming/python`. One place in the tree. Replaces "compound tag" |
| **Folder tag** | One node of the tree, as people meet it: `/programming` and `/programming/python` are two. The rules keep "node" for the structure |
| **Keyword** | A name wherever it occurs, on folder tags and as a plain tag |
| **Unplaced** | A resource without a path tag, the untagged ones included |

Confirmed by the owner, 2026-12-31: a folder tag does not include plain tags. A plain tag is in no tree, and the word for
"this name, on folder tags and as a plain tag" is already **keyword**.

## Rules

44 rule IDs become 48. No ID is retired and no grade changes.

### New

| ID | Grade | Rule |
|---|---|---|
| `path.kind` | MUST | A leading `/` makes a path tag; anything else is a plain tag. `rust` and `/rust` are two tags and one keyword. The tree holds path tags only |
| `pool.unplaced` | SHOULD | The exact term `(unplaced)` finds resources without a path tag, and the health view lists those that have only plain tags. `(untagged)` still means no tag at all |
| `op.rename-keyword` | SHOULD | Renaming a keyword renames every folder tag of that name and the plain tag, in the whole pool whatever the filter |
| `op.convert` | CONSIDER | Turn a plain tag into a path tag on every resource that has it (`python` to `/programming/python`), or a childless folder tag into a plain tag |

`op.rename-keyword` in detail:

- The result equals replacing the name in every tag. Names that meet merge (`op.folder-merge`). It is one edit and one undo step.
- Matching follows the case mode, so `Rust` and `rust` become one spelling.
- Before it runs it shows how many places and resources it touches, and lists the places: with `/dev/tools` and `/home/tools`, both
  change. To rename one, use the tree.
- The new name is one name. `/a/b` is refused there; that is `op.convert`.

`op.convert` in detail: an existing target merges. Turning a folder tag into a plain tag drops the keywords of its ancestors, so it says
so first; a folder tag with children is refused.

### Changed

| ID | Change |
|---|---|
| `path.segments`, `path.escape`, `path.valid` | Segments belong to path tags. `/`, `/a/` and `/a//b` are refused. A typed `a/b` is refused with two offers, `/a/b` and `a\/b`. Import keeps `a/b` as the plain tag `a\/b` and reports it. `(unplaced)` is reserved too |
| `path.facet-roots` | A flat attribute (kind, state) is better as a plain tag than as a root |
| `path.ancestors-implied` | Path tags only. A plain `python` beside `/programming/python` is not dropped; health lists it for conversion (`view.health/both-kinds`) |
| `view.primary` | With no place selected there is no place filter: the list holds every match, plain-only and untagged resources too |
| `view.subtree-mode`, `view.leaf-placement`, `view.child-rows` | The direct or subtree switch acts only at a place. With none, first-level folder rows may still come first |
| `view.keyword-tiers` | Level 0 holds every keyword that is a plain tag. One that is also a folder tag stands there once, marked as also in the tree |
| `view.keyword-related` | A plain tag has no path, so it makes nothing related |
| `view.derived`, `view.health` | Facets, pivot contexts and the health checks include plain tags; over-deep and facet reuse do not |
| `query.path-terms` | Rooted is `/a/b`; `/a` replaces `a/`. A term `a/b` is refused with the same two offers. `k` and `*/x/y` stay |
| `op.move-copy` | A move replaces a path tag and leaves plain tags alone. Placing an unplaced resource is a Link |
| `op.node-rows-only` | A keyword row takes `op.rename-keyword`. Where a plain tag exists, it also takes delete, describe and convert, for the plain tag alone, and the entry says so. No node is dropped there. A dropped resource gets the plain tag; if there is none, the row offers its folder tags |
| `op.undo`, `op.delete-tag`, `op.cleanup-empty`, `pool.empty-tags` | Cover plain tags |
| `agent.small-calls`, `agent.path-strings` | New calls: list the plain tags with counts and descriptions, rename a keyword, convert. A rename call names one tag or one keyword, never either |

Ungraded, `interface.md`: a visible way to clear the place (a root row or a ×); the heading of level 0 says "Plain tags", not "Level 0"; a
picked keyword that is renamed stays picked under its new name; the words Folder tag and Plain tag.

## Steps

1. `scripts/taganize.py`: plain tags, the query terms, level 0, `rename_keyword`, `convert`, audit findings.
   Random edits in the self-test gain both operations → verify: `selftest` passes in both case modes; every keyword rename equals the
   segment replacement on the brute-force side.
2. `model.md`, `views.md`, `query.md`, `operations.md` → verify: old and new text compared, no condition lost but those listed here.
3. `agent-layer.md`, `performance.md`, `hosted-backends.md`, `interface.md`, `prior-art.md` → verify: no `a/b` left that means a path.
4. `audit.md`: probes for the four new rules and the changed ones; the JSONL example.
5. `migrations/v3-to-v4.md`: put `/` before every stored tag, rooted query term and saved place, which keeps 3.x behavior;
   then convert the flat ones → verify: on synthetic 3.x data, the tree, every count and every query stay equal after the first step.
6. `SKILL.md` 4.0.0 (description, doctrine, 48 rows), its `CHANGELOG.md` → verify: rows equal the references, with equal grades.
7. `tagname-design` 1.1.2: `vocabulary.md` seeds `/root/member`, and says a name without a root suits a plain tag.
8. `docs/reference/skill-notes.md`, `CONTEXT.md` (skill row), backlog T85, plan index, root `CHANGELOG.md`; one commit → verify:
   `check_structure.py`, also with `--guide-repo .`.
9. Agents without context answer six cases from the skill alone: `a/b` typed, a plain-only resource, a keyword rename with
   homonyms, a tree rename, `/a` against `a`, no place in direct mode → verify: all six as written here.
10. After the push, one inbox line to wenmarks (`conduct.route-work`).

## Result

Approved by the owner on 2026-12-31, push included. Migration check on synthetic 3.x data: after the prefix, 6 pools in both case modes
have the same nodes, members, health numbers and answers to 4,836 queries as the 3.x core. The six cases of step 9
were answered as written here. A review found three faults in the core (`//repo` read as a plain tag, a reserved name
lifted to the root, no batch out of the inbox) and gaps in the migration; all are fixed, the core ones with tests.

## Not in this plan

- wenmarks and any stored tag. Order there: the client understands both kinds first, then the data is converted, then scripts that
  write tags. A 3.x client reads `/a/b` as `a/b`, but writes it back without the `/` when it edits.
- Saved queries are still not rewritten by a rename, a keyword rename included; a stale one is marked (`view.saved-query`).
- A query term for the plain tag alone. The health view and the agent call list plain tags; add one when a case needs it.
