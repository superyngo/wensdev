# Backlog
Status: In progress

The one living record of open work. Rows move to Done with the commit that closed them and are
never deleted; Done keeps the 10 most recent rows and older ones move verbatim to
[BACKLOG-done.md](BACKLOG-done.md). Evidence is file + symbol, never a line number. `Verified`
is the date the row was last checked against the tree — not when it was opened.

## Open

| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |
|---|---|---|---|---|---|---|---|
| T57 | 2026-12-25 | 2026-12-25 | P2 | `git-workflow` loads every mode for a plain commit; its release mode merges before it fetches, and the rebase then drops the merge commit | `skills/git-workflow/SKILL.md` §R.1, §R.3; reproduced in a throwaway repo | M | Plan [2026-12-25-slim-release-skills.md](2026-12-25-slim-release-skills.md): its checks pass; waits for the owner's approval |
| T58 | 2026-12-25 | 2026-12-25 | P2 | `create-release-workflow` loads audit, update and debug for every use; retagging has no commit ID, and the dry run is not described | `skills/create-release-workflow/SKILL.md` §Diagnosing, §Release Metadata | M | Plan [2026-12-25-slim-release-skills.md](2026-12-25-slim-release-skills.md): its checks pass; waits for the owner's approval |
| T59 | 2026-12-25 | 2026-12-25 | P2 | `publishing-platform-stores` repeats its core pattern in §Common Mistakes, has no gate template, and pins actions by tag | `skills/publishing-platform-stores/SKILL.md` | M | Plan [2026-12-25-slim-release-skills.md](2026-12-25-slim-release-skills.md): its checks pass; waits for the owner's approval |

## Pending verification

| ID | Landed | Commit | Verify how | Acceptance |
|---|---|---|---|---|
| T53 | 2026-12-25 | The commit that adds this row | Run a generated `release` v4 by `workflow_dispatch`, then a tagged release, one project private | Every leg builds with read-only permissions; the publish job creates the release |
| T52 | 2026-12-25 | The commit that adds this row | Register both trusted publishers for a real extension, then run `publish-vscode` v2; run one artifact store workflow with a `run_id` of another run | Both stores show the new version with no publishing secret set; the artifact is found |
| T48 | 2026-12-23 | The commit that adds this row | Run a generated `release.yml` by `workflow_dispatch`; run `publish-chrome` v3 with `publish: false` on a real item | The dry run builds every target; the Chrome upload succeeds through API v2 |

## Awaiting external

| ID | Waiting on | Since | Next check | Acceptance |
|---|---|---|---|---|

## Watching

| Item | Why not now | Trigger | Re-read |
|---|---|---|---|
| `tui-components/references/ecosystem.md` versions | Checked 2026-10-12 against ratatui 0.30; latest stable is still 0.30.2 on 2026-12-09, 0.31 unreleased | ratatui 0.31 or 1.0 release | 2026-12-09 |
| T22 lab overlay stack: `wens-tui-kit` has no overlay stack; the lab keeps one `Option<Overlay>` slot (wens-tui-lab `src/app.rs` `App::overlay`, `Overlay`), split out of T2 | No overlay nests yet (contracts C3: a `Vec` only when nesting is real); owner 2026-12-10: TUI work is not being pushed now | An overlay opens over another (e.g. a menu item opening a confirm that Esc returns from); then the kit gains the stack, Esc peels one layer, focus returns to the opener | 2026-12-10 |

## Done

