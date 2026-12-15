# Documentation — Layout, Templates, and Lifecycle

The recurring failure in long-lived repos is not missing documentation but *ambiguous*
documentation: a plan that half-describes the shipped code, a "context" file that is both
glossary and changelog, an ADR quietly edited to match a later decision. Nobody can tell which
file to trust. The fix is structural — a fixed folder set, one canonical folder, a status line on
every historical document, and an index at every level — so trust is decided by *where* a file
sits, not by reading it. Everything below is the concrete form of
[principles.md](principles.md); copy the templates verbatim and fill in the blanks.

## Directory tree

```
README.md
CHANGELOG.md
CONTEXT.md                          # entry index (principle 1)
LICENSE
docs/
  reference/                        # current behavior only — the source of truth
    README.md
    glossary.md                     # first file created (principle 6)
    KEYMAP.md
    changelog/                      # archived changelog series (principle 18)
      README.md
      v0.x.md
  adr/
    README.md
    0001-jsonschema-crate-for-validation.md
  spec/
    README.md
    2026-09-02-action-menu.md
  plan/
    README.md
    BACKLOG.md                      # the one living backlog, undated (principles 10, 19)
    2026-09-02-action-menu.md       # pairs with the spec by kebab title
  debug/
    README.md
    2026-08-29-drop-index-off-by-one.md
    2026-08-29-drop-index-off-by-one/   # same-basename script directory (principle 11)
      repro.py
      capture.log
  audit/
    README.md
    2026-08-29-dead-code-sweep.md
  note/                             # living topic knowledge, undated (principle 23)
    README.md
    rhel-local-rpm-install.md
  memo/                             # the human's free space, any form (principle 22)
    README.md
    ideas.md
  tmp/                              # scratch, no rules
    <agent>-scratch/                # gitignored probes
      2026-11-19-range-probe/       # one dated directory per task (principle 13)
    archive/
      2026-05.tar.gz
```

Filenames carry the lifecycle: **dated ⇔ frozen snapshot, undated ⇔ living** (principle 10). Every
undated name above — `CONTEXT.md`, `CHANGELOG.md`, the `reference/` and `note/` files, `BACKLOG.md` — is a
document whose content is always current; every dated one is a judgement formed on that day and
frozen. `adr/NNNN-*.md` is the third case: frozen, but sequence-numbered because ADRs are cited
by number.

## Repo initialization

Lay the tree down in the **first commits of the repo**, before the first feature lands
(principle 2). The cost is one commit; the cost of retrofitting is a path migration plus every
citation already written into landed changelog entries and frozen records, which by then cannot
be rewritten except as mechanical path repair (principle 8).

Order matters — each step is depended on by the next:

1. `docs/reference/glossary.md` — **before any code** (principle 6). Written later, the
   identifiers and the docs have already diverged and one of them has to be renamed.
2. The seven folders with their `README.md` index stubs, each carrying its `## In progress`
   section empty (principle 12), `docs/memo/README.md` from its template (principle 22),
   `docs/note/README.md` where the profile expects it (principles 23, 25), plus
   root `CONTEXT.md` from the template above, with its `Profile:` line. Under a profile that
   maps the folder set (principle 25), lay down its mapped layout in place of `spec/`, `plan/`,
   `debug/`, `audit/`, and `docs/plan/BACKLOG.md`, and list each mapped path in `CONTEXT.md`.
3. `CHANGELOG.md` containing only `## [Unreleased]`. Spell that heading exactly — release
   tooling rewrites it and version gates grep for the result (principle 18).
4. **`docs/plan/BACKLOG.md`, created empty on day one** (principle 19). This is the step most
   often skipped and the most expensive to skip: with no backlog, the first follow-up is written
   into `tmp/` or the tail of a debug note, and that path — findings scattered across frozen
   records — persists for as long as the repo does.
5. `docs/adr/0001-*.md` for the first expensive decision, usually the stack or a core dependency
   choice, on the day it is made — if it passes the scope test in §ADR scope (principle 16).
   A choice still expected to change is a `reference/` line instead.
