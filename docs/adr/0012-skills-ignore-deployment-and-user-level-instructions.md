# 0012 — Skills ignore how they are deployed; user-level instructions win a conflict, except safety rules

Date: 2026-12-10

## Context

The skills in this repo are meant for general use. While `repo-guides` was built, two things kept
entering its design that belong to one owner's machine:

- **Deployment.** How a skill reaches an agent tool (linked from a source clone, so the installed
  skill is always `HEAD`) was given as the reason for design choices. ADR 0009 and
  `docs/reference/skill-anatomy.md` explain the missing `[Unreleased]` section that way.
  `repo-guides` `core/conduct.md` describes how the owner's global prompt is linked into each
  tool.
- **User-level instructions.** The conduct rules were audited against the owner's global prompt
  (`docs/audit/2026-12-09-conduct-rules.md`), and several rules took its wording. The spec
  (`docs/spec/2026-12-09-repo-guides-skill.md` decision 16) settled a conflict as "the stricter
  applies".

A skill written around one machine's setup does not fit anyone else's. A conduct baseline
copied from one person's global prompt is only as sound as that prompt.

## Decision

1. **Deployment is never a design input.** A skill's rules, versioning, and procedures do not
   depend on how the skill is installed or updated. A reason that rests on deployment is
   replaced, not kept.
2. **User-level instructions are out of scope.** User-level instructions are the instruction
   file each agent tool loads for the user, not for a repo (`~/.claude/CLAUDE.md`,
   `~/.codex/AGENTS.md`, `~/.omp/agent/AGENTS.md`). A skill does not read their content, model
   how they are shared or versioned, or take rules from them. `repo-guides` conduct is designed
   on its own merits.
3. **Conflict guidance only.** When a repo's guide rule and the user-level instructions
   contradict each other, the user-level instructions win. One exception: for the safety rules
   `conduct.no-destroy`, `conduct.no-secrets`, `conduct.backup-outside-git`, and
   `ops.remote-gate`, the stricter of the two applies. Where the user-level instructions are
   silent, the guide applies in full. Where both can be followed, nothing conflicts.
   This supersedes spec decision 16.
4. The decision in ADR 0009 stands: a skill changelog has no `[Unreleased]` section. Its reason
   is now that every commit to a skill's payload bumps the version, so nothing is ever
   unreleased. The reason about deployment in its Context no longer applies.

## Alternatives rejected

- **The stricter applies everywhere (spec decision 16).** A personal prompt could never loosen
  a repo habit it disagrees with, and every difference became a contest of strictness.
- **User-level instructions win everywhere.** A personal prompt could then switch off a repo's
  safety gates (deletion, secrets, backups, remote access) without anyone choosing to.
- **Keep auditing conduct against the owner's global prompt.** The guide would follow one
  person's file rather than stand on its own.

## Consequences

- `repo-guides` 3.2.0: the precedence in `SKILL.md` §Layers, a rewritten `core/conduct.md`
  preamble without deployment detail, and one conflict line in the `instructions` template (v5).
- `docs/reference/skill-anatomy.md` explains the missing `[Unreleased]` section without
  referring to deployment.
- A standalone review of the conduct rules, not based on any global prompt, is BACKLOG T23.
