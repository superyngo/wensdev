# 0022 — The repo is a plugin marketplace; `plugin.json` carries no version

Date: 2026-12-15

## Context

ADR 0021 made `npx skills` the agent-neutral install path. Claude Code, omp and Codex also install
plugins from a marketplace catalog, and all three read `.claude-plugin/marketplace.json`. omp
uses it as a fallback for `.omp-plugin/`, and Codex reads it as a legacy-compatible path. The repo
already had `.claude-plugin/plugin.json` and a root `skills/` folder, so it was a plugin with no
catalog.

That manifest pins `"version": "0.1.0"`, as ADR 0009 decided ("`plugin.json` stays at `0.1.0`").
Claude Code takes a plugin's version from its manifest first, and omp reads the catalog, then
`.claude-plugin/plugin.json`. A fixed version tells both that nothing changed, so an installed copy
would never update.

## Decision

1. **`.claude-plugin/marketplace.json` lists one plugin, `wensdev`, with source `./`**: the whole
   repo. Users run `<agent> plugin marketplace add superyngo/wensdev` and install
   `wensdev@wensdev`.
2. **`plugin.json` carries no `version`.** Claude Code falls back to the commit. This supersedes
   the ADR 0009 sentence "`plugin.json` stays at `0.1.0`". Skills still version themselves through
   `metadata.version` (ADR 0009). The bundle has no version of its own and cuts no releases.
3. **Claude Code shows plugin skills as `/wensdev:<skill>`.** This is accepted. Skill text keeps
   bare names (`/repo-guides init`), because how a skill is deployed plays no part in its rules
   (ADR 0012).
4. **One bundle, not one plugin per skill.** A user who wants only some skills uses `npx skills`
   (ADR 0021).

## Alternatives rejected

- **Bump `plugin.json` on every skill change.** That is a second version to keep in step with
  ten skill versions, for a bundle that has no releases.
- **One plugin per skill (`strict: false` with a `skills` list).** It needs ten catalog entries
  kept in step with `skills/`. Codex and omp were not checked for this form, and `npx skills`
  already installs skills one at a time.
- **A root Agent Plugins `plugin.json` for agy.** Not adopted until omp's strict validation of
  skill frontmatter (`argument-hint`) has been tested. agy reads `~/.gemini/config/skills`, which
  `npx skills` fills.

## Consequences

- omp installs a relative-source plugin with no version as `0.0.0`. A bare `omp plugin upgrade`
  compares only catalog versions and so never sees a change. `README.md` gives the named form,
  `omp plugin upgrade wensdev@wensdev`, which always reinstalls.
- A plugin install copies the whole repo, including `docs/` and `retired/`, into the agent's cache.
  Only `skills/` is loaded.
- Installing the same skill through both the plugin and `npx skills` loads it twice.