6. `.gitignore` with `docs/tmp/*-scratch/` (principle 13).
7. The agent instruction file, pointing at `CONTEXT.md` and holding conduct only — commands,
   commit rules, release mechanics (principle 3).

Checklist before the first feature commit:

- [ ] The missing-status audit from §Status line prints nothing.
- [ ] Every folder `README.md` exists and every row in it resolves.
- [ ] `CONTEXT.md`'s folder table lists all seven folders and names `BACKLOG.md` as the one live
      tracker.
- [ ] No document outside `docs/` except the root four.

The whole skeleton is worth scripting once, idempotently (create-if-absent, never overwrite), so
that the layout is not a judgement call at hour zero of a new repo.

## Root CONTEXT.md template

```markdown
# CONTEXT

Entry point for all documentation. Root-level files (`README.md`, `CHANGELOG.md`, `LICENSE`)
stay here; everything else lives under `docs/`.

Profile: dev

| Folder | Holds | Canonical? | Lifecycle |
|---|---|---|---|
| [`docs/reference/`](docs/reference/README.md) | Current behavior: glossary, per-subsystem contracts | Yes — the only source of truth | Kept in sync with the code |
| [`docs/adr/`](docs/adr/README.md) | Decisions that were expensive to reach and would be expensive to reverse | No — historical | Never edited; superseded by a new ADR |
| [`docs/spec/`](docs/spec/README.md) | Design records written before implementation | No — historical | Frozen once approved; only `Status:` changes |
| [`docs/plan/`](docs/plan/README.md) | Task-by-task implementation plans derived from a spec | No — historical | Frozen once shipped; only `Status:` changes |
| [`docs/plan/BACKLOG.md`](docs/plan/BACKLOG.md) | The one living tracker of open work, pending verification, external blockers, and watched items | No — live state | Never frozen while anything is open |
| [`docs/debug/`](docs/debug/README.md) | Handoff notes from investigations, with repro scripts | No — historical | Frozen once resolved; only `Status:` changes |
| [`docs/audit/`](docs/audit/README.md) | Point-in-time sweeps for bugs, dead code, inconsistency, plus assessment / verification runs | No — historical | Frozen once findings are addressed; only `Status:` changes |
| [`docs/note/`](docs/note/README.md) | Topic knowledge that holds beyond this repo's own systems: tool and platform behavior, gotchas | Yes — for what it states | Living; corrected in place; one file per topic |
| [`docs/memo/`](docs/memo/README.md) | The human's notes: ideas still forming, loose thinking, background | No — not evidence of behavior | Free-form; edited by people, by agents only on request |
| `docs/tmp/` | Scratch; `<agent>-scratch/` is gitignored | No | Swept at each release: promoted, archived to `tmp/archive/YYYY-MM.tar.gz`, or trashed |

## Reading order

1. [`docs/reference/glossary.md`](docs/reference/glossary.md) — the vocabulary every other file uses.
2. [`docs/reference/README.md`](docs/reference/README.md) — the subsystem map.
3. [`docs/adr/README.md`](docs/adr/README.md) — why the shape is what it is.
4. `CHANGELOG.md` — what changed recently.
5. [`docs/plan/BACKLOG.md`](docs/plan/BACKLOG.md) — what is still open.
```

## Folder README.md templates

### `docs/reference/README.md`

```markdown
# Reference

Current behavior only. Anything historical — a superseded design, a shipped plan, a resolved
investigation — lives in `../spec/`, `../plan/`, `../debug/`, or `../audit/`, not here.

- **[glossary.md](glossary.md)** — canonical vocabulary; read first.
- **[KEYMAP.md](KEYMAP.md)** — keyboard-binding table across surfaces.

Machine-checked: `KEYMAP.md` by `web/keymap-parity.spec.mjs`.

See also [`../adr/`](../adr/README.md) for decision records.
```

### `docs/adr/README.md`

