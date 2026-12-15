# 0021 — Skills are distributed publicly through `npx skills`; `repo-docs` leaves `skills/`

Date: 2026-12-15

## Context

The repo is public on GitHub (MIT) and its `skills/<name>/SKILL.md` layout is the one every
agent's skill loader expects. Each agent reads skills from its own directories, though: Claude
Code reads `~/.claude/skills`; Codex, OpenCode, Antigravity and omp share `~/.agents/skills`, and
some of them read their own directories as well. Nothing told a reader outside the owner's
machines how to install the skills into any of them.

The vercel-labs `skills` CLI (`npx skills add <owner>/<repo>`) already reads this repo unchanged.
It lists every `SKILL.md` folder under `skills/`, installs a chosen subset into the directories of
40+ named agents, by symlink or copy, and updates them with `npx skills update`.

It would also install `repo-docs`, which ADR 0014 retired. ADR 0014 keeps its files only so that
old `repo-docs <n>` citations can be looked up. They are not a skill anyone should load.

## Decision

1. **Distribution is public and agent-neutral.** The supported install path is
   `npx skills add superyngo/wensdev`, documented in `README.md` under `## Install` with each
   agent's id and target directory. omp has no id of its own. It reads `~/.agents/skills`, so
   the `codex` target reaches it.
2. **`repo-docs` moves to `retired/repo-docs/`** with its content unchanged. Nothing under
   `skills/` is retired, so every installer ships only live skills. This amends ADR 0014
   decision 2 (where the files live). The files stay read-only for old citations, and removing
   them still waits until the owner names that removal (ADR 0014 decision 3).
3. **`scripts/check_structure.py` checks `skills/` only**, so the retired files are no longer
   validated as a skill. Their relative links are still checked like any other markdown.

## Alternatives rejected

- **An install script in this repo.** It would reimplement the CLI's table of agent directories,
  and that table changes as agents move their paths.
- **Keeping `repo-docs` under `skills/` and asking users to `--exclude` it.** A default install
  would still load a retired guide.
- **`docs/retired/repo-docs/`.** `docs/` holds this repo's own records, and a skill payload
  belongs to neither its folder set nor its lifecycle classes.

## Consequences

- An install from GitHub has no git history. The `update` step reads the `### Artifacts` lines
  instead, which `skill-anatomy.md` §Update already covers.
- A native plugin channel for Claude Code, omp and Codex is a separate decision.
