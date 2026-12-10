# Plan: repo-guides 4.3.0 — the `work` profile (T29 phase 2)

Status: Shipped (2026-12-10)

Spec: [`../spec/2026-12-10-repo-guides-work-profile-and-skills.md`](../spec/2026-12-10-repo-guides-work-profile-and-skills.md)
§Phase 2 (Approved). Backlog row: T29. Target: `repo-guides` 4.2.0 → 4.3.0 (MINOR: a new profile;
its MUST rules bind only repos that declare `Profile: work`, and none does yet, so no migration
file).

## Scope

In: everything under spec §Phase 2 (Layout, Conduct, Cadences, Decision scope, Procedures,
Artifacts), decision 1 (drop the real-repo prerequisite), the init step 3 sentence deferred from
4.2.0 (`work.approved-software`), the wensdev ADR, and the glossary entries for the phase 2 terms
(Base, External project, Linked repo, Pointer file, Adopt).

Out:
- The three capability skills (`local-resources`, `office-automation`, `outlook-ops`): phase 3.
  `work.load-skill` names them only as "the recommended source" until they exist.
- Fledging a project to its own repo, Office files under git, survey re-run frequency, `@`
  imports with Windows paths: they stay in the profile's `## Open`.
- A real `work` base on the company machine: the owner builds it with `init` after release.

## Facts checked while planning

- `skeleton.py` lays down only `docs/<folder>/README.md` rows from a profile's Layout table and
  skips rows with `<` or "optional". The `work` Layout has root paths (`NOW.md`,
  `service-inbox/`, `projects/README.md`) and `docs/reference/…` files, so `--profile work` needs
  its own branch, not the generic loop.
- `nest` has no skeleton; its message and three docs cite "one real repo's practice"
  (`SKILL.md` §Extending, `profiles/README.md` §Adding a profile, `procedures.md` §Initialize,
  `skeleton.py`): four places, the spec counts three (the script message is the fourth).
- `check_structure.py` `REQUIRED_PROFILE` already checks every profile in the registry for
  Applies when → Layout → Conduct; a registry row is enough for `work.md` to be checked. Rule
  count moves from 70 to 86 (16 `work.*` rows).
- `skeleton.py` `profile_rules()` pins MUST rows matching `[a-z]+\.[a-z-]+`; all five `work`
  MUST IDs match.
- Claude Code 2.1.340 is installed here, so the pointer acceptance (§Adopt loads the base through
  `@<base>/AGENTS.md`) can run on this Mac, including a base path with a space.

## Tasks

### A. `scripts/check_structure.py` (one commit, before B)

1. `--guide-repo`, `Profile: work` only: every `projects/*/README.md` has a `Location:` line whose
   value is `base` or an absolute path (`/…`, `~/…`, or `X:\…`/`X:/…`).
2. Nothing else: the profile-section check is already generic.

→ verify: the 29 guide repos stay OK (none is `work`); a scratch `work` repo with one project
missing `Location:` and one with `Location: somewhere` fails with one message each, and passes
once fixed.

### B. `repo-guides` 4.3.0 (one commit)

1. `references/profiles/work.md` (new): Applies when, Layout, Conduct (the 16 rows of the spec
   table), Cadences, Decision scope, Changelog & commits, Mistakes, Open, per the spec text.
   The learning-loop paragraph goes under Layout, as nest's Fledging paragraph does.
2. `references/profiles/README.md`: the `work` row; §Adding a profile drops "Build it from one real
   repo's practice" and says a new profile states its unproven points in `## Open` (decision 1).
3. `SKILL.md`: version 4.3.0; §Extending loses the real-repo clause; §Capabilities names `work` in
   init; Find-the-rule rows for §New project and §Adopt.
4. `references/procedures.md`:
   - §Initialize: the nest note drops its real-repo reason; the Skills phase gains the deferred
     sentence (in `work`, each install also passes `work.approved-software`); a `work` note: the
     base path follows `work.base-local`, judged from the survey's sync-folder line, and
     `security.md` is filled with the owner before the Skills phase.
   - New §New project and §Adopt (spec text, steps 1–3 and 1–6), with a line that nest may use
     Adopt later (decision 19).
   - §Documentation audit gains the location check (decision 28), report only.
