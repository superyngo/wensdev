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
- **Four interface findings became rules (2.2.0).** Owner decision of 2026-12-21, on the field
  lessons of a bookmark manager: `op.node-link`, `op.undo` and `op.mixed-selection` fix what an
  edit does to the pool, so they fit the rule above. `view.child-rows` is the one exception: it
  fixes what the node view lists, not how it looks. Everything else from those lessons stays
  ungraded in `references/interface.md`. The evidence is cited anonymized, since the skill is
  public (ADR 0021); generic layout lessons go to `wens-dev-principles` (BACKLOG T41).
- **Two more findings became rules (2.3.0).** Owner approval of 2026-12-23: `op.node-rows-only`
  fixes which rows a tag edit may act on, `view.saved-query` what is stored and what its count
  measures. Sorting, clean-up wording and string-tag backends stay ungraded: a call plan is judged
  by the `op.*` rule of the edit it carries out, so it needs no rule of its own.
- **One view is a MUST (3.0.0).** Owner decision of 2026-12-29, over a proposal to allow both layouts, after
  about 12 days with two views. `view.primary` fixes what the resource list holds
  (every filter in force at once), not the layout, so it is no exception to the first point. The rest
  of the layout (keyword groups, chips, what the box takes) stays ungraded.
- **Two kinds of tag, one mark (4.0.0).** Owner decision of 2026-12-31. The leading `/` is in the stored
  string, not a flag beside it, because some stores keep only strings, and because `ai` and `repo` had
  the same shape. A folder tag never includes a plain tag: the word for a name on both sides is
  *keyword*, which is why the edit that reaches both is a keyword rename. `(untagged)` was kept as "no
  tag at all" instead of being widened, so the inbox did not change; `(unplaced)` is the wider term.
