# 0018 — The `work` profile is built without a real repo

Date: 2026-12-10

## Context

`profiles/README.md` §Adding a profile required a new profile to be built from one real repo's
practice; `nest` was built that way from wenest. The owner needs a profile for project work on an
employer's machine, which has no repo yet, and that machine is where the profile would be proven.
Spec `docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` decisions 1, 2, 14–20 (T29).

## Decision

1. **A new profile no longer needs a real repo first.** It states what is unproven in its
   `## Open`, which binds no repo. Removed from profiles/README.md, SKILL.md §Extending,
   procedures §Initialize, and `skeleton.py`.
2. **`work` ships in repo-guides 4.3.0:** one base repo per person; projects inside it or
   external, an external folder getting a pointer file that imports the base's `AGENTS.md`; a
   guide repo found there stays a linked repo with its own progress. Five MUST rules guard sends,
   company data, sensitivity labels, installs, and endpoint security.

## Alternatives rejected

- **Wait for a real repo.** The work machine has none, and the profile is what would create it.
- **One repo per project.** Knowledge spread across repos cannot accumulate in playbooks and
  domain notes.

## Consequences

- Unproven until a real base runs: `@` imports with Windows paths and spaces, Office files under
  git, fledging a project, survey re-run frequency, retention rules versus `conduct.no-destroy`
  (profiles/work.md `## Open`). The first real base's findings revise the profile.
- No existing repo changes: none declares `Profile: work`.
