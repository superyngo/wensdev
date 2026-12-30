# Changelog — rust-crossplatform-app

## [1.3.2] - 2026-12-30

- SKILL.md and architecture.md say where the blueprint comes from, without rating it. No rule changes.

## [1.3.1] - 2026-12-29

- windows.md: `%~dp0` works only for a target on the same drive; what to write for one on another drive, and `%` doubled in
  a written path.

## [1.3.0] - 2026-12-26

- New reference windows.md: how to drive PowerShell and `cmd` from another program (code pages, quotes, literal paths,
  exit codes, localized output). The Windows section of platform-practices.md moved there unchanged.

## [1.2.2] - 2026-12-25

- packaging-release.md: names the reference that builds an MSIX package; the Microsoft Store needs no signing by the
  developer. No artifact change.

## [1.2.1] - 2026-12-25

- packaging-release.md: the MSIX alias details moved to `desktop-msix-cli-alias.md` in `publishing-platform-stores`.
  No artifact change.

## [1.2.0] - 2026-12-25

- platform-practices.md, new section Windows: hardlinks used as file links, paths in batch files, `start`,
  one-line PowerShell installers, and how to test them on a CI runner.
- Tauri: the fs scope skips dot-paths; the predefined Quit skips the close event. Web: a service worker stores
  redirected pages as plain copies. VS Code: a webview edit carries the text it started from.
- packaging-release.md: publishing to the VS Marketplace with a personal access token is retired; the token kind
  stops on 2027-01-27.
- No artifact change.

## [1.1.2] - 2026-12-23

- TUI testing: a short pty test of the built binary is part of verification, as `tui-components`
  requires; only long-lived background processes stay banned.
- One `wens-dev-principles` citation uses its ID; the description drops its example questions. No
  artifact change.

## [1.1.1] - 2026-12-09

- Wording: the `docs/` layout comment says `AGENTS.md`-style skeleton (was `CLAUDE.md`), matching `AGENTS.md` as the instruction file.

## [1.1.0] - 2026-12-09

- Adds `audit` (§Audit): a read-only review of a repo or change against this skill, reporting
  each finding with the rule it breaks. No artifact changes.

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: guide.
