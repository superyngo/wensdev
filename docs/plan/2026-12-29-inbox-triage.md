# Plan: inbox triage of 3 lessons (T76–T77)

Status: Shipped (2026-12-29)

Source: two inbox lines from one public project, wenget (3 lessons). Every lesson was read at its source and in its fixing commit.
Proposed: 3 taken in, none declined; lessons 1 and 2 become one rule.

## Checked before planning

| Claim | Result |
|---|---|
| Two commands on one app folder lose files; one lock per run cures it | Read in wenget `614eb2f` and its test; not run again |
| A closed `flock` stays held while a forked child has the file | **Confirmed on macOS**, which the note left open: refused 40 of 40 times after a close only, 0 of 40 after an unlock before the close. The child was held open for 50 ms on purpose |
| `"%~dp0C:\..."` fails; the absolute path alone works | Read in wenget `e149ae6` and backlog LA-6; not run again, no Windows host used |

## Outcome per lesson

### T76: `wens-dev-principles` 2.7.0 (locks 1 and 2)

New `cli.one-writer`, **MUST**, in §B after `cli.shared-database`: commands that change the same app folder run one at a time.

- One lock, taken at the start and held for the whole run; not one per step. Commands that only read do not take it.
- A command that has to wait says so.
- An operating-system lock, not a "file exists" check: it goes away with the process, so a leftover file blocks nobody.
- Unlock explicitly before closing: a child being started shares an `flock`, and closing alone leaves it held.
- Windows cannot delete an open file: a command that deletes the whole folder waits for the lock, then releases it first.
- Where locking does not work, warn and run unlocked. Not tested on a network file system.
- Test with real processes: hold the lock, see a changing command wait and a reading one finish.

Also one line under Common Mistakes, the index row, the intro sentence, and the count in `SKILL.md`: `cli` 11 (7 MUST / 4 SHOULD).
`cli.shared-database` stays as it is: a database has its own lock, and its two steps are different ones.

### T77: `rust-crossplatform-app` 1.3.1 (windows-scripts 3)

`references/windows.md`, "No user path in the text of a batch file", corrected: `%~dp0` works only on the same drive. For a target on
another drive write the absolute path alone, and accept that form where the program recognizes its own launchers. Double
every `%` in a path that is written. Limit: a non-ASCII absolute path can still be garbled.

## Retired or corrected

The unconditional `%~dp0` advice (T77). Nothing else in the CLI list or `windows.md` was found out of date. Neither skill
needs a split.

## Tasks

- [x] **T76**, **T77**: one commit each with skill version, skill changelog, root changelog, backlog row.
- [x] wenget, one commit: three `Sent` lines become `Absorbed`; lesson 2 also records the macOS result. Then the two inbox lines go.

## Checks

- `check_structure.py` before each commit; the count in `SKILL.md` equals the index rows; every ID has one grade.
- The rule text is compared with the source lessons: no condition lost, nothing claimed that was not tested.
