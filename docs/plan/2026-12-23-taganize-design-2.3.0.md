# Plan: taganize-design 2.3.0 — saved queries, rows that are no node, string-tag backends (T46)

Status: Shipped (2026-12-23)
Summary: Two new rules and an ungraded reference for backends that store only tag strings, from one
bookmark manager's lessons; no existing ID or grade changed.

Source: lessons 15–21 of one bookmark manager built on the model.
Bound by the owner's decision of 2026-12-17: UX is guidance, never a rule. A graded rule fixes only
what an edit does to the pool, or what a view lists.

## Outcome per lesson

| Lesson | Goes to | Grade | Change to the lesson |
|---|---|---|---|
| 15 saved query | new `view.saved-query`; the `view.derived` row points to it; a line in `op.alias`; where it is listed → `interface.md` | CONSIDER | "The count drops to 0, so a stale query shows" is not enough: with an exclude the count goes up. Checked in the reference core: `tools -dev` gives 1, after renaming `dev` 2. So: mark a query with a term that names nothing |
| 16 rows that are no node | new `op.node-rows-only`; a pivot row and a saved query row in the terms; menus, keys, drops → `interface.md` | SHOULD | One rule for pivot rows, saved queries and keywords: a tag edit needs a row that stands for exactly one node |
| 17 clean-up | `op.cleanup-empty`: ignores the filter (clarifies "no member anywhere below"). Counts of tags and descriptions → `interface.md` §Undo and confirmation | unchanged | The confirmation stays guidance: `interface.md` lets an edit that undo covers skip it |
| 18 sorting | `interface.md` §Node view | none | "Last updated" as a caution, since it was not measured |
| 19 string tags, call plan | new ungraded `references/hosted-backends.md` §Edits as calls; `op.node-ids` says it is about the client's own model | none | First put the calls in an order in which no output meets a later input; write per resource only where no order works. Checked on the lesson's example: 3 of 6 orders are right, so no per-resource write is needed there; a swap of two tags has no right order. No own rule: the result must equal what `op.*` already demands |
| 20 home for empty tags | same file, §A home for what tags cannot hold; pointer in `pool.empty-tags` | none | Only the part about the model: what it holds, hidden from every view, count, check and agent call, keyed by path so a rename rewrites its keys. Shared writes and rebuilding: pointer to `wens-dev-principles` `sync.shared-record` |
| 21 which options were taken | `interface.md` §Field evidence | none | one line |

2 new IDs, 42 → 44. None changed or retired.

## Tasks

1. `references/views.md`, `operations.md`, `model.md`, `interface.md`: the entries above.
2. `references/hosted-backends.md` (new).
3. `references/audit.md`: probes for the two new rules, for clean-up under a filter, and for a rename
   of nested equal segments on a string-tag backend; the list of rules a data audit cannot see.
4. `scripts/taganize.py`: one self-test case, that clean-up under a filter and a stale exclude behave as
   the text says. No call planner: calls differ per backend.
5. `SKILL.md`: 2.3.0, two rule rows, link to the new file, scope line. Skill `CHANGELOG.md`.
6. `docs/reference/skill-notes.md` (why the two are rules), BACKLOG T46, plan, plan index, root `CHANGELOG.md`.
7. Commit and push. Source project, separate commit: `Absorbed` lines, then remove the inbox line.

Out of scope: the release-workflow inbox line; fixing code in the source project.

## Checks

- `check_structure.py` and `taganize.py selftest` pass.
- Rule rows in `SKILL.md` equal the rules in the references, with equal grades.
- No private name or backlog ID in the tracked files.
- Read-only audit of the source client with the new probes. Findings are recorded there, not fixed.
  Expected: a saved query with a stale exclude is not marked.

## Result

- Probe results on the source client, read-only: `op.node-rows-only`, `op.cleanup-empty` and the
  hidden catalog hold; its call plan falls back to per-resource writes instead of reordering, which
  is right but costs more calls. One finding, recorded there: a stale saved query is not marked.
- A resource dropped on a keyword row stays allowed (it adds that keyword as a tag), so
  `op.node-rows-only` refuses only nodes there.
