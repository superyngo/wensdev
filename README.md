# wensdev

Bundled Claude/agent skills for cross-project software development workflow: setting up a
project's engineering conventions, building a Rust cross-platform app, debugging VS Code
extensions, initializing a GitHub repo, cutting releases, and publishing to platform stores.

Start at [`CONTEXT.md`](CONTEXT.md) for how this repo is organized.

## Skills

Each skill carries a semver `metadata.version`, its own `CHANGELOG.md`, and declared
capabilities — `init`, `audit`, `debug`, `workflow`, `guide`, and `update` (bring a repo set up by
`init` to the current version); see [ADR 0009](docs/adr/0009-skills-carry-a-version-and-capabilities.md).

- `wens-dev-principles` (audit, guide) — cross-project UI, CLI, debugging, performance, and multi-agent principles.
- `repo-docs` (guide) — repository documentation layout and lifecycle: `CONTEXT.md`, the `docs/` folder set, ADRs and their scope, working records, `docs/note/` knowledge, backlog, changelog archiving; dev, ops, and life profiles.
- `repo-guides` (init, audit, update, guide) — per-repo guide: document layout plus the agent conduct paired with it, by profile (dev, ops, nest), with stable rule IDs; successor to `repo-docs`.
- `rust-crossplatform-app` (audit, guide) — blueprint for one Rust codebase shipping to CLI/TUI/web/desktop/mobile/extension.
- `tui-components` (audit, guide) — ratatui component specs (menu, modal, toggle tree, sidebar navigation, split panes, floating windows, mobile view) and a web-UI-to-terminal vocabulary map.
- `ui-design` (init, update, workflow, guide) — design-first static TSX + Tailwind mock-ups with tokens, typed states, screenshot review, and a GPUI/web handoff.
- `vscode-dev-experience-pack` (debug) — VS Code extension debugging and data-collection playbooks.
- `create-release-workflow` (init, audit, update, debug) — generate a multi-platform Rust GitHub Actions release workflow.
- `publishing-platform-stores` (init, audit, update) — wire store submission (Microsoft Store, App Store, VS Marketplace, etc.) into a release pipeline.
- `git-workflow` (init, workflow) — initialize a GitHub repo or Gist; commit, push, tag, and cut a release.
- `slow-down` (guide) — early-stage ideation at the user's thinking pace, so they clarify the idea and decide in conversation.

Migrated from `wenskills` on 2026-09-02, then consolidated from 8 skills to 6 on 2026-09-09
(see [`docs/audit/2026-09-09-skills-consolidation.md`](docs/audit/2026-09-09-skills-consolidation.md)).

## License

MIT — see [`LICENSE`](LICENSE).
