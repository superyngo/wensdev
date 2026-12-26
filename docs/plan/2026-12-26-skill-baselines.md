# Plan: a repo records which version of a design skill it was checked against (T66, T67)

Status: Shipped (2026-12-26)
Summary: `repo-guides` 5.5.0 records the checked version of each design skill in `CONTEXT.md`; wenmarks and tagy have the table, and sshi is updated and starts at about 7,200 tokens instead of 32,800.

Owner's decisions, 2026-12-26: the table is in `CONTEXT.md`, not a file of its own; `wens-dev-principles` is listed only in a
repo whose design was decided by it; sshi is updated in the same plan.

## The table

```markdown
### Development skills

| Skill | Checked against | Date | Covers here |
|---|---|---|---|
| `taganize-design` | 2.3.0 | 2026-12-23 | Tag model, queries, tag operations |
```

| Point | Rule |
|---|---|
| Listed | A skill whose rules this repo's design follows: if a rule changes, the design must be looked at again. Not audit, debugging or single-task skills. `repo-guides` has its own `Guide:` line |
| Checked against | The version the repo was last checked against, not the last one loaded. A skill first used for a design: the version read then |
| Other values | `markers`: the skill stamps its files, and the version is there. `unknown`: never guessed afterwards. A skill without a version: its commit |
| Newer version | Looked at when the skill is loaded for work in the covered area, and in the documentation audit. MAJOR and MINOR only. Being behind is a note, not a defect |
| Moving the number | Read the changelog entries since, check the covered area, open a backlog row for each gap, then change version and date in the same commit |
| Specs and plans | Name the version they were written under, and keep it (`docs.freeze`) |
| Longer guidance | Stays in `docs/reference/`; the row links it |

`markers` replaces the first idea of leaving such skills out: the wenmarks table also tells an agent which skills to load.

## T66: `repo-guides` 5.5.0, then wenmarks and tagy

MINOR: a new SHOULD, so no repo becomes non-compliant. No ADR: 0009 stands, files written by a skill keep their markers.

| File in `skills/repo-guides/` | Change |
|---|---|
| `references/core/docs.md` | New SHOULD `docs.skill-baseline`, and its reason in one line |
| `references/templates.md` | `context` v4 → v5: the table, between Repo skills and Installed skills |
| `scripts/skeleton.py` | Writes the same empty table |
| `references/procedures.md` | New §Check a newer skill version. §Documentation audit reports rows that are behind. §Update offers the table only to a repo that has a row for it |
| `SKILL.md`, `CHANGELOG.md` | Router row, version, `### Artifacts` |

In wensdev, `scripts/check_structure.py --guide-repo` fails on a `Checked against` value that is not a version, a commit,
`markers` or `unknown`.

| Repo | Rows |
|---|---|
| wenmarks (has the table without versions) | `taganize-design` 2.3.0, 2026-12-23; `rust-crossplatform-app` 1.1.1, 2026-12-17; `ui-design` `markers`; `wens-dev-principles` 2.2.0, 2026-12-23, `sync` rules only. From its changelog and MVP spec, which is not edited |
| tagy | `rust-crossplatform-app`, `tui-components`, `wens-dev-principles`, `ui-design`: all `unknown`, linking `docs/reference/ui-guide.md` |

Both also move to `Guide: repo-guides 5.5.0`. Another session is working in tagy: only the lines of this task are committed.

## T67: sshi to `repo-guides` 5.5.0

`CONTEXT.md` says 5.2.0 and `AGENTS.md` 5.1.1. Done after T66, so it is updated once.

| File | Change |
|---|---|
| `AGENTS.md` | `instructions` v7 → v8: the exemption for required records, the `work` rules in the contradiction line, the `VCS: none` wording. The section "This repo" stays |
| `CONTEXT.md` | `Guide:` line, a `context` marker (it has none), and the reading order: the three latest changelog days and the backlog above Done, not both whole files |
| `docs/plan/BACKLOG.md` | 46 of 56 Done rows move word for word to `BACKLOG-done.md` |

Left out: the `## Skills` section, because sshi has no skill to list, and the host survey. Both are named in the commit.
Today a cold start reads about 32,800 tokens, 22,400 of them the changelog.

## Checks

- `check_structure.py` passes in wensdev, and with `--guide-repo` on wenmarks, tagy and sshi with no note.
- The new check fails on a bad value and passes on each allowed one, in a scratch copy.
- `skeleton.py` on an empty scratch repo gives the v5 table and passes `--guide-repo`.
- sshi: every Done row exists exactly once afterwards, unchanged; `budget.py` before and after.

## Not included

- The other repos: they get the table at their next update.
- Checking wenmarks or tagy against newer skill versions. That is separate work, and may open rows of its own.

## Tasks

- [x] **T66** `repo-guides` 5.5.0 and the check, one commit in wensdev; then one commit each in wenmarks and tagy.
- [x] **T67** sshi, one commit.
- [x] Push wensdev, wenmarks and sshi (approved by the owner 2026-12-26). tagy has unpushed commits of another session, so its push is left to that session.
