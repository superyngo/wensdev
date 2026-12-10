# 0016 — `init` surveys the host and offers recommended skills

Date: 2026-12-10

## Context

Which tools a repo can use (git, Python, Node, Office, a mail client) differs per machine; on a
company machine some are blocked. repo-guides assumed them. A profile also benefits from outside
skills (document handling, engineering principles), but an agent tool's own skill folders differ
per tool, and ADR 0012 forbids designing a skill around how skills are deployed. Spec
`docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` decisions 3, 8–11, 22, 29 (T29).

## Decision

1. **`init` starts with a read-only workstation survey** (procedures §Survey, commands in
   `references/survey.md`), recording only what a decision uses into
   `docs/reference/workstation.md`. It never installs, connects, starts Office, or reads content,
   and avoids commands endpoint security flags.
2. **Recommended skills live in `references/skills.md`**, per profile, with source, pinned ref,
   license, and `Requires` tokens checked against the survey.
3. **Install is per skill, on the owner's approval**, at the pinned ref, unmodified with its
   license, into the repo's own `.agents/skills/<name>/`, recorded under `CONTEXT.md`
   `## Skills` `### Installed skills` (`docs.skill-source`). A skill the agent already offers is
   skipped.
4. **This stays inside ADR 0012:** the survey reads the host's tools, never where or how an agent
   tool keeps its skills; the install target is the repo, which every agent reads through the
   `## Skills` index, not a tool folder.

## Alternatives rejected

- **A fixed minimum toolset.** Work machines differ, and some block Python.
- **A required survey script (`.ps1`).** Execution policy may block it, and `Bypass` is an
  endpoint-security pattern.
- **Silent install, or install into `.claude/skills/`.** A download is a remote connection that
  needs approval; a tool folder ties the repo to one agent tool.

## Consequences

- The Windows survey commands ship unverified until a run on a Windows host.
- In an agent tool that does not load `.agents/skills/`, an installed skill triggers only through
  the instruction file's pointer to `## Skills`.
