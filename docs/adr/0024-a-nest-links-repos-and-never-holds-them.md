# 0024 — A nest links the repos it uses often and never holds them

Date: 2026-12-27

## Context

A nest is where its owner starts work on many repos, but it reached them only through index rows
holding a path. The owner asked whether the nest should hold those repos, or link them.

A real repo inside the nest has costs the nest cannot remove:

- Agent tools load instruction files from parent folders, so every session in the inner repo would
  also load the nest's personal rules.
- Git records an inner repo as a bare commit pointer. A clone or bundle of the nest gets an empty
  folder, and `git clean -ffdx` in the nest deletes the inner repo.
- Moving existing repos breaks every script, service, and document that names their path.

## Decision

1. **A nest never holds a real repo.** `incubator/` stays the only place a project sits inside it, until
   the project becomes a repo and leaves.
2. **`repos/` is optional and holds relative symlinks**, tracked in git, to the repos the owner reaches
   often. The owner changes the set at any time. Other repos keep an index row with their path, or
   none, and no list of them is kept.
3. **The link is the location's one home.** The index row links it instead of repeating the path.
4. **A change made from the nest in another repo is that repo's work**, through a link or by its path:
   its rules, its records, its commits. The nest's authorizations do not cross. This does not reopen
   ADR 0023 decision 4: a fact read in another repo is still data; only changing that repo brings its
   rules in.

## Alternatives rejected

- **Real repos inside the nest**, all or some: the costs above, and two kinds of entry in one folder.
- **Submodules**: the nest would need a commit for every change in a repo, and a repo without a remote
  would need a local path as its URL, which a clone elsewhere cannot fetch.
- **One link to the folder that holds all repos**: shows everything and says nothing about what matters.
- **Index rows only**: a path in a table cannot be opened, searched, or completed from the nest.
- **A weekly list of unlinked repos**: with only a few linked on purpose, it is noise every week.
- **`eggs/` as the name**: an egg has not hatched, which `incubator/` already means.

## Consequences

- `repo-guides` 5.8.0; a nest adopts it through its own `update`.
- Links do not work in a Windows checkout without symlink support, nor in a synced folder that copies
  their targets; such a nest keeps paths in its rows.
- Searches do not follow links by default, so a search of the nest does not cover the linked repos.
- A link breaks when its repo moves; the weekly check finds it.