```markdown
# Architecture Decision Records

One file per decision that was expensive to reach and would be expensive to reverse. An ADR
records *why* and which alternatives were rejected; it is a historical record, never edited.
Current behavior lives in [`../reference/`](../reference/README.md).

| # | Decision | Status |
|---|---|---|
| [0001](0001-jsonschema-crate-for-validation.md) | Validation uses the `jsonschema` crate, not a hand-rolled validator | Implemented (2026-08-06) |
| [0002](0002-unified-move-targeting.md) | One move-targeting rule across keyboard, pointer, and touch | Implemented (2026-08-19); §1 superseded by 0003 |
| [0003](0003-drops-resolve-through-slot.md) | Pointer drops resolve through the same slot rule as keyboard paste | Proposed |

Partial supersessions: 0002 §1 superseded by 0003.
```

### `docs/spec/README.md`, `docs/plan/README.md`, `docs/debug/README.md`, `docs/audit/README.md`

One template for all four; replace the H1 and the one-line description.

```markdown
# Specs

Design records written before implementation. Every file here is a historical record: frozen
once approved, dated by when it was written, never rewritten. Current behavior lives in
[`../reference/`](../reference/README.md).

## In progress

- [2026-09-02-action-menu.md](2026-09-02-action-menu.md) — `Draft`

## Landed

| Date | Document | Status |
|---|---|---|
| 2026-08-18 | [2026-08-18-row-state-model.md](2026-08-18-row-state-model.md) | Shipped (2026-08-20) |
| 2026-08-10 | [2026-08-10-inline-menu.md](2026-08-10-inline-menu.md) | Superseded by 2026-09-02-action-menu.md |
```

H1 / description per folder:

| Folder | H1 | Description |
|---|---|---|
| `spec/` | `# Specs` | Design records written before implementation. |
| `plan/` | `# Plans` | Task-by-task implementation plans derived from a spec. |
| `debug/` | `# Debug notes` | Handoff notes from investigations, with repro material. |
| `audit/` | `# Audits` | Point-in-time sweeps for bugs, dead code, and inconsistency. Also assessment and verification runs. |

`plan/README.md` carries one extra line above `## In progress`, because the folder holds the one
file the template's "frozen once approved" sentence does not describe:

```markdown
The living backlog is [BACKLOG.md](BACKLOG.md) — undated, never frozen while work is open.
```

### `docs/memo/README.md`

```markdown
# Memo

Free space for people. Ideas still forming, loose thinking, background — anything worth being
able to find again. Any filename, any structure, any language.

- Not canonical: nothing here describes how the repo behaves. That is `../reference/`.
- Human-owned: agents read or tidy this folder only when asked, and do not write here unasked.
- An idea that matures becomes a spec in `../spec/` or a row in `../plan/BACKLOG.md`; the memo
  stays as written.
```

No file index is required; add one if it helps.

### `docs/note/README.md`

```markdown
# Notes

Living knowledge that would still be true on another system: how a tool, platform, or library
actually behaves. One file per topic, named by the topic, undated. Procedures are not here —
they are steps in `../reference/`, which link the note that explains why.

| Note | Topic |
|---|---|
| [rhel-local-rpm-install.md](rhel-local-rpm-install.md) | Installing local RPMs on RHEL: `dnf install` vs `rpm -U` dependency handling |

- New finding on an existing topic → add it to that file, not a new one.
- No catch-all `lessons-learned.md`. Where each piece of a finding goes: repo-docs 24.
- Every note ends with `## Cases`, linking the dated records where it was learned.
```

A note file:

```markdown
# Installing local RPMs on RHEL

<What the tool does, why, and the trap. Explanation, not steps.>

