# Procedures

Each is done when every box is ticked.

## Initialize

In the first commits, before the first feature or operation is recorded:

1. `docs/reference/glossary.md` (`docs.glossary`).
2. The folder set or the profile's layout, each `README.md` stub with an empty `## In progress`.
3. `CONTEXT.md` and the instruction file from [templates.md](templates.md).
4. `CHANGELOG.md` with only `## [Unreleased]`; the empty backlog.
5. `.gitignore` with `docs/tmp/*-scratch/`.

- [ ] `CONTEXT.md` has `Guide:` and one `Profile:`; every folder row resolves.
- [ ] The instruction file pins every MUST conduct rule of core and the profile.
- [ ] Nothing outside `docs/` except root files and the profile's mapped paths.

## Route a finding

Ask in order, for each piece:

| Question | Home |
|---|---|
| True on another system or project? | `note/<topic>.md` |
| A step the next person will need? | Edit that step in `reference/`, link the note |
| True only of specific systems? | `reference/` |
| What happened that day? | The dated record (or nest Event log) |
| Reverses an ADR-scope decision? | A new ADR |
| A new term? | Glossary |
| Left to do? | The backlog |

Then link both ways: the record links the note; the note's `## Cases` links the record.

## Task close

- [ ] Every finding and follow-up is in its file (`conduct.record-now`); paths stated.
- [ ] Scratch triaged: a conclusion is an `audit/` record, a recurring check is tooling, the rest
      stays in one dated task directory whose path is stated (`docs.audit`).
- [ ] Changelog entry under today's `### YYYY-MM-DD`; indexes and affected docs updated.
- [ ] One commit for the task (`conduct.task-close`).

## Sweep tmp

At the profile's cadence. Report and stop; approval every time.

1. **Inventory** each top-level entry under `docs/tmp/` and `docs/tmp/*-scratch/`: size, last
   modified, tracked or not; list build-output directories.
2. **Classify**: Promote (cite or re-run later → land it first), Regenerable (build output,
   re-fetchable clones), Backup (never stale by age; ask per item), Stale (30 days untouched and
   unreferenced), Live.
3. **Report** the table and wait for approval.
4. **Execute** what was approved: tracked Stale → `docs/tmp/archive/YYYY-MM.tar.gz` plus `git rm`
   in one commit; untracked Stale and Regenerable → OS trash (`conduct.no-destroy`).

- [ ] Promote entries landed before their scratch copy moved.
- [ ] No build output or backup in a tarball; nothing removed with `rm`.
- [ ] `git check-ignore docs/tmp/<agent>-scratch` succeeds.

## Lifecycle check

```sh
rg --files-without-match '^Status: ' docs/{spec,plan,debug,audit} --max-depth 1 -g '*.md' -g '!README.md' -g '!BACKLOG.md'
```

- [ ] Every folder `README.md` row agrees with its file's `Status:`.
- [ ] No executed plan reads `Draft`; no evaluation left live after its MOP shipped.
- [ ] No backlog row that reads done sits in Open; IDs are unique.

## Documentation audit

Structure: every file indexed, filenames match their lifecycle, links and inline-code paths
resolve, no History or TODO in reference. Accuracy: re-count counted claims, check behavior claims
against reality and against other documents, diff the changelog against reference. Land it as
`docs/audit/YYYY-MM-DD-documentation-audit.md` and schedule the defects.

## Archive the changelog

Move a completed series (dev) or year (ops, nest) verbatim to `docs/reference/changelog/`, with an
index `README.md`. Never archive the series the next tag belongs to.
