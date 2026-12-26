# Plan: inbox triage of 12 lessons (T62–T65)

Status: Shipped (2026-12-26)

Source: five inbox lines from two public projects, sshi (9 lessons) and wenv (3). Every lesson was read at its source.
Outcome: 12 taken in, none declined; two are narrower than asked.

## Checked before planning

| Claim | Result |
|---|---|
| SQLite: processes that open a new database together fail | Reproduced: 8 processes, 25 rounds, 10 s busy timeout. "duplicate column name" 136 times, "database is locked" 23 times |
| The write lock before the version check cures the first error, not the second | Confirmed: 0 and 20. The switch to WAL needs its own retry |
| PowerShell takes U+2018 to U+201B as `'` | Confirmed on Windows PowerShell 5.1 too, which the note left open, and on 7.6 |
| `[ ]` needs `-LiteralPath`, hidden files need `-Force` | Confirmed on both |
| `; exit $LASTEXITCODE` passes the exit code on | Confirmed on 5.1 over SSH. **Every** nested PowerShell needs it. New: after a cmdlet that failed it returns 0 |
| Replacing a hidden or read-only file on Windows | Confirmed: a rename drops Hidden; writing into a hidden file and renaming over a read-only one are refused |
| Release workflow, undo after a save, backups in a loaded folder, parser check | Read in the fixing commits and backlog rows of the two projects; not run again |

## Outcome per lesson

### T62: `wens-dev-principles` 2.6.0

A rule that asks for more than its ID did gets a new ID (Citation Contract), so `files.save-contract` is not stretched to
hold undo, backups and copies.

| Lesson | Becomes | Grade |
|---|---|---|
| sshi state 1 | `debug.tests-off-real-files`: tests get a temporary folder, and the function that finds the default folder fails under test. `cfg!(test)` covers unit tests only; integration tests need the app's own override. The `HOME=<tmpdir>` mistake moves here from `cli.ambient-override` | MUST |
| sshi state 2, times | `files.copy-keeps-time`: where the time decides which copy is newer, a copy carries the time of its source | MUST |
| sshi state 2, attributes | `files.save-contract`, "A rename makes a new file": what mode and owner mean on Windows (Hidden, System, read-only). ID kept, a clarification | – |
| sshi state 3 | `cli.shared-database`: retry the switch to WAL; take the write lock, then read the schema version again | MUST |
| sshi state 4 | `cli.check-output-first`: format, folder and "is it a folder" are checked before any work, dry runs included | SHOULD |
| wenv saving 1 | `files.unsaved-from-disk`: unsaved means different from the bytes last read or written, never a flag in the undo history; an outside change clears the history | MUST |
| wenv saving 2 | `files.backup-elsewhere`: a program keeps backups in its own folder, owner only, not beside a file whose folder may be loaded whole | SHOULD |
| wenv parser 1 | One sentence in `debug.snapshot-before-rule-change`: run every piece through the format's own read-only checker, which shows errors the snapshot already holds. ID kept | – |

Counts: `cli` 10, `debug` 22, `files` 9. Each new ID gets at most one line under Common Mistakes. "Evidence limits" of
`files` is brought up to date.

### T63: `rust-crossplatform-app` 1.3.0

- sshi windows 1–3 become one group, "Driving Windows from another program": output code page (and why not `chcp 65001`),
  the quoting, path and exit-code rules above, objects instead of localized text, `LC_ALL=C` for `sh`, `wmic` may be missing.
- **Restructure:** the Windows section moves out of `platform-practices.md` to a new `references/windows.md`, and the group
  goes there. A TUI or web task then no longer loads it. Existing text moves unchanged.

### T64: `create-release-workflow` 1.5.3 (sshi release 1, narrower than asked)

The generated workflow is not affected: it has no tag input, builds the ref it runs on, and on a branch publishes nothing.
The **audit** is wrong: it passes a manual publish that takes the tag as an input "when its condition checks that input",
which lets through the fault of the lesson. New condition: every job checks out the commit of that tag, and publishing
is off unless ticked. No artifact change.

### T65: `git-workflow` 1.3.2 (sshi release 2, narrower than asked)

One line in §Commit: after the commit, `git status --short`; a leftover that belongs to the change goes into the commit
before the push, because checks run on the working tree and pass without it. Release mode already demands a clean tree.

## Retired or corrected

| What | Why |
|---|---|
| Audit item that accepts a checked tag input | Passes a workflow that builds another commit (T64) |
| `HOME=<tmpdir>` mistake under `cli.ambient-override` | Belongs to the new test rule; moved, not repeated |

Nothing else in the four skills was found out of date in the parts read: the three principle lists, `platform-practices.md`,
the release audit and permissions files, and all of `git-workflow` except `init.md`.

## Tasks

- [x] **T62**, **T63**, **T64**, **T65**: one commit each with skill version, skill changelog, root changelog, backlog row.
- [x] Source projects, one commit each: `Sent` becomes `Absorbed`. Then the five inbox lines go.

## Checks

- `check_structure.py` before each commit; counts in `SKILL.md` equal the index rows; every ID has one grade.
- T63: the moved section is identical to the old text, and no link points to the old place.
- T64: the new audit item, applied by hand, fails the old sshi workflow and passes the current one.

## Not included

- agm keeps its backups beside the original, in the config folder of the tool. Whether any tool loads them was not tested.
  Filed as B89 in agm's backlog.

## Result

All checks passed. The moved Windows text is identical. The new audit item fails sshi's workflow from before its fix
(build job without a `ref`, no publish box) and passes the current one. Added while writing, and run on Windows PowerShell
5.1: `-ErrorAction Stop` makes a failed cmdlet return 1 in spite of `; exit $LASTEXITCODE`; and, also on 7.6, a doubled
U+2018 to U+201B stays inside the string.
