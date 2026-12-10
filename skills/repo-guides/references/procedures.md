# Procedures

Each is done when every box is ticked.

## Initialize

In the first commits, before the first feature or operation is recorded. `dev` and `ops`:
`uv run --python 3.14 python3 <skill dir>/scripts/skeleton.py <repo> --profile dev|ops` lays
down steps 1-5 below, create-if-absent — safe to run again, and to run after hand-editing some
of it. `nest` is not scripted (built from one real repo's practice; see profiles/nest.md).

1. `docs/reference/glossary.md` (`docs.glossary`).
2. The folder set or the profile's layout, each `README.md` stub with an empty `## In progress`;
   `docs/note/README.md` and `docs/tmp/.gitkeep` in every profile, and root `scripts/README.md`
   (`docs.tools`), so the whole structure exists before anything needs it.
3. `CONTEXT.md` and `AGENTS.md` from [templates.md](templates.md), each marker and the `Guide:`
   line stamped with this skill's `metadata.version`; `CLAUDE.md` is the line `@AGENTS.md`.
4. `CHANGELOG.md` with only `## [Unreleased]`; the empty backlog.
5. `.gitignore` with `docs/tmp/*-scratch/`.

- [ ] `CONTEXT.md` has `Guide: repo-guides <version>` and one `Profile:`; every folder row resolves.
- [ ] Every template marker carries `@<version>`.
- [ ] The instruction file pins every MUST conduct rule of core and the profile.
- [ ] `AGENTS.md` holds the instructions; `CLAUDE.md`, if present, is `@AGENTS.md`.
- [ ] `scripts/`, `docs/note/`, and `docs/tmp/` exist and are tracked.
- [ ] Nothing outside `docs/` except root files, `scripts/`, and the profile's mapped paths.

## Fledge

A nest `incubator/<name>/` becomes its own repo once the owner approves (profiles/nest.md).

1. **Profile.** The owner picks `dev` or `ops` for the new repo.
2. **Skeleton.** Create the empty repo and run §Initialize there (`skeleton.py <repo> --profile …`),
   before any content is copied.
3. **Seed.** Move the folder's content to its homes in the new repo:
   - `README.md` "what" → root `README.md` and the `CONTEXT.md` intro; its terms → glossary.
   - "Current state" facts → `docs/reference/`; "next step" → the first `BACKLOG.md` Open rows.
   - Drafts → `docs/spec/` as dated records with `Status: Draft`; a settled, ADR-scope choice →
     `docs/adr/`.
   - Prototype code → the profile's source layout; helper tools → `scripts/` with headers.
4. **First commit** names the origin (`from <nest repo> incubator/<name>@<commit>`).
5. **Nest side.** Add a row to the matching index area linking the new repo (`docs.one-home`),
   then move `incubator/<name>/` to the OS trash (`conduct.no-destroy`) in one commit.

- [ ] The new repo passes §Initialize's checklist.
- [ ] Every file of `incubator/<name>/` has a home in the new repo or was dropped by the owner.
- [ ] The nest index area links the new repo; no fact is left in both places.

## Update

Run when the owner asks (`/repo-guides update`), or when the repo's `Guide:` line or a template
marker is behind this skill's `metadata.version`. The repo's own text is never overwritten
without the owner's yes.

1. **Baseline.** Read `Guide: repo-guides <version>` in `CONTEXT.md` (legacy `v1` = `1.0.0`)
   and every `<!-- repo-guides template <name> v<N> @<version> -->` marker. A file made from a
   template but without a marker is v0. A marker without `@` takes the `Guide:` version.
2. **What changed.** Read the [skill changelog](../CHANGELOG.md) entries newer than the oldest
   baseline. For each MAJOR crossed, apply `migrations/v<M-1>-to-v<M>.md` first.
3. **Rules.** For every rule added or changed in those entries, check the repo against it. A new
   MUST conduct rule of core or the profile is pinned in the instruction file
   (`docs.instruction-index`).
4. **Templates.** For each marker whose `v<N>` is behind [templates.md](templates.md), take the
   change from the `### Artifacts` lines. With the skill's git history available, diff from just
   before the commit that introduced `v<N+1>` to now, which covers every step to the current
   version:
   `d="$(dirname "$(realpath <skill>/SKILL.md)")"; c="$(git -C "$d" log --format=%H -S 'template <name> v<N+1>' -- references/templates.md | tail -1)"; git -C "$d" diff "$c^" HEAD -- references/templates.md`
   Keep the hunks inside template `<name>`'s block and present them. The owner accepts or skips
   each one, and text outside the hunks stays as the owner wrote it.
5. **Close.** Restamp every reviewed marker `v<N> @<version>`. Set `Guide: repo-guides <version>`.
   Offer any template added since the baseline (a new `### Artifacts` entry), not ones the owner
   left out at `init`. Commit once with explicit paths, listing skipped hunks in the body.

- [ ] `Guide:` equals this skill's `metadata.version`; every marker carries `@` that version.
- [ ] Every MUST conduct rule of core and the profile is pinned.
- [ ] Skipped hunks are named in the commit body.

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
- [ ] One commit for the task (`conduct.task-commit`).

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
against reality and against other documents, diff the changelog against reference; `CLAUDE.md`
is `@AGENTS.md` (`docs.instruction-file`). Land it as
`docs/audit/YYYY-MM-DD-documentation-audit.md` and schedule the defects. Version: the `Guide:`
line and template markers against this skill's `metadata.version`; anything behind is a defect
whose fix is [§Update](#update).

## Archive the changelog

Move a completed series (dev) or year (ops, nest) verbatim to `docs/reference/changelog/`, with an
index `README.md`. Never archive the series the next tag belongs to.
