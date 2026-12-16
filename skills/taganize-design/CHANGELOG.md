# Changelog — taganize-design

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
