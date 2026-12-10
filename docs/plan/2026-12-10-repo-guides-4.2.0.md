# Plan: repo-guides 4.2.0 — VCS-optional core, init survey, skill install (T29 phase 1)

Status: Shipped (2026-12-10)

Spec: [`../spec/2026-12-10-repo-guides-work-profile-and-skills.md`](../spec/2026-12-10-repo-guides-work-profile-and-skills.md)
§Phase 1 (Approved). Backlog row: T29. Target: `repo-guides` 4.1.0 → 4.2.0 (MINOR: new SHOULD
rules and procedure steps; no ID retired, so no migration file).

## Scope

In: everything under spec §Phase 1 (Rules, Procedures, Artifacts), the three wensdev ADRs, and
the glossary entries for the phase 1 terms.

Out:
- The `work` profile, `work.*` rules, and the phase 2 terms (Base, External project, Linked repo,
  Pointer file, Adopt): phase 2 (4.3.0).
- Updating other repos (wenlinks `Overrides:`, `Backup:` lines in wenest, macmini-ops,
  pg-shared): each at its own next `update`, as the spec's Impact section says.
- Spec `## Open` items, except where a step below names one.

## Facts checked while planning

- anthropics/skills `skills/{xlsx,docx,pptx,pdf}/LICENSE.txt` are Apache-2.0; `main` is
  `c82f95bc9d46711013adb11f692bcd915f559ce0` (2026-12-04), the pinned ref for those rows.
- `wens-dev-principles` 2.0.2 is on `origin/main` at `9924229`; its folder has no license file,
  so an install copies the repo's root `LICENSE` beside it (`docs.skill-source`).
- `check_guide_repo` has no git-only check today, so `--guide-repo` gains checks and skips none.
- One guide repo has `## Skills` (wenest: one flat table, no `###` headings), and one more has
  `.agents/skills/` without it (sshdr, three skills). A flat table must keep passing.
- wensdev `docs/reference/instruction-file-loading.md` (T20): `.agents/skills/` reaches omp only.
  In Claude Code an installed skill triggers only through the instruction file's pointer to
  `## Skills`, which init step 3 already confirms.

## Tasks

### A. `scripts/check_structure.py` (one commit, before B)

1. `--guide-repo`: a `VCS:` line, when present, is `git` or `none`. A `Backup:` line, when
   present, is not empty.
2. `--guide-repo`: every link in a `## Skills` table (flat, or under `### Repo skills` /
   `### Installed skills`) resolves to `.agents/skills/<name>/SKILL.md`; an installed-skill row
   also has its license file in that folder.
3. Rule count moves from 63 to 70 when B lands; nothing in the script pins the count.

→ verify: `--guide-repo` on wensdev, wenest, sshdr, macmini-ops, and the 24 migrated repos stays
OK; a scratch copy with `VCS: maybe`, an empty `Backup:`, and a broken `## Skills` link fails
with one message each.

### B. `repo-guides` 4.2.0 (one commit)

1. `references/core/conduct.md`: `conduct.task-commit`, `conduct.scratch-not-evidence`, and the
   why line of `conduct.backup-outside-git` gain their `VCS: none` wording (spec table).
2. `references/core/docs.md`: clarify `docs.tmp`, `docs.service-inbox`, and
   `docs.authorization-list`; add `docs.vcs`, `docs.backup-destination`, `docs.workstation`,
   `docs.skill-source` (SHOULD) with why lines.
3. `references/core/classes.md`: the `Outside git` note (decision 26).
4. `references/profiles/dev.md`: `dev.remote`; `ops.md`: `ops.no-remote`; `nest.md`:
   `nest.no-remote` (SHOULD, `Leaves: none`).
5. `references/procedures.md`: §Initialize as Survey → Skeleton → Skills → Backup plus the
   checklist; new §Survey (what it records, what it never does, the privacy rule) pointing to
   `survey.md`; `VCS: none` variants in §Task close, §Update step 5, §Sweep tmp (the snapshot
   class, decision 27), and §Fledge; §Update offers the survey, `VCS:`, `Backup:`, and the
   `## Skills` check.
6. `references/survey.md` (new): the command table, Windows and macOS, read-only, loaded only at
   init and update.
7. `references/skills.md` (new): the token list and the initial rows (dev:
   `wens-dev-principles` @`9924229`; work: `xlsx`, `pdf`, `docx`, `pptx` @`c82f95b`).
8. `references/templates.md`: `context` v2 → v3 (`VCS:`, `Backup:`, `## Skills` with both
   tables); new `workstation` v1; `### Artifacts` lists both for `update`.
9. `scripts/skeleton.py`: `--vcs git|none` (default `git`); `none` skips `.gitignore`;
   writes `VCS:` into `CONTEXT.md`; `--profile` choices unchanged.
10. `SKILL.md`: version 4.2.0; §Capabilities and the reference list name `survey.md` and
    `skills.md`; `CHANGELOG.md` `## [4.2.0]`.
11. wensdev: ADR 0015 VCS-optional core, 0016 init survey and recommended-skill install (staying
    inside ADR 0012: the survey reads the host, never how a skill is deployed), 0017 remote
    policy per profile; `docs/adr/README.md` rows.
12. wensdev `docs/reference/glossary.md`: VCS line, Task snapshot, Backup destination,
    Workstation survey, Recommended skill, Repo skill, Installed skill, as
    `**Term** (repo-guides):`.
13. Root `CHANGELOG.md`, `docs/plan/BACKLOG.md` T29 progress, this plan's `Status:` and its row
    in `docs/plan/README.md`.

→ verify:
- `check_structure.py` prints `repo-guides rules: 70` and `OK`; `--guide-repo` as in A.
- `skeleton.py` on two empty scratch dirs, `--vcs git` and `--vcs none`: the second has no
  `.gitignore` and carries `VCS: none`; both pass `--guide-repo`; a second run creates nothing.
- The macOS column of `survey.md` run on this Mac: each command is read-only, opens no prompt
  (`xcode-select -p` first), and its output fills the `workstation` template.
- A reviewer agent reads the B diff against spec §Phase 1 (`dev.diff-review`).

## Open

- **Windows commands:** no Windows host is reachable from this Mac, so the Windows column of
  `survey.md` ships marked "unverified" until a run on one.
- **Step 3 wording:** spec §Phase 1 init step 3 cites `work.approved-software`, which exists only
  in 4.3.0. 4.2.0 leaves that sentence out and 4.3.0 adds it, so no release cites an unknown ID.
- **Size:** `survey.md` and `skills.md` load only at init and update, so the always-read part of
  the skill grows only by the new rules and procedure lines.
- **Follow-ups found in review (not in this release):** the `instructions` template's pinned
  one-liners for `conduct.task-commit` and `conduct.scratch-not-evidence` give only the git
  reading; add a `VCS: none` suffix at the next `instructions` bump. wensdev's own `Guide:` stays
  at 4.1.0 until its next `update`.
