# 0010 — `AGENTS.md` is the instruction file; `CLAUDE.md` only imports it

Date: 2026-12-09

## Context

The owner's repos mix agent instruction files. A 2026-12-09 survey of `~/repos/*` and `~/wenest`
found repos with only `CLAUDE.md`, repos with only `AGENTS.md`, and repos with both. Among the
repos with both, most import with `@AGENTS.md`, wenv only links `AGENTS.md`, and QCut keeps the
content in `CLAUDE.md` with `AGENTS.md` as a pointer. `repo-guides` named the file
"`AGENTS.md` / `CLAUDE.md`" without choosing.

The owner uses several agent tools. omp and Codex read `AGENTS.md`. A test of Claude Code
2.1.340 on 2026-12-09 (BACKLOG T20) found:
- It loads an `AGENTS.md` that stands alone, and an `AGENTS.md` imported by a `CLAUDE.md` of
  `@AGENTS.md`.
- It does not load an `AGENTS.md` that `CLAUDE.md` only links to.
- It skips a folder's `AGENTS.md` when that folder has no `CLAUDE.md` but an ancestor folder does.

## Decision

1. The instruction content lives in `AGENTS.md`.
2. `CLAUDE.md`, where present, is exactly one line: `@AGENTS.md`.
3. `repo-guides` 1.2.0 states this as `docs.instruction-file` with grade SHOULD (owner's choice).
   `init` writes both files. `audit` and the migration from `repo-docs` check it. The checker's
   `--guide-repo` mode prints a note when `CLAUDE.md` is anything else.
4. Skills change first. Each repo moves when it next runs `update`, or when its owner asks.

## Alternatives rejected

- **MUST, as repo-guides 2.0.0 with a migration file.** It would turn a compliant repo
  non-compliant for a file-name convention. The owner chose SHOULD.
- **No `CLAUDE.md`.** Claude Code reads a lone `AGENTS.md`, but skips it below an ancestor
  `CLAUDE.md`. A one-line import holds in both cases.
- **A symlink `CLAUDE.md` → `AGENTS.md`.** Some checkouts, archives, and editors break symlinks,
  and two names for one file hide which one an edit touches.
- **A markdown link in `CLAUDE.md`.** Claude Code does not load it (wenv's case).

## Consequences

- `repo-guides` 1.2.0, and wording patches to `wens-dev-principles` and `rust-crossplatform-app`
  1.1.1. `repo-docs` stays frozen (ADR 0008).
- Repos to move: those with only `CLAUDE.md`, plus wenv and QCut (BACKLOG T11).
- The test covered one Claude Code version. omp, Codex, and a session started at `~` stay open
  in BACKLOG T20.
