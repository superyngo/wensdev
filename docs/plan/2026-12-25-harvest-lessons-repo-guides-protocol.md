# Plan: harvest-lessons and repo-guides protocol (T51)

Status: Shipped (2026-12-25)
Summary: In a repo on repo-guides, the two skills agree on where lessons, their state and the inbox are recorded, and which gates apply.

## Split

- `harvest-lessons` 1.1.0 owns the format: lesson states, the Harvest block, the inbox line.
- `repo-guides` 5.4.0 owns where and when: routing, gates, the reminder. No new MUST, no migration.
- The owner alone starts `harvest-lessons`; without repo-guides it works as in 1.0.0.

## Gaps closed

| Gap | Closed in |
|---|---|
| An employer base could send company content to an inbox `security.md` does not allow | harvest-lessons, `Profile: work` |
| An untracked inbox was changed without the backup `conduct.backup-outside-git` asks for | repo-guides: one approved appended line is exempt (owner's decision) |
| An outgoing inbox named in `CONTEXT.md` would be triaged by the sending repo | both |
| A repo with `VCS: none` had no scan point | harvest-lessons |
| A lesson for a shared skill had no home when learned | repo-guides §Route a finding |
| Nothing reminded the owner to send lessons | repo-guides §Sweep tmp (owner's decision) |

## Steps and checks

1. Open T51. 2. Edit `repo-guides`. 3. Edit `harvest-lessons`.
4. `check_structure.py`, and blind trials on scratch copies: a dev repo, a `VCS: none` repo, a `work` base
   whose `security.md` does not allow the inbox, a project without repo-guides.
5. Re-pin wensdev to 5.4.0, changelog, close T51, one commit. No push; other repos are not touched.

## Outcome

| Blind trial | Result |
|---|---|
| Dev repo with one `Proposed` lesson | Collected and sent with two new ones |
| `VCS: none`, then a second run | Surveyed by changelog day; the last day read again without a repeat; a rejected candidate recorded as `Declined` |
| `work` base, inbox not allowed, then a second run | Lesson kept as `Proposed` without company data, no line sent; the second run asked nothing and proposed nothing |
| No repo-guides | The new section was not applied; ran as in 1.0.0 |

The first four runs led to: `Declined` for rejects from the last changelog day, reading the inbox again
before writing, and a version stamp that is not fixed. The reminder is skipped when the block reads
`Inbox: none`; that line and the reminder itself were not run in a trial.
