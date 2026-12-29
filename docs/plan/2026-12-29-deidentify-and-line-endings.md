# Plan: lessons without local details, line endings kept, host names out of this repo (T81–T83)
Status: Shipped (2026-12-29)
Summary: `harvest-lessons` 1.2.0 and `repo-guides` 5.12.0 keep local environment details out of lessons; `repo-guides` also keeps a file's line endings; this repo no longer names the owner's Windows hosts.

Source: the owner's rule of 2026-12-29 (`service-inbox/README.md` §Triage), and one inbox line from a private project (1 lesson).
The owner agreed to all three items on 2026-12-29 and asked for this plan.

## Checked before planning

| Claim | Result |
|---|---|
| A text-mode rewrite turns CRLF into LF | True, and `repo-guides` does it itself: `skeleton.py` run on a repo whose `.gitignore` had CRLF rewrote every line to LF, not only the appended one (reproduced on macOS) |
| `repo-guides` says nothing on line endings | True of all its references |
| `harvest-lessons` is where lessons are written | Only in part: in a guide repo, `repo-guides` §Route a finding has the lesson written when it is learned, before any harvest. Both need the rule |
| Host names stand only in `docs/reference/README.md` | No: one of them also stands in two landed plans and two Done rows |

## T81: `harvest-lessons` 1.2.0, `repo-guides` §Route a finding

- **`harvest-lessons` §Lesson:** lessons hold no concrete detail of a local environment (host, user or account names, machine
  paths, addresses) and no name of another private repo; say it generically, "a Windows host". May stay: names of public
  repos, made-up examples, commit and record IDs. The inbox line keeps its project name and note path, and the Harvest block
  its inbox path, because both are needed to find the file.
- **`harvest-lessons` step 4:** a lesson already `Proposed` is checked for this before it is sent.
- **`repo-guides` §Route a finding**, lesson row: one clause with the same limit.

## T82: `repo-guides` 5.12.0, line endings

- **§Update step 5:** a scripted restamp or changelog entry keeps each file's line endings (in Python, `newline=""` on both
  read and write, new lines with the file's own ending). Before the commit, `git diff --numstat` shows only the lines meant;
  with `VCS: none`, compare with the snapshot. One line in the checklist.
- **`scripts/skeleton.py`:** the `.gitignore` append keeps the existing bytes and uses the file's own line ending. No other
  write in the script touches an existing file.
- MINOR: no MUST and no template changes; one version for T81 and T82.

## T83: host names

- New `~/.config/repo-guides/windows-check-hosts.md`: which two hosts, 32- or 64-bit, ask the owner before writing or
  installing, link to the node inventory. One row for it in `index.md`, backed up first.
- `docs/reference/README.md` §Windows hosts for checks: no names; points to the host index.
- Left as they are: the landed plans (`docs.freeze`) and the Done rows. Git history keeps the old text as well; rewriting it
  is not proposed.

## Tasks

- [x] T81 and T82, one commit: both skills with versions and changelogs, `CONTEXT.md` and the `AGENTS.md` restamp, root changelog, backlog.
- [x] T83, one commit; the two files outside git first.
- [x] Source project, one commit there: the lesson's `Sent` becomes `Absorbed`. Then the inbox line goes, after a backup.
- [x] Push: approved by the owner with the plan, 2026-12-29, both repos.

## Checks

- `skeleton.py` on four scratch repos: `.gitignore` with CRLF, with LF, without a final newline, and absent. Existing bytes
  unchanged, the new line in the same ending; a second run changes nothing.
- `check_structure.py`, also with `--guide-repo .`, before each commit.
- The new text read against the source lesson: no condition lost.
- `docs/reference/` names no host; the new file is reachable from the index.
