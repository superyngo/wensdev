# Plan: wens-dev-principles 2.4.0 — typed text, dialogs, keys, verification (T45)

Status: Shipped (2026-12-23)
Summary: Eleven new principles and a deep reference on typed text, from one local-first client's
lessons; no existing ID or grade changed.

Backlog row: T45. Source: lessons 3–11 and 17–23 of one local-first client, plus one finding from the
same day (24).

## Outcome per lesson

| Lesson | Goes to | Grade | Change to the lesson |
|---|---|---|---|
| 3–6 typed text | new `ui.typed-text-survives` + new deep reference `ui/typed-text.md` | MUST | Proposed as a link from `ui.keep-work`; that ID covers failures only. Leaving, moving and syncing are not failures, so this is a stricter rule and needs its own ID |
| 7 no redraw during a press | `pointer-ui-gotchas.md` item 22 | – | as proposed |
| 8 drag source redrawn | `pointer-ui-gotchas.md` item 23 | – | as proposed; says that the source-node listener was not tested |
| 9 dialog nobody asked for | new `ui.unasked-dialog` | MUST | "Space, Enter and Esc do nothing" is one way to do it. The rule: a key typed for something else never answers the dialog. Esc may close it when closing loses nothing. Named as an exception in `ui.global-keys` |
| 10 keys follow focus | new `ui.keys-follow-focus` | MUST | New ID, not an extension of `ui.focus-visible` (stricter). Worded on the *visible* focus, which also explains the mouse-click case |
| 11 control moves on empty list | new `ui.controls-stay-put` | CONSIDER | one small case, so no higher |
| 17 dialog holds its subject | new `ui.dialog-owns-subject` | MUST | as proposed |
| 18 failed start | new `ui.start-failure`, section G | SHOULD | web and wasm only |
| 19 ship the tested build | new `debug.ship-tested-build`, section D | SHOULD | no `deliver` domain for one rule |
| 20 security policy in tests | inside `debug.ship-tested-build` | – | no own ID: same rule, the tested artifact equals the served one |
| 21 test seen failing | new `debug.test-seen-failing` | MUST | only for a regression test of a fixed defect; without an old build, remove the fix and watch it fail. `perf.ceiling-fails` stays SHOULD and points here |
| 22 fix the class | new `debug.enumerate-siblings` | SHOULD | bounded against `debug.record-not-bundle`: same cause = same fix, other cause = recorded. A wider diagnosis does not widen the approved work |
| 23 flaky test | new `debug.flaky-is-a-finding` | SHOULD | adds a second case: a fixed 250 ms wait failed when the app rightly made two more requests |
| 24 (new) a write that waited | new `sync.recheck-after-wait` | MUST | not in the source note yet. A check made before a wait (rate limit, offline, sleep, the client's own queue) is out of date when the write goes out: check again |

11 new IDs, none changed or retired: `ui` 26 → 32, `debug` 13 → 17, `sync` 9 → 10.

## Tasks

1. `references/ui/typed-text.md` (new): close on acceptance; one guard where all moves pass, and the
   causes that are not gestures; a draft belongs to one record; debounced input is state; tests.
2. `references/ui/principles.md`, `references/ui/pointer-ui-gotchas.md`,
   `references/debug/principles.md`, `references/sync/principles.md`: the entries above with index
   rows and Common Mistakes; pointers in `ui.keep-work`, `ui.global-keys`, `perf.ceiling-fails`.
3. `SKILL.md`: version 2.4.0, counts, UI Deep References row. "Thirteen shipped bug classes" → fourteen
   (the case library already has 14).
4. Skill and root `CHANGELOG.md`; BACKLOG T45 to Done; plan file.
5. Commit and push.
6. Source project, separate commit: write lesson 24, set `Absorbed` lines. Then remove the inbox line.

Out of scope: tag lessons 15–21, the release-workflow inbox line, code changes in any project.

## Checks

- `uv run --no-python-downloads scripts/check_structure.py` passes.
- Each new ID has the same grade in the index and the body; `SKILL.md` counts equal the index rows.
- No private project name or its backlog IDs in the tracked files.
- Read-only audit of the source client against the 11 new IDs, to show that the wording can be checked.
  Findings are reported, not fixed.

## Decisions

Owner, 2026-12-23: the plan as proposed, with lesson 24.

## Outcome

The read-only audit of the source client changed three wordings:

| Principle | What the audit showed | Change |
|---|---|---|
| `sync.recheck-after-wait` | The client rechecks after more than 2 s; "any wait" would also count ordinary pacing | A written limit of a second or two |
| `debug.flaky-is-a-finding` | Many tests assert that nothing happened, where no condition exists to wait for | Says what to do for such a test |
| `ui.keys-follow-focus` | The visible focus ring cannot tell a mouse click from Tab | Remember which one moved the focus |

One finding in the client: some browser tests still wait a fixed time before a result they expect,
against `debug.flaky-is-a-finding`. None of them fails now.
