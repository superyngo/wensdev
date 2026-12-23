# Changelog — rust-crossplatform-app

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
