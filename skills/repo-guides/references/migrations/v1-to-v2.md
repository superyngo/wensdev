# Migrating from 1.x to 2.0.0

2.0.0 moves rules that every profile shares into core, adds a service-inbox check to `ops` and
`nest`, and changes the `nest` layout. A 1.x repo fails `--guide-repo` until these steps are done.

## Every profile

1. Instruction file (`AGENTS.md`), `## Pinned MUST rules`: add
   - `` `conduct.verify-real` `` — claim done only after checking the real result, not an exit code.
   - `` `conduct.no-secrets` `` — no secret written or printed; never guess one; ask the owner.
   - `` `conduct.backup-outside-git` `` — back up anything git does not track before changing it.
2. Remove the pins of retired IDs (SKILL.md §Retired): `dev.verify-real`, `ops.verify-real`,
   `ops.no-guess-secret`, `ops.backup-first`, `nest.no-secrets`; an `Overrides:` line naming
   `ops.read-only-first` now names `conduct.read-only-first`.
3. Tools: reusable tools live in root `scripts/` (`docs.tools`, SHOULD). A repo keeping them
   elsewhere (`bin/`) moves them with `git mv`, updates every caller listed in the index's
   `Called by` column in the same change, and names the index `scripts/README.md`.
4. Restamp the instruction file's marker `instructions v3 @2.0.0`; `CONTEXT.md` gets
   `Guide: repo-guides 2.0.0`.

## ops

5. Pin `` `ops.service-inbox` ``. A repo reading another repo's inbox names it in `CONTEXT.md`.

## nest

6. Pin `` `nest.service-inbox` ``.
7. Retire `INBOX.md`: send each unfiled line through `scripts/inbox-add owner …` or file it,
   then move `INBOX.md` to the OS trash; remove it from `CONTEXT.md` and from any routine that
   empties it.
8. `incubator/README.md` names `repo-guides init` in its fledge steps.

## Check

`uv run --python 3.14 python3 scripts/check_structure.py --guide-repo <repo>` in the skills
repo: no `not pinned`, no `cites unknown rule`. Changelog entry and one commit.