| ID | Finding | Closed by |
|---|---|---|
| T56 | Platform traps, key chords in dialogs and colour roles are missing from `rust-crossplatform-app`, `tui-components` and `ui-design` | `rust-crossplatform-app` 1.2.0, `tui-components` 1.6.0, `ui-design` 1.2.0 per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md) §Other skills; 14 inbox lines removed, lesson states set in the five source projects; verified 2026-12-25: the chord helper compiles and passes six modifier cases, the scaffold builds, contrast computed, `check_structure.py` OK |
| T55 | Lessons on user-owned files, failed lookups, sync recovery and test design have no home in `wens-dev-principles`; three of its rules contradict the owner's own tools | `wens-dev-principles` 2.5.0 per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md): new `files` domain (6 IDs) and 13 IDs in `cli`, `ui`, `sync`, `debug`; R15–R17 relaxed; verified 2026-12-25: index and body grades agree for all 101 IDs, every cited ID exists, `check_structure.py` OK |
| T54 | `git-workflow` commits with `git add -A`, pushes all tags, tags in the same step as the commit, and writes an unchecked privacy claim | `git-workflow` 1.2.0 per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md) R11–R14; verified 2026-12-25: `check_structure.py` OK, text only |
| T53 | `create-release-workflow` asks for workflow-wide write permissions, mutable pins, no test job, and gnu builds whose glibc floor moves with `ubuntu-latest` | `create-release-workflow` 1.4.0 (`references/permissions-and-pins.md`, artifact `release` v4) per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md) R7–R10; verified 2026-12-25: skeleton passes `actionlint`, an aarch64 build on Ubuntu 22.04 needs glibc 2.34 and starts on Debian 12, the check step rejects binaries that need 2.39; not yet run in a real release |
| T52 | `publishing-platform-stores` teaches a Marketplace PAT that stops on 2027-01-27, downloads artifacts of another run without a token, and has out-of-date Obsidian, Edge and Firefox steps | `publishing-platform-stores` 1.3.0 per plan [2026-12-25-inbox-triage-and-retirements.md](2026-12-25-inbox-triage-and-retirements.md) R1–R6; verified 2026-12-25: all 12 workflow snippets parse and pass `actionlint` (one project-defined input aside), `check_structure.py` OK; not run against a store, see Pending verification |
| T51 | `harvest-lessons` and `repo-guides` did not agree on lesson routing, the outgoing inbox, backups, `VCS: none` and the `work` data boundary | `harvest-lessons` 1.1.0 and `repo-guides` 5.4.0 per plan [2026-12-25-harvest-lessons-repo-guides-protocol.md](2026-12-25-harvest-lessons-repo-guides-protocol.md); verified 2026-12-25: six blind runs over four kinds of project, `check_structure.py` OK |
| T50 | Turning a project's experience into lessons and sending them to `service-inbox/` was done by hand, and nothing marked a lesson as sent or a commit as already judged | `harvest-lessons` 1.0.0 per plan [2026-12-25-harvest-lessons-skill.md](2026-12-25-harvest-lessons-skill.md); `service-inbox/README.md` gains the `Sent` state; verified 2026-12-25: five trial runs, no lesson proposed twice, `check_structure.py` OK |
| T49 | Prompt-audit leftovers: a suggested `to-spec` skill that does not exist, an old `wens-dev-principles` pin, a fixed version in the `Guide:` example, a personal path in a `skeleton.py` message | `slow-down` 1.0.3, `repo-guides` 5.3.1 (owner 2026-12-23: fix as suggested); `check_structure.py` OK, `skeleton.py --profile nest` message run |
| T48 | A prompt audit of the 12 skills found stale facts and contradictions: dry runs that built nothing, a Chrome workflow on an ended API, two MUST rules that could not both be followed | Nine skill versions listed in the repo `CHANGELOG.md`, 2026-12-23; owner decisions: required records need no approval, short pty tests allowed, a separate reviewer only for large or high-risk diffs; `check_structure.py` OK; workflows not yet run, see Pending verification |
| T47 | A generated release workflow could show the commit message as the Release text on a green run, and `git tag -a -m` dropped `#` headings from the notes | `create-release-workflow` 1.2.0 (`references/release-notes.md`, artifact `release` v2) and `git-workflow` 1.1.0 per plan [2026-12-23-release-notes-from-tag.md](2026-12-23-release-notes-from-tag.md); verified 2026-12-23: the step run in simulated checkouts, `check_structure.py` OK; not yet run in a real release |
