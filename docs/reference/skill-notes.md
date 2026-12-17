# Skill notes

Standing decisions about one skill's content that outlast the change that made them. Read a
skill's section before editing that skill. Repo-wide shape rules live in
[skill-anatomy.md](skill-anatomy.md); decisions about the pattern a skill teaches live in that
skill's own `docs/adr/`.

## taganize-design

- **UX is guidance, never a rule.** Operation names and interface behavior, gestures included
  (drag, modifier keys, Cut/Copy/Paste, menu placement), are suggestions to an implementation.
  A graded rule fixes only what an operation does to the pool: its tags, nodes and resources.
  UX advice goes in an ungraded section (`references/operations.md` §Gestures and names), and an
  audit does not check it. Owner decision of 2026-12-17; 1.1.0 applied it by replacing
  `op.drag-moves`, a MUST about the drag gesture, with `op.move-copy`, which fixes semantics only.
