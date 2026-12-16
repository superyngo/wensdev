# Core: lifecycle classes

The closed list. Every folder or file a profile lays out has exactly one class, and the class
carries its rules. Conduct rules name these exact strings in `Leaves:`; the reverse index (which
rules write each class) is derived by `scripts/check_structure.py`, not kept by hand.

| Class | Default home | Rules |
|---|---|---|
| Living canonical | `reference/`, `note/`, `CONTEXT.md` | Current state only, corrected in place (`docs.reference-current`) |
| Living tracker | `plan/BACKLOG.md`, `plan/BACKLOG-done.md` | Rows in sections, moved to Done, never deleted; old Done rows move to `BACKLOG-done.md`; a roll-up only links into trackers (`docs.backlog`, `docs.backlog-archive`) |
| Working record | `spec/`, `plan/`, `debug/`, `audit/` | Dated, `Status:` on line 2, frozen on landing, indexed (`docs.freeze`, `docs.status-line`) |
| Event log | — | Written after an event; dated, frozen on write, no `Status:`; the date-sorted listing is the index |
| Decision | `adr/` | Numbered, never edited, only superseded, listed with status (`docs.adr-scope`, `docs.adr-index`) |
| Capture queue | `service-inbox/` | A living list emptied into other classes; an item leaves when filed; its Layout row states whether it is tracked in git (`docs.service-inbox`) |
| Scratch | `tmp/` | `docs.tmp` |
| Human-owned | `memo/` | `docs.memo` |
| Outside git | — | Not committed; `CONTEXT.md` names where it is kept and how it is backed up. With `VCS: none`, the class still marks material that is not a document, stored and backed up as `CONTEXT.md` names; task snapshots skip it |
