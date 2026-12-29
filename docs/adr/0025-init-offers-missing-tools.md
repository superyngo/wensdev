# 0025 — `init` offers the shell tools the survey found missing

Date: 2026-12-29

## Context

The survey of ADR 0016 records which tools a host has and names a fallback for each missing one, but
nothing helped the owner fill the gaps. On Windows most of the tools agents use (git, uv, rg, fd, jq,
yq) are absent by default, and `skeleton.py` and the document skills need some of them. The owner asked
for an install through winget during `init`, ahead of writing `workstation.md`. Spec
`docs/spec/2026-12-29-repo-guides-tool-offer.md` (T75).

## Decision

1. **A phase of its own, Tools, follows the survey.** The survey still installs nothing. This amends ADR
   0016 decision 1, which gave `init` a survey and no way to act on it.
2. **It is an offer, not a requirement.** The owner picks item by item, a missing tool keeps its
   fallback, and `init` goes on without it.
3. **The owner runs the install** in their own terminal; the agent writes the command and checks the
   result. `workstation.md` records what the check found.
4. **The list is general.** A tool may be listed because agents use it widely, not only because a skill
   or script needs it. Profile rows add to the common ones.
5. **Windows and winget only, for now.**

## Alternatives rejected

- **The agent runs winget.** An agent sandbox was seen to deny it (field report 2026-12-11), and the
  administrator prompt and license terms are the owner's to accept.
- **A fixed minimum toolset.** Still rejected, as in ADR 0016: some machines block these tools.
- **An install script.** Execution policy may block it, and one command is easier to read before running.
- **Git's option that puts its Unix tools on PATH, to get sed.** It hides Windows' own `find` and `sort`;
  the path to Git's sed is recorded instead.
- **fzf.** It is interactive, and the owner left it out.

## Consequences

- In `work`, `security.md` must be filled before the offer, so it is laid down ahead of the skeleton.
- Package IDs can change upstream; `tools.md` carries the date they were checked.
- The Windows commands were written on macOS and wait for a run on a Windows host (T75).
