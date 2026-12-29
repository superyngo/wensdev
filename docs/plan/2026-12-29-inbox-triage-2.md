# Plan: inbox triage of 4 lessons (T79–T80)
Status: Shipped (2026-12-29)
Summary: `taganize-design` 3.0.0 requires one view with stacked filters; `repo-guides` 5.11.0 says where a message git cannot hold goes.

Source: two inbox lines from one public project, wenmarks: `docs/note/tag-organizer-ux.md` lessons 22–24 and
`docs/note/messages-outside-git.md` lesson 1. Proposed: all 4 taken in, two of them changed.

## Checked before planning

| Claim | Result |
|---|---|
| 22: one view replaced two, on desktop and phone | Read in its ADR 0008, its spec and `a097f4c`, `b5f6f94`; the app was not run |
| 22: the counts of each part leave out its own selection | **Not for keywords.** Its spec §2 counts keywords within the whole result; the tree and the collections leave out their own choice |
| 22: a saved query keeps every part in force | **Not the collection**, by its spec §5 |
| 23: a line gives the subtree total, only the user changes the switch | Read in its spec §2 |
| 24: three faults with a tag named `I/O`, and the probe misses them | Read in `c97caa0`, `2b3da71` and its D136, D137; `audit.md` probes only the tree and a query |
| Messages: no rule covers one for later agents of the same repo or host | True of `docs.service-inbox`, `docs.host-index` and procedures §Route a finding |
| Messages: the short-lived case has no example | It has one: this repo is public and `dev`, and keeps an untracked `service-inbox/` for this reason |

Evidence is one owner, and the one view went live the same day. The draft therefore proposed to allow both layouts.
**Owner, 2026-12-29: one view is required; the rest approved; push wensdev and wenmarks when done.** An app with two
views then no longer complies, so the version is 3.0.0 with a migration file, not 2.4.0 (ADR 0009).

## T79: `taganize-design` 3.0.0

- **`view.primary`** (stays MUST, changed). Required: one view, where the tree and the keyword list filter one list together; both computed
  from the trie, no compound tag in the list. On a small screen the parts may open one at a time. Free: whether the box takes
  query text or plain text. Agents keep the full query grammar.
- **Details of the one view** (`view.filtered-tree` for the counts, else `interface.md`, ungraded):
  - the list is place AND keywords AND text; clearing the filters keeps the place
  - tree counts leave out the selected place; keyword counts are within the whole result; the selected place and its
    ancestors stay at 0
  - keywords in three groups: must, any, exclude
  - a tag chip always opens its place
  - cost: fragments and a second OR group can no longer be typed
- **`view.saved-query`**: keeps every part of the filter in force (place and text too), not only the query text. A place that is gone is marked
  and matches nothing, never more. A query of keywords alone is stored as before.
- **`view.subtree-mode`**: only the user changes the switch. In direct mode, when a filter matches more below than is listed,
  a line says how many and offers to list them. `view.leaf-placement` only links to it, so its MUST does not grow.
- **`path.escape`**: one sentence, interface code carries the stored path or node ID and never cuts or joins a path by `/`. The probe
  gains a breadcrumb click, a drop on that crumb, the remove button's label, and a drop of a top-level tag on root.
- Follow-ups in the same skill: doctrine and rule table in `SKILL.md`; `interface.md` §Three layers, §Node view (chip), §Saved queries,
  §Field evidence; the `audit.md` probes; `query.md` intro.

## T80: `repo-guides` 5.11.0

Procedures §Route a finding gains one question, "Must a later agent know it, but git cannot hold it?", with two homes:

- **Ends once acted on:** a line in this repo's own `service-inbox/`. It leaves when done; `conduct.service-inbox` already has it read at
  session start.
- **Lasting:** a document of the private repo that owns the fact, else a file beside the host index with a row in `index.md`.

With it: `docs.service-inbox` names such messages beside those of services; `docs.host-index` says what to do when no repo owns the
fact; the `dev` layout lists `service-inbox/` as optional, as `ops` does. Never scratch, never a secret. Both places are on one
machine without a git backup, and the text says so. A write beside the index still needs approval and a backup.
MINOR: optional homes only, no MUST changed, no template change, no migration.

## Retired or corrected

The two-view requirement, and "stores the query text" as the whole of a saved query. Neither skill needs a split.

## Tasks

- [x] **T79**, **T80**: one commit each with skill version, skill changelog, root changelog, backlog row.
- [x] wenmarks, one commit: four `Sent` lines become `Absorbed`, lesson 22 corrects its sentence on counts. Then the two
  inbox lines go.

## Checks

- `check_structure.py` before each commit, and with `--guide-repo .`; `scripts/taganize.py` self-test for T79.
- Old and new rule text compared: no condition lost; the only MUSTs that ask more are `view.primary` and the `path.escape` sentence.
- The new `view.*` text read against wenmarks (one view): compliant.
