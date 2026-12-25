# Plan: harvest-lessons 1.0.0 (T50)

Status: Shipped (2026-12-25)
Summary: A user-invoked skill that turns a project's recent experience into lessons in its own `docs/note/` and sends a pointer to a skill repo's inbox, never twice.

## Done looks like

- `/harvest-lessons` in a project lists candidates, writes only the approved ones, sends one line per
  target skill, and a second run right after proposes none of them again.
- The skill is absent from the agent's resident skill list (it costs no context until invoked).
- Nothing in the skill names wensdev or a path of the owner's.

## Procedure the skill teaches

1. **Locate.** Read `## Harvest` in the project's `docs/note/README.md`: inbox path and scan point. If
   absent, ask for the inbox and a starting date (default 30 days back). Follow the inbox's own README for
   the line format and approval; without one, use the default format in the skill.
2. **Survey** from the scan point to HEAD: git log, then changelog, backlog and debug/audit records of
   that range; open a diff only for a promising entry. Scan commit no longer in history: use its date.
   Done when every commit in the range is judged or grouped.
3. **Select.** Keep a candidate only if it holds beyond this project, has evidence (commit or record), and
   would change a skill: a new rule, a correction, or a missing case.
4. **Dedupe**, in order: lessons in `docs/note/` in any state; lines in the inbox; the target skill's
   current text in the inbox's repo. Covered there: drop it. Contradicts it: keep it as a correction.
5. **Approve.** Show the candidates (rule, evidence, target skill), a one-line count of what was dropped
   and why, and the exact inbox lines. Stop until the owner chooses. None is a valid result.
6. **Write and send**, in this order: lessons as `Proposed` in a topic-named note; inbox line; then
   `Sent (YYYY-MM-DD)`; then the scan point. Lessons the owner rejects are recorded as `Declined` with a
   reason only if they would likely come up again; the scan point covers the rest. Commit by the project's rules.

An interruption between line and `Sent` is caught by the inbox check in step 4. An existing `Proposed`
lesson with no inbox line is shown to the owner, never sent on its own.

## Harvest block written into a project

    <!-- harvest-lessons template harvest-state v1 @1.0.0 -->
    ## Harvest
    - Inbox: `~/…/service-inbox/`
    - Surveyed through: `<commit>` (YYYY-MM-DD)

The path is written with `~`, so a public project does not expose the user's home path.

## Files

| File | Change |
|---|---|
| `skills/harvest-lessons/SKILL.md` | New: the procedure, lesson format, harvest block; `disable-model-invocation: true`; capability `workflow` |
| `skills/harvest-lessons/agents/openai.yaml` | New: `allow_implicit_invocation: false`, the Codex equivalent |
| `skills/harvest-lessons/CHANGELOG.md` | New: 1.0.0 |
| `service-inbox/README.md` | Add the `Sent` state to Writing; triage outcomes replace `Sent` |
| `docs/reference/skill-anatomy.md` | Document `disable-model-invocation` and `agents/openai.yaml` for user-invoked skills (first one here) |
| `docs/reference/glossary.md` | Add: Lesson, Scan point, User-invoked skill |
| `CONTEXT.md`, `README.md`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | List the skill |
| `docs/plan/2026-12-25-harvest-lessons-skill.md`, `docs/plan/BACKLOG.md`, `CHANGELOG.md` | This plan, T50, entry |

No script, no repo-guides change, no ADR (nothing here is expensive to reverse).

## Steps and checks

1. Land this plan in `docs/plan/`, open T50 → the row links the plan.
2. Write the skill → `check_structure.py` passes; `rg` finds no wensdev or home path in it.
3. Update the inbox README and reference docs → `check_structure.py` passes.
4. Dry run on one Rust app (no notes yet), read-only through step 5 → candidates have evidence; the owner judges
   whether they are worth sending.
5. Dedupe run on one local-first client with earlier lessons, read-only → none of the 14 pending lessons or the absorbed ones is proposed again.
6. Full run on a scratch clone with a scratch inbox, then a second run → second run proposes none of the
   first run's lessons; block, `Sent` and line are correct.
7. Fix what 4–6 show, changelog, close T50, one commit `feat(harvest-lessons): 1.0.0 … (T50)`. No push.

Real notes or inbox lines for any project are a separate approval.

## Outcome

Five trial runs, each by a separate agent that had only the skill text:

| Run | Result |
|---|---|
| Rust app, read-only, 105 commits | 13 candidates with evidence; 12 ideas dropped as already covered by a skill |
| Client with earlier lessons, read-only, 199 commits | None of its 45 absorbed and 14 pending lessons proposed again; 7 new candidates |
| Scratch clone, full run, 59 commits | 2 lessons sent, 1 declined, block and inbox line written |
| Same clone, second run | No candidate |
| Same clone, scan point set back, one inbox line removed as after triage | The sent and declined lessons recognized; new candidates postponed as `Proposed`, no line sent |

The first three runs changed the draft: undecided candidates were lost behind the scan point (now written
as `Proposed`), a bare `--since` date missed commits, the inbox line did not fix the path form, partial
coverage was undefined, and the bar for a small fault was too low. The fourth and fifth added the
harvest-commits-only case and the listing of new evidence. The last two edits were not run again.
