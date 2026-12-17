# Changelog — taganize-design

## [1.1.1] - 2026-12-17

- `references/prior-art.md` opens with the standard evidence line (skill-anatomy §Document kinds). No rule changes.

## [1.1.0] - 2026-12-17

- Operation parity with folders. New rules: `op.delete-tag` (SHOULD: removes a subtree, never a
  resource, counts shown first), `op.folder-copy` (CONSIDER: adds tags at the same relative
  paths, merges exact names, duplicates nothing) and `op.fork` (CONSIDER: "Copy (fork)", a new
  resource with the destination tag only, offered only for assigned IDs). `op.delete-source` adds
  a recoverable trash: restore follows merges and drops tags whose node was deleted since.
- `op.drag-moves` is renamed `op.move-copy` and now fixes semantics only: a move replaces the
  source node's tag, a copy adds one. Gestures, Cut/Copy/Paste and operation names move to an
  ungraded "Gestures and names" section in `references/operations.md`; audits no longer grade a
  gesture. 34 rule IDs.
- `scripts/taganize.py`: `Pool` gains `delete_tag`, `copy_folder`, `fork`, a trash with
  `restore`; the self-test runs them as random operations and in hand-written cases.

## [1.0.1] - 2026-12-17

- New research reference `references/prior-art.md`: where a tag tree matches folders and where it
  cannot, prior systems checked against primary sources (git-annex views, Zotero, Gmail,
  DEVONthink, Obsidian, Bear, Hydrus, HCL Domino, TMSU, Supertag, Tagsistant, Haiku, macOS Finder,
  SFS, HAC), and lessons. No rule changes; `SKILL.md`, views and operations point to it.

## [1.0.0] - 2026-12-16

- First release (T36), from the approved tag-pool concept spec: one pool classified only by path
  tags, with 31 rule IDs across model, views, query, operations, performance and the agent layer.
  Capabilities are `guide` and `audit`.
- The design lives in the references; `scripts/taganize.py` is a stdlib-only reference core that
  checks it, not code to ship. `selftest` checks queries against a brute-force scan and every
  operation against full recomputation, in both case modes. `audit` prints the health report for
  a JSONL tag export, citing rule IDs.
