# Plan: taganize-design 2.2.0 — interface guidance and four rules (T40)

Status: Shipped (2026-12-21)
Summary: The lessons of one bookmark manager built on the model become an ungraded interface
reference, four rules (`op.node-link`, `view.child-rows`, `op.undo`, `op.mixed-selection`), new
terms and reference-core support for undo and mixed selections.

Backlog row: T40. Source: a field-lessons note from one implementation (14 lessons), evaluated
2026-12-21. Owner decisions 2026-12-21:

- The skill has three layers: a graded semantic core; two human views, the tree following folders
  and the keyword view following query building; machine surfaces (index, agent calls).
- Lessons 1, 3, 9 and 12 become rules: `op.node-link` (SHOULD), `view.child-rows`, `op.undo`,
  `op.mixed-selection` (CONSIDER). The rest is ungraded guidance.
- The field evidence is cited anonymized (the skill is public, ADR 0021).
- The resource Link keeps its model name and rule ID; only the suggested UI word changes to
  "Add tag".
- The reference core gains undo and mixed selections.
- Generic layout lessons (7, 10) go to `wens-dev-principles` as a separate task (T41).
- Mixed selection edge: every item resolves against the state before the batch; a resource tag
  inside a selected node's subtree is left to the node; any refusal refuses the whole batch.

## Tasks

1. `references/interface.md` (new, ungraded); operations.md §Gestures and names moved there.
2. model.md Terms; views.md `view.child-rows`; operations.md `op.node-link`, `op.undo`,
   `op.mixed-selection` and the undo invariant; agent-layer.md confirm-or-undo; audit.md probes;
   prior-art.md Finder conventions (Apple support pages, checked 2026-12-21) and one lesson.
3. `scripts/taganize.py`: `Pool.do`, `Pool.undo`, `Pool.batch`, `Pool.node_view`; hand-written
   cases; random edits run as undo steps with batches and undos.
4. SKILL.md 2.2.0 (doctrine, rule index, How to use, description); skill CHANGELOG; CONTEXT,
   skill-notes, BACKLOG, root CHANGELOG.

## Checks

- `uv run --no-python-downloads skills/taganize-design/scripts/taganize.py selftest` passes
  (default seed, seeds 7 and 99 with 400 edits).
- `uv run --no-python-downloads scripts/check_structure.py` passes.
- The four new IDs appear in the SKILL.md index, their reference, audit.md and the CHANGELOG; the
  skill names no private repo or backlog ID.