Procedure: [bcloud-qa.md §5.3](../reference/bcloud-qa.md#53-apply-the-update)

## Cases

- [2026-11-18 kernel CVE patch](../plan/2026-11-18-kernel-cve-patch.md) §3.1 — `rpm -U` left a
  dependency unresolved; switched to `dnf install`.
```

## Where a finding goes

One event usually yields several pieces; route each by its nature (principle 24). Ask the
questions in order for every piece:

| Question | Home | Dev example | Ops example |
|---|---|---|---|
| Still true on another system, host, or project? | `note/<topic>.md`, named by topic | A compiler flag's behavior on Windows | `dnf install` vs `rpm -U` on local RPMs |
| Which command or step will the next person following the procedure need? | Edit that step in `reference/`, link the note | The release checklist step | The patch step in the system runbook |
| True only of specific systems? | `reference/` | This service's port map | One host's broken repo mirror |
| What happened on that day or operation? | The dated `plan/`, `debug/`, or `audit/` record, frozen once closed | The debug record | The maintenance plan's execution log |
| Reverses or corrects an ADR-scope decision (§ADR scope)? | A new ADR, may supersede part of an old one | Changing the persistence format | Changing an approval gate |
| A new term? | `reference/glossary.md` | | |
| Something left to do? | `plan/BACKLOG.md` row | | |

Then link both ways: the record links the note; the note's `## Cases` links the record.

## ADR scope

An ADR passes both tests: expensive to reverse, and meant to stay fixed (principle 16). Anything
else is a `reference/` entry, edited in place.

| Never an ADR | Always an ADR |
|---|---|
| A command, tool choice, step order, schedule, threshold being tuned | Authority and safety gates (who may do what, approval rules) |
| A workaround for a known defect | The documentation system itself (deviations, per principle 15) |
| A choice the profile marks as procedure | Architecture direction; persisted or public contracts |

In development, also weigh the stage and the room left to switch:

| Stage | Room to switch | Record the choice as |
|---|---|---|
| Exploration / prototype | Large — little depends on it | `reference/` line, or a `BACKLOG.md` Watching row with the trigger that would settle it |
| Building toward a first release | Shrinking | ADR only for persisted data formats, public interfaces, security boundaries, and dependencies other code builds on |
| Released / stable | Small — users or data depend on it | ADR for any change to an external contract or a locked-in dependency |

When in doubt, write it in `reference/` first; write the ADR when reversing it has become costly.

## Status line

The second line of every file in `spec/`, `plan/`, `debug/`, `audit/`, immediately after the
H1, is `Status: <value>`. Values are exact strings so they can be grepped:

| Value | Used by | Meaning |
|---|---|---|
| `Draft` | all four | Being written; not yet agreed. |
| `Approved` | spec, plan | Agreed; implementation not started. |
| `In progress` | all four | Work under way. Also the implied status of a file with no `Status:` line. |
| `Shipped (YYYY-MM-DD)` | spec, plan | Landed on the given date. Frozen. |
| `Resolved (YYYY-MM-DD)` | debug, audit, `plan/BACKLOG.md` | Bug fixed / findings addressed (backlog: Open section empty) on the given date. Frozen. |
| `Superseded by <relative path>` | all four | Replaced; the path names the replacement. Frozen. |
| `Abandoned` | all four | Dropped without replacement. Frozen. |

Example file head:

```markdown
# Centralized action menu
Status: Shipped (2026-08-30)
```

Audit for files missing a status line (each is by definition in progress):

```sh
rg --files-without-match '^Status: ' docs/{spec,plan,debug,audit} --max-depth 1 -g '*.md' -g '!README.md'
```

List everything frozen:

```sh
rg -n '^Status: (Shipped|Resolved|Superseded|Abandoned)' docs/{spec,plan,debug,audit} --max-depth 1 -g '*.md'
```

## Glossary entry

Every entry in `docs/reference/glossary.md` uses this shape — bold term with a trailing colon on
its own line, the definition as the next paragraph, and an `_Avoid_:` line. `_Avoid_` is
mandatory even when empty (`_Avoid_: —`) so a reader never wonders whether synonyms were
considered.

```markdown
**Node**:
Any single element in the config tree. The umbrella term for everything the user navigates and
operates on.
_Avoid_: Entry, item.

**Root**:
The single top-of-tree **Node** whose key is the filename. Exactly one Root per open file.
_Avoid_: File header, top node.

**Mutation**:
Any operation that changes the document and is recorded in undo history.
_Avoid_: —
```

Other glossary terms referenced inside a definition are bolded (`**Node**`) so the vocabulary
graph is visible at a glance.

## Script directories

A working-record document may own a directory with the same basename for non-Markdown material:

```
docs/debug/2026-09-02-foo.md
docs/debug/2026-09-02-foo/
  repro.py
  input.toml
  capture.log
```

Checklist:

- [ ] The directory exists only because `2026-09-02-foo.md` exists; no orphan directories.
- [ ] The `.md` links to every file in the directory and says what each is for.
- [ ] Scripts run standalone: standard library only, no repo build step, no import from the
      codebase under test (it will move on; the script must not).
- [ ] The directory freezes when the `.md` does — same `Status:` rule, no later edits.
- [ ] `docs/debug/README.md` lists the `.md` only, never the directory contents.
- [ ] This script is a one-off measurement, not a regression check re-run every release — the
      latter is repo tooling and is not bound by the freeze rule here.

## Scratch shape and task end

Scratch is shaped on the way in and triaged by its author on the way out (principles 13, 14),
so the sweep has little left to guess about.

**Shape.** One directory per task, holding everything the task produced:

```
docs/tmp/claude-scratch/
  2026-11-19-range-probe/
    range_server.py      # opens with: what it is for, how to run it
    fixture.bin
    run.log
```

```python
"""Probe: HTTP server with Range + ETag support; logs each request's Range header.
Usage: python3 range_server.py <file> <port>"""
```

Never write bare, numbered files (`q5.py`, `dt4.toml`, `s1.json`) straight into
`<agent>-scratch/`: nobody can tell later what they were for.

**At task end**, before reporting done, the agent that made the directory routes each piece:

| Piece | Goes to |
|---|---|
| A conclusion someone will cite or re-run | An `audit/` record (principle 14); the scripts and fixtures that back it move into the record's same-basename directory, made self-contained (§Script directories) |
| A check that must be re-run every release | Repo tooling, named in `reference/README.md` (principles 7, 14) |
| Knowledge, a procedure fix, a follow-up | `note/`, the `reference/` step, `BACKLOG.md` (§Where a finding goes) |
| Material about a system another repo owns | That repo's scratch or records, not this one's |
| Everything else | Stays in scratch; state its path in the report |

Checklist:

- [ ] Every file this task wrote is inside one dated task directory.
- [ ] Every script opens with its purpose and how to run it.
- [ ] No conclusion is left only in scratch; the report names the path of whatever stays.

## Sweeping tmp/

Run at each release (principle 13), after the release is cut — or, in a repo with no releases, at
the cadence its profile names (principle 25). Scratch has two halves with
different tools: **tracked** files, which git can restore, and **untracked** files under
`<agent>-scratch/`, which exist only on this disk. Most of what accumulates is the second half.

**1. Inventory.** One line per top-level entry: size, last modification, tracked or not.

```sh
for e in docs/tmp/* docs/tmp/*-scratch/*; do
  case "$e" in docs/tmp/archive|docs/tmp/*-scratch) continue;; esac
  [ -e "$e" ] || continue
  printf '%s\t%s\t%s\t%s\n' "$(du -sh "$e" | cut -f1)" \
    "$(find "$e" -type f -exec stat -f %Sm -t %Y-%m-%d {} + 2>/dev/null | sort | tail -1)" \
    "$([ -n "$(git ls-files "$e" | head -1)" ] && echo tracked || echo untracked)" "$e"
done
find docs/tmp -type d \( -name target -o -name node_modules -o -name .venv -o -name dist \
  -o -name build -o -name __pycache__ \) -prune -exec du -sh {} +
```

(`stat -f %Sm -t` is the macOS form; on Linux use `stat -c %y`.)

**2. Classify** every entry into exactly one class:

| Class | Test | Action |
|---|---|---|
| Promote | Someone will want to cite or re-run it (principle 14), or it holds an open follow-up or reusable knowledge | Write the `audit/` record, `BACKLOG.md` row, `reference/` section, or `note/` topic (principle 23) — or, for a forming idea the human wants kept, move it to `memo/` (principle 22); the scratch copy then becomes Stale |
| Regenerable | A build-output directory from the `find` above, or a clone, mirror, or downloaded page that can be fetched again from a source named in the report | Trash it, keep its sources |
| Backup | A copy of `.git`, `*.orig`, `*-backup*`, or anything kept as a fallback for a live original | Ask the owner, one line per backup; never Stale by age, never archived into git |
| Stale | Not modified for 30 days **and** not referenced from any living document or open working record | Tracked → archive; untracked → trash |
| Live | Everything else | Leave |

**3. Report and stop.** Show the table — entry, size, date, class, proposed action — and wait
for approval. Ask every time; an earlier approval does not carry over to the next sweep.

**4. Execute** only what was approved.

```sh
# Stale, tracked: archive in one commit
mkdir -p docs/tmp/archive
tar -czf docs/tmp/archive/$(date +%Y-%m).tar.gz -C docs/tmp <files and dirs to archive>
git rm -r docs/tmp/<those same files and dirs>
git add docs/tmp/archive
git commit -m "docs: archive tmp/ scratch to tmp/archive/$(date +%Y-%m).tar.gz"

# Stale untracked, and Regenerable: OS trash, recoverable
trash <paths>          # macOS; Linux: gio trash <paths>
```

Checklist:

- [ ] Every entry is in exactly one class, and every Promote entry has landed in its new home
      before its scratch copy is touched.
- [ ] The table was shown and approved in this sweep.
- [ ] Nothing was removed with `rm`; `archive/` itself was not archived.
- [ ] No build-output directory, clone, or backup went into a tarball; no backup was trashed
      without its own approval line.
- [ ] `git check-ignore docs/tmp/<agent>-scratch` succeeds; if not, add `docs/tmp/*-scratch/` to
      `.gitignore`.

## Changelog archiving

Root `CHANGELOG.md` = `[Unreleased]` + the current series. Everything older lives under
`docs/reference/changelog/`, moved **verbatim**: same headings, same ordering, no rewrites, no
summarizing. The move is a documentation change, never a content change.

`docs/reference/changelog/README.md`:

```markdown
# Changelog archives

The root [`CHANGELOG.md`](../../../CHANGELOG.md) carries **`[Unreleased]` plus the current
version series only**. Completed series are moved here verbatim — same format, same ordering,
no edits.

| Archive | Covers |
|---|---|
| [`v0.x.md`](v0.x.md) | v0.2.0 (2026-06-06) … v0.32.0 (2026-09-01) |

**When to archive.** On the first release of a new major series (v2.0.0), move the whole
preceding series into `v1.x.md` here and add a row above. Never archive the series the next tag
belongs to: the release workflow's version-verification job greps the **root** `CHANGELOG.md`
for `## [vX.Y.Z]` and hard-fails the tagged build if it is missing.
```

Checklist for the split commit:

- [ ] Every section of the archived series appears in the archive, byte-identical.
- [ ] Every section of the *current* series is still in the root file — list them before
      committing (`rg -n '^## \[v1\.' CHANGELOG.md`).
- [ ] `CONTEXT.md`'s reading order and `docs/reference/README.md` mention the archive.
- [ ] The rule ("never archive the current series") is written in **both** the archive index and
      the agent instruction file's release section.

## Living backlog record

One file, `docs/plan/BACKLOG.md` — **undated**, because it is a living record and the filename is
what tells a reader so (principle 10) — explicitly exempt from freeze-on-landing. Its `Status:` is
`In progress` until the Open section empties, then `Resolved (YYYY-MM-DD)`.

```markdown
# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted. Evidence is file + symbol, never a line number. `Verified` is the date the row was
last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| F7 | 2026-09-02 | 2026-09-09 | P2 | Diagnostic ring records only host notices | `session/dispatch.rs` `apply()` vs `dispatch()` | S | 16 keystrokes produce ≥16 events |

## Pending verification

Landed, but the check needs a platform or pipeline not available locally.

| Item | Closed by | Verifies when | Fallback |
|---|---|---|---|
| Store manifest accepts the single-`<Application>` shape | `5b4bf5f` | next `publish-msstore` run | revert `5b4bf5f` |

## Awaiting external

Blocked on a person or third party. **Not counted as open** — no amount of local work closes it.

| Item | Blocked on | Ready when |
|---|---|---|
| Play Store channel | account + testers | `publish-play.yml` can run |

## Watching

Known, deliberately not scheduled — each with the reason it is not a defect *yet*, the **trigger**
that would promote it to Open, and the date it was last re-read.

| Item | Why not now | Trigger | Re-read |
|---|---|---|---|
| `taplo` unmaintained upstream | no usable replacement; `rowan` exact-pinned to match | `cargo audit` flags `rowan`/`taplo` | 2026-09-18 |

## Done

| ID | Finding | Closed by |
|---|---|---|
| F12 | `CHANGELOG.md` growth | `9f7c58e` |
```

Rules that make it work:

- **One record, repo-wide.** Frozen audits keep their evidence and point here; a reference doc
  never becomes a de-facto tracker.
- **Re-verify before scheduling.** A row's `Verified` date is when someone last checked it
  against the tree — an older date means re-measure before acting (debug principle 2). Without
  that column a stale row is indistinguishable from a fresh one, and the next sweep re-files work
  that already shipped.
- **An acceptance criterion per row**, so "done" is observable rather than argued.
- **Four states, not two.** Open, Pending verification, Awaiting external, Watching. Collapsing
  them inflates the open count with work nobody can act on, and — worse — a
  landed-but-unverified caveat written as a sentence in a `Done` row is invisible: nothing will
  ever prompt anyone to go back and check it.
- **Watching is a real state**, and every row needs a trigger. Something reproducible but
  deliberately unfixed (a lenient parser both sides agree on, a token gap in one palette) belongs
  there with its reasoning, not in Open where it will be "fixed" into an inconsistency. A row with
  no trigger is not being watched — it is being forgotten in a nicer font.
- **A profile may add a section** for work that is not a finding, such as the `ops` profile's
  `## Recurring` duties. It never adds a fifth state for findings.
- **Watching is also the SSOT for deferred dependency decisions.** A pinned or unmaintained
  dependency's *decision* ("do not migrate now, because…") lives in one row here; the agent
  instruction file keeps only the risk and links to it. Copied into two or three files, the copies
  drift and each one looks authoritative.

## Documentation audit

A periodic sweep of the living documents against the code (principle 21). Structure is the easy
half; accuracy is where the defects are. Run in two passes:

**Pass 1 — structure (mechanical).**

- [ ] Every `.md` under `docs/` appears in its folder `README.md`; every index row resolves.
- [ ] Filenames match `YYYY-MM-DD-kebab.md` / `NNNN-kebab.md`, the only undated exceptions being
      each folder's `README.md` index and the living `plan/BACKLOG.md`; every working record
      has a `Status:` line on line 2 from the fixed value set. Any other undated file in a
      working-record folder, or a dated file that is
      still being edited, means the lifecycle and the filename disagree (principle 10).
- [ ] Links resolve — **and** grep for paths written as inline code spans, which no link
      checker sees:

      ```sh
      rg -n '`docs/[a-z][^`]*`' docs *.md
      ```

- [ ] No file in `reference/` contains a backlog, a "History" section, or a TODO list.
- [ ] Every `note/` file is undated, named by topic, ends with `## Cases`, and holds no
      host-specific procedure; no `lessons-learned`-style catch-all exists (principle 23).

**Pass 2 — accuracy (read the code).**

- [ ] Every count in prose is re-counted (call sites, test suites, catalog keys, table rows), or
      replaced by a symbol name.
- [ ] Every behavior claim is checked against the implementation *and* against the other
      documents that mention it — contradictions between two reference files are the most common
      finding.
- [ ] Features shipped without documentation: diff the changelog's feature entries for the period
      against the reference table of contents.
- [ ] Invariant tests that assert a documented number are re-read; a drifted test asserts the
      drifted doc and hides the same defect twice.
- [ ] The agent instruction file restates nothing from reference (principle 3).

Land the sweep as `docs/audit/YYYY-MM-DD-documentation-audit.md` with the defect list, and fix
the defects in the same commit or the next one — an audit whose findings are not scheduled
becomes another frozen record nobody acts on.
