# wensdev

Bundled Claude/agent skills for cross-project software development workflow: setting up a
project's engineering conventions, building a Rust cross-platform app, debugging VS Code
extensions, initializing a GitHub repo, cutting releases, and publishing to platform stores.

These skills are opinionated. They collect what Wen has learned from hands-on development: building,
shipping and using real projects, with the choices that worked written down as rules an agent can
follow. They keep changing as those projects do. Take what fits your work, or fork and adapt.

Start at [`CONTEXT.md`](CONTEXT.md) for how this repo is organized.

## Install

The skills follow the [Agent Skills](https://agentskills.io) layout (`skills/<name>/SKILL.md`), so
any agent that loads skills can use them. The [`skills` CLI](https://github.com/vercel-labs/skills)
(Node.js) installs them into each agent's skill directory:

```sh
npx skills add superyngo/wensdev --list                  # list the skills
npx skills add superyngo/wensdev                         # pick skills and agents interactively
npx skills add superyngo/wensdev -g -s repo-guides -a claude-code codex   # one skill, user-level
npx skills update                                        # update installed skills
```

`-g` installs for your user. Without it, the skills go into the current project. A `-g` install
puts the files in `~/.agents/skills/<name>/` and symlinks them into the directory of each agent
that does not read that directory:

| Agent | `-a` id | Reads the skill from |
|---|---|---|
| Claude Code | `claude-code` | `~/.claude/skills/` (symlink) |
| Codex | `codex` | `~/.agents/skills/` |
| OpenCode | `opencode` | `~/.agents/skills/` |
| Gemini CLI | `gemini-cli` | `~/.agents/skills/` |
| Antigravity (IDE / CLI `agy`) | `antigravity` / `antigravity-cli` | `~/.gemini/config/skills/` (symlink) |
| omp | none: use `codex` | `~/.agents/skills/` |

Without the CLI, clone the repo and copy or symlink `skills/<name>/` into one of the directories
above.

### As a plugin (Claude Code, omp, Codex)

The repo is also a plugin marketplace (`.claude-plugin/marketplace.json`) holding one plugin,
`wensdev`, with every skill ([ADR 0022](docs/adr/0022-claude-plugin-marketplace.md)):

| Agent | Install | Update |
|---|---|---|
| Claude Code | `claude plugin marketplace add superyngo/wensdev`<br>`claude plugin install wensdev@wensdev` | `claude plugin marketplace update wensdev`<br>`claude plugin update wensdev@wensdev` |
| omp | `omp plugin marketplace add superyngo/wensdev`<br>`omp plugin install wensdev@wensdev` | `omp plugin marketplace update wensdev`<br>`omp plugin upgrade wensdev@wensdev` |
| Codex | `codex plugin marketplace add superyngo/wensdev`<br>`codex plugin add wensdev@wensdev` | `codex plugin marketplace upgrade wensdev`<br>`codex plugin add wensdev@wensdev` |

Claude Code names plugin skills `/wensdev:<skill>` (for example `/wensdev:repo-guides init`). Use
either the plugin or `npx skills` for a skill, not both, or the agent loads it twice.

## Skills

Each skill carries a semver `metadata.version`, its own `CHANGELOG.md`, and declared
capabilities — `init`, `audit`, `debug`, `workflow`, `guide`, and `update` (bring a repo set up by
`init` to the current version); see [ADR 0009](docs/adr/0009-skills-carry-a-version-and-capabilities.md).

- `wens-dev-principles` (audit, guide) — cross-project UI, CLI, debugging, performance, multi-agent, sync, and user-file principles.
- `repo-guides` (init, audit, update, guide) — per-repo guide: document layout plus the agent conduct paired with it, by profile (dev, ops, nest, work), with stable rule IDs; successor to `repo-docs`.
- `rust-crossplatform-app` (audit, guide) — blueprint for one Rust codebase shipping to CLI/TUI/web/desktop/mobile/extension.
- `tui-components` (audit, guide) — ratatui component specs (menu, modal, toggle tree, sidebar navigation, split panes, floating windows, mobile view) and a web-UI-to-terminal vocabulary map.
- `ui-design` (init, update, workflow, guide) — design-first static TSX + Tailwind mock-ups with tokens, typed states, screenshot review, and a GPUI/web handoff.
- `vscode-dev-experience-pack` (debug) — VS Code extension debugging and data-collection playbooks.
- `create-release-workflow` (init, audit, update, debug) — generate a multi-platform Rust GitHub Actions release workflow.
- `publishing-platform-stores` (init, audit, update) — wire store submission (Microsoft Store, App Store, VS Marketplace, etc.) into a release pipeline.
- `git-workflow` (init, workflow) — initialize a GitHub repo or Gist; commit, push, tag, and cut a release.
- `slow-down` (guide) — early-stage ideation at the user's thinking pace, so they clarify the idea and decide in conversation.
- `harvest-lessons` (workflow) — started by the user only: turn a project's recent experience into lessons in its own notes and send a pointer to a skill repo's inbox, each lesson once.
- `taganize-design` (guide, audit) — design model for organizers that classify one pool of resources only by tags (plain tags and path tags with a place in a tree, one view with tree and keyword filters, name checks, edits, index, agent interface), with a stdlib reference core that checks the design and audits a tag export.
- `tagname-design` (guide, audit) — design model for naming tags: one name per concept, no dimension or relation in a name, dimensions as parallel tagging prompts, a vocabulary with aliases and labels, with a stdlib script that audits a tag list or vocabulary.

`retired/repo-docs/` is the retired predecessor of `repo-guides` (ADR 0014). It is not installed;
its files stay read-only to resolve old `repo-docs <n>` citations
([ADR 0021](docs/adr/0021-public-distribution-via-npx-skills.md)).

Migrated from `wenskills` on 2026-09-02, then consolidated from 8 skills to 6 on 2026-09-09
(see [`docs/audit/2026-09-09-skills-consolidation.md`](docs/audit/2026-09-09-skills-consolidation.md)).

## Projects behind the skills

Public repos by Wen that use a skill, or whose lessons went into it. A repo may follow an older
version of the skill or differ from it on purpose.

| Skill | Repos | Where to look |
|---|---|---|
| `wens-dev-principles` | [`confy`](https://github.com/superyngo/confy), [`agm`](https://github.com/superyngo/agm), [`wedi`](https://github.com/superyngo/wedi), [`wenget`](https://github.com/superyngo/wenget), [`wenv`](https://github.com/superyngo/wenv), [`sshi`](https://github.com/superyngo/sshi) | Interface rules shared across hosts in `confy`; command-line, user-file and debugging lessons from the others |
| `repo-guides` | [`confy`](https://github.com/superyngo/confy), [`wenmarks`](https://github.com/superyngo/wenmarks), [`tagy`](https://github.com/superyngo/tagy), [`wens-tui-lab`](https://github.com/superyngo/wens-tui-lab), [`agm`](https://github.com/superyngo/agm), [`wedi`](https://github.com/superyngo/wedi), [`wenget`](https://github.com/superyngo/wenget), [`wenv`](https://github.com/superyngo/wenv), [`sshi`](https://github.com/superyngo/sshi) | `CONTEXT.md`, `AGENTS.md` and the `docs/` layout |
| `rust-crossplatform-app` | [`confy`](https://github.com/superyngo/confy), [`tagy`](https://github.com/superyngo/tagy), [`wenmarks`](https://github.com/superyngo/wenmarks) | One headless Rust core with separate hosts; `confy` has TUI, web, Tauri desktop and VS Code |
| `tui-components` | [`wens-tui-lab`](https://github.com/superyngo/wens-tui-lab), [`tagy`](https://github.com/superyngo/tagy) | `wens-tui-lab` has one gallery page per component spec |
| `ui-design` | [`wenmarks`](https://github.com/superyngo/wenmarks), [`tagy`](https://github.com/superyngo/tagy) | The design system in `design/system/` |
| `create-release-workflow` | [`confy`](https://github.com/superyngo/confy), [`wedi`](https://github.com/superyngo/wedi), [`agm`](https://github.com/superyngo/agm), [`sshi`](https://github.com/superyngo/sshi) | Multi-platform builds in `.github/workflows/release.yml` |
| `publishing-platform-stores` | [`confy`](https://github.com/superyngo/confy), [`wenget`](https://github.com/superyngo/wenget) | Microsoft Store and VS Code extension (`confy`), winget (`wenget`) |
| `taganize-design` | [`wenmarks`](https://github.com/superyngo/wenmarks) | A bookmark manager organized by path tags |

## Sources

The outside skills, code and articles these skills draw on are listed in
[`docs/reference/sources.md`](docs/reference/sources.md).

## License

MIT — see [`LICENSE`](LICENSE).
