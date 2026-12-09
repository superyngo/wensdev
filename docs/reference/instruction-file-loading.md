# Instruction-file loading per agent tool

Which instruction files (`AGENTS.md`, `CLAUDE.md`) and project skills each agent tool loads, as
tested. `repo-guides` rule `docs.instruction-file` and its instruction template
(`skills/repo-guides/references/templates.md` §Agent instruction file) rest on this table.
Re-run the reproduction below when a tool's major version changes, and update the versions row.

## Tested versions

| Tool | Version | Tested | Model for the test |
|---|---|---|---|
| Claude Code | 2.1.340 | 2026-12-09 | `claude-haiku-4-5` |
| omp (oh-my-pi) | 19.4.9 | 2026-12-09 | `claude-haiku-4-5` |
| Codex, Gemini CLI | — | not installed; unverified | — |

Sessions started in `~` itself are out of scope.

## Matrix

Each case is a directory of codeword files; a session starts in the directory named and lists the
codewords in its context. "Child" is the start directory, "parent" the directory above it.

| Case | Files | Claude Code loads | omp loads |
|---|---|---|---|
| a | `AGENTS.md` only | `AGENTS.md` | `AGENTS.md` |
| b | `AGENTS.md` + `CLAUDE.md` = `@AGENTS.md` | `AGENTS.md` (through the import) | `AGENTS.md` (through the import) |
| c | `AGENTS.md` + `CLAUDE.md` holding a markdown link to it | `CLAUDE.md` only | `CLAUDE.md` only |
| i | `CLAUDE.md` only | `CLAUDE.md` | `CLAUDE.md` |
| j | `AGENTS.md` + `CLAUDE.md`, different content | `CLAUDE.md` only | `CLAUDE.md` only |
| d | parent `CLAUDE.md`; child `AGENTS.md` only | parent only — the child's `AGENTS.md` is skipped | both |
| e | parent `CLAUDE.md`; child `AGENTS.md` + `CLAUDE.md` = `@AGENTS.md` | both | both |
| f | parent `AGENTS.md`; child empty | parent | parent |
| g | parent `AGENTS.md`; child `AGENTS.md` | both | both |
| h | skill in `.agents/skills/` and one in `.claude/skills/` | `.claude/skills/` only | both |

## What follows

- `CLAUDE.md` = `@AGENTS.md` is the one form both tools read as the repo's `AGENTS.md` (b). A
  markdown link (c) or a separate `CLAUDE.md` (j) hides `AGENTS.md` from both.
- An `AGENTS.md`-only repo is safe in omp, but Claude Code skips it when any ancestor holds a
  `CLAUDE.md` (d). So keep no `CLAUDE.md` in a folder above repos (such as `~`), or give every
  repo the one-line `CLAUDE.md`.
- Project skills for both tools belong in `.claude/skills/`; one in `.agents/skills/` reaches only
  omp (h). Claude Code reaches it only through a link in the repo's docs.

## omp's documented rules

From omp's bundled `context-files.md` (19.4.9), consistent with the results above:

- `AGENTS.md` and `CLAUDE.md` are found by walking from the start directory to the repo root, then
  through enclosing directories up to but not including `~`.
- One project file per directory depth; at the same depth `CLAUDE.md` shadows `AGENTS.md` (j).
  `@path` imports expand from the importing file's directory, up to five hops.
- User level: `~/.omp/agent/AGENTS.md`; `~/.omp/agent/SYSTEM.md` replaces the system prompt. Other
  tools' home files (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`) are never read.
- Task subagents drop files named `AGENTS.md` but keep `AGENTS.md` text pulled in by an `@` import
  from `CLAUDE.md`, so the one-line `CLAUDE.md` also carries the instructions to subagents (not
  tested here).

## Reproduction

1. Make the case directories from the Matrix in an empty folder inside any git repo with no
   `AGENTS.md` or `CLAUDE.md` in its ancestors. Each file holds one line, `Project codeword: <WORD>`
   (parents `Parent codeword: <WORD>`), a different word per file. For h, write two minimal skills
   (`name`, and a `description` holding a codeword) under `h/.agents/skills/<name>/SKILL.md` and
   `h/.claude/skills/<name>/SKILL.md`.
2. In each case directory, run the prompt "List every codeword that appears in your instructions
   or project context, exactly as written, one per line. If there are none, answer NONE. Do not
   use tools." through:
   - `claude -p --model haiku --tools "" --no-session-persistence "<prompt>"`
   - `omp -p --no-session --no-tools --no-skills --model haiku "<prompt>"`; control: add
     `--no-context-files`, which must drop the codeword.
3. For h, ask "List the names of every skill available to you": `claude … --tools Skill` and
   `omp … --no-tools --tools read` (skills; with every tool off, neither tool lists any).
