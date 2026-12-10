# Migrating from 3.x to 4.0.0

4.0.0 adds the definition of done to alignment and, for `nest`, dates on filed facts and a
reworded scope rule; each is a new ID. A 3.x repo fails `--guide-repo` until these steps are done.

## Every profile

1. Instruction file (`AGENTS.md`), `## Pinned MUST rules`: replace the pin of
   `conduct.align-first` with
   - `` `conduct.align-done` `` — state facts, unknowns, what done looks like and how it is checked; confirm understanding before execution (pure questions exempt).
2. Reword the pin of `conduct.approve-change` as in the instruction template (optional: the ID is
   unchanged, the rule only gained an exception).
3. A repo still below 3.2.0 adds the user-level precedence line after "Follow the conduct…", as
   in the instruction template.
4. Optional: the owner may add `## Authorized without asking` as the last section
   (`docs.authorization-list`). Without it nothing changes.
5. An `Overrides:` line naming `dev.self-review` now names `dev.diff-review`.
6. Restamp the instruction file's marker `instructions v6 @4.0.0`; `CONTEXT.md` gets
   `Guide: repo-guides 4.0.0`.

## nest

7. Replace the pins `` `nest.owner-scope` `` and `` `nest.file-every-fact` `` with
   `` `nest.owner-decides` `` and `` `nest.file-dated-fact` `` (Rule text in `profiles/nest.md`).
   Facts filed before 4.0.0 are not back-dated.

## Check

`uv run --python 3.14 python3 scripts/check_structure.py --guide-repo <repo>` in the skills
repo: no `not pinned`, no `cites unknown rule`. Changelog entry and one commit.
