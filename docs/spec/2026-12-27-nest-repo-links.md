# repo-guides nest: reach managed repos through a `repos/` folder
Status: Shipped (2026-12-27)
Summary: Give the `nest` profile an optional `repos/` folder of links to the repos the owner reaches often; repos stay where they are.

T74. Source: the owner's request of 2026-12-27. Owner's decisions, 2026-12-27: links only; the folder
is `repos/`; only the often-used repos are linked, and the set stays flexible. Shipped per the
[plan](../plan/2026-12-27-nest-repo-links.md).

## Goal

A nest reaches the repos it manages through the file system, not only through index rows, without
taking over what those repos own.

## Current state

- An index area holds one row per repo (what, path, link); progress stays in that repo
  (`docs.one-home`). A project with no repo yet lives in `incubator/` and fledges out.
- The weekly check asks whether each listed path still exists. It never asks whether a repo is
  missing from the index. In the owner's nest, 4 of the 28 git repos under the host's repo root had
  a row on 2026-12-27, while the index says it has one line per project.
- ADR 0023 rejected finding repos by scanning; the host index maps kinds of fact, not repos.

## Findings (2026-12-27)

Tested with git and ripgrep on macOS, in throwaway repos:

| Case | Link to a repo outside | Real repo inside the nest |
|---|---|---|
| `git add -A` in the nest | Tracks the link itself (mode 120000) | Adds a gitlink (160000) with a warning; a clone gets an empty folder |
| Nest folder gitignored, `git clean -ndx` | Would remove the link only | Skips the repo |
| Same, `git clean -ndffx` | Would remove the link only | Would remove the repo |
| `rg` from the nest root | Not followed; `-L` or an explicit path is needed | Searched, unless ignored |
| `git -C <path> rev-parse --show-toplevel` | The real repo | The real repo |
| `git add <link>/file` from the nest | Refused: "beyond a symbolic link" | Not tested |

Instruction files, from the tools' documentation:

- Claude Code loads `CLAUDE.md` from the working directory and every directory above it
  (<https://code.claude.com/docs/en/memory>, "How CLAUDE.md files load").
- omp walks past the repo root through enclosing folders up to the home directory
  (`omp://context-files.md`, `agents-md` and `claude-md`).
- So a session in a repo placed inside a nest also loads the nest's rules: a second `Profile:`, its
  inbox triage, its language and remote overrides, its authorization list.
- A process started through a link gets the real path from `getcwd` (tested), so a linked repo has no
  nest above it.
- Not tested: whether a session in the nest loads a linked repo's instruction file when it reads a
  file through the link.

## Options

| Option | Gains | Costs |
|---|---|---|
| A. Index rows only, plus a check for unlisted repos | No new concept; works on every host | No file-system door |
| B. `repos/<name>` links, repos stay where they are | A door that can be opened and listed; a broken link is a machine-checkable fault; no repo changes | Links fit one host; Windows may check them out as text files; copy tools may follow them |
| C. Real repos inside the nest | One tree | Nest rules leak into every session there; clones and bundles of the nest miss them; `git clean -ffdx` reaches them; every existing path to them breaks |
| D. One link to the whole repo root | One step, never stale | Says nothing about which repos the nest manages |
| E. Submodules | Clones know the source | A pinned commit to update on every change; needs a remote |

## Recommendation

B.

1. Optional `repos/` in the `nest` layout: tracked relative links, one per repo the owner names, plus
   a `README.md`. No real repo inside.
2. The link holds the location; the index row links `repos/<name>` and keeps what and notes, with no
   second path. Where links do not work, the row keeps the path as today.
3. "Create" makes the repo at the owner's repo root, runs `init`, then links it. "Adopt" links an
   existing repo. "Release" trashes the link only. `incubator/` stays the one place where a project
   sits inside the nest, and §Fledge ends by linking.
4. Through a link, the target repo's rules apply: read its entry first, use `git -C`, commit there.
   The nest's authorizations do not cross.
5. The weekly check asks that every link resolves and has an index row. Repos with no link are not
   listed: with only the often-used repos linked, most have none on purpose, and the list would be
   noise every week. This drops the reverse check of the first draft.
6. Name: `repos/`. An egg is a project not hatched yet, which `incubator/` already means.

Optional layout, so MINOR. The boundary "no real repo inside a nest" needs an ADR here; a nest adopts
it through its own `update`.

## Three degrees

| Degree | Where it shows | For |
|---|---|---|
| Linked | `repos/<name>` and an index row | Repos worked on or read often from the nest |
| Indexed | An index row with the path | Repos the owner wants to find again |
| Neither | Nowhere in the nest | Everything else |

A repo moves between them when the owner says so. No list of unmanaged repos is kept.