5. `references/templates.md`: new `project-readme` v1, `playbook` v1, `pointer` v1 (AGENTS.md
   prose plus `@<base>/AGENTS.md`, CLAUDE.md `@AGENTS.md`), each with its marker; `### Artifacts`
   in the changelog lists them.
6. `scripts/skeleton.py`: `--profile work` (with `--vcs`). It writes `NOW.md`,
   `service-inbox/README.md` (plus its `.gitignore` lines with git), `projects/README.md`,
   `docs/reference/playbooks/{research-report,event-plan,product-design}.md` from the `playbook`
   template, `docs/reference/resources/README.md`, `docs/reference/security.md` (stub; see Open),
   `docs/note/README.md`, and the core files (`CONTEXT.md` with the work rows, `AGENTS.md` with the
   five `work` MUST pins, `CLAUDE.md`, `CHANGELOG.md`, glossary, `docs/plan/BACKLOG.md` for work on
   the base itself). The nest message loses its real-repo reason.
7. `CHANGELOG.md` (skill) `## [4.3.0]` with `### Artifacts`.
8. wensdev: ADR 0018 "the `work` profile, built without a real repo" (decision 1, with what stays
   unproven); `docs/adr/README.md` row.
9. wensdev `docs/reference/glossary.md`: Base, External project, Linked repo, Pointer file, Adopt,
   as `**Term** (repo-guides):`.
10. Root `CHANGELOG.md`, BACKLOG T29 progress, this plan's `Status:` and its row in
    `docs/plan/README.md`.

→ verify:
- `check_structure.py` prints `repo-guides rules: 86` and `OK`; the 29 guide repos stay OK.
- `skeleton.py --profile work` on empty scratch dirs, `--vcs git` and `--vcs none`: both pass
  `--guide-repo`; a second run creates nothing; `AGENTS.md` pins the five `work` MUSTs.
- §Adopt on a scratch folder outside the scratch base, with a space in the base path: the
  pointer is written from the template; `claude` started in that folder, after approving the
  external import, answers a question only the base's `CONTEXT.md` can answer. A second scratch
  folder with an existing `AGENTS.md` is left byte-identical.
- A reviewer agent reads the B diff against spec §Phase 2 (`dev.diff-review`).

## Open (owner decided 2026-12-10: all three as recommended)

1. **Playbook seeds:** the spec says the three playbooks are "seeded". Recommended: the
   `playbook` template plus 4–6 stage names per type (no checklists, no pitfalls), so the learning
   loop fills them from real projects. Alternative: full drafts now, written without a project to
   learn from.
2. **`security.md` template:** the spec's artifact list has no template for it, yet four MUST
   rules read it. Recommended: a `security` v1 template (Source links, Data classes and labels,
   Approved tools, Approved services, Approved remotes, Standing deletions: none), and init asks
   the owner to fill it before the Skills phase. Alternative: a one-line stub, filled when first
   needed.
3. **`NOW.md` template:** nest has none; `work` adds `## Recurring`. Recommended: skeleton writes it
   inline (as `scripts/README.md` is), no template marker.

## Results

- §Adopt check on this Mac (Claude Code 2.1.340), base path with spaces: the pointer's
  escaped-space import resolved to the base `AGENTS.md`. `claude -p` in the folder skipped it
  (no prompt); after "Yes, allow external imports" in an interactive session, the base's codeword
  was answered, and `claude -p` loaded it from then on. Recorded in procedures §Adopt step 5 and
  profiles/work.md `## Open`.
- The "existing `AGENTS.md` left untouched" check is agent conduct in §Adopt step 4; no script
  writes pointer files, so there is nothing to run for it.
- Review (`dev.diff-review`) fixes applied: by-hand init step 6 for `work`, `projects/*/files/`
  ignored with git, §Adopt adds the index row (no `CONTEXT.md` path index), the spec's two-step
  install wording, `work` named in the skill description and wensdev docs, and five nits.
- **Open for the owner:** user-level instructions can still override the five `work` MUST rules;
  the stricter-applies exception list (SKILL.md, `instructions` template) names only
  `conduct.no-destroy`, `conduct.no-secrets`, `conduct.backup-outside-git`, `ops.remote-gate`.
  Adding the `work` MUSTs needs an `instructions` bump and an ADR 0012 note; not in this release.
