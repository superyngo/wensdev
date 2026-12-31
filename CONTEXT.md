# CONTEXT

Entry point for all documentation in `wensdev`, a bundled set of Claude/agent skills for
cross-project software development. Root-level files (`README.md`, `CHANGELOG.md`, `LICENSE`) stay here;
everything else lives under `docs/`, inside a skill, in `service-inbox/`, or under `retired/` (a retired skill kept
read-only, never installed; [ADR 0021](docs/adr/0021-public-distribution-via-npx-skills.md)).

Guide: repo-guides 5.13.0
Profile: dev

| Folder | Holds | Canonical? | Lifecycle |
|---|---|---|---|
| [`docs/reference/`](docs/reference/README.md) | Current behavior: glossary, repo conventions | Yes — the only source of truth | Kept in sync with `skills/` |
| [`docs/adr/`](docs/adr/README.md) | Repo-level decisions that were expensive to reach and would be expensive to reverse | No — historical | Never edited; superseded by a new ADR |
| [`docs/spec/`](docs/spec/README.md) | Design records written before implementation | No — historical | Frozen once approved; only `Status:` changes |
| [`docs/plan/`](docs/plan/README.md) | Task-by-task implementation plans derived from a spec | No — historical | Frozen once shipped; only `Status:` changes |
| [`docs/plan/BACKLOG.md`](docs/plan/BACKLOG.md) | The one living tracker of open work; Done rows beyond the 10 most recent in [`BACKLOG-done.md`](docs/plan/BACKLOG-done.md) | No — live state | Never frozen while anything is open |
| [`docs/debug/`](docs/debug/README.md) | Handoff notes from investigations, with repro scripts | No — historical | Frozen once resolved; only `Status:` changes |
| [`docs/audit/`](docs/audit/README.md) | Point-in-time sweeps for bugs, dead code, inconsistency | No — historical | Frozen once findings are addressed; only `Status:` changes |
| [`docs/note/`](docs/note/README.md) | Topic knowledge true beyond this repo; lessons for the skills, with their delivery state | Yes, for what it states | Living; corrected in place |
| [`docs/memo/`](docs/memo/README.md) | The human's notes: ideas still forming, loose thinking, background | No — not evidence of behavior | Free-form; edited by people, by agents only on request |
| [`service-inbox/`](service-inbox/README.md) | Pointers to other projects' experience that may change a skill, waiting for triage | No | Capture queue; gitignored except `README.md`; triaged at session start |
| `docs/tmp/` | Scratch; `<agent>-scratch/` is gitignored | No | wensdev cuts no releases, so swept monthly (first session of the month): promoted, archived to `tmp/archive/YYYY-MM.tar.gz`, or trashed |

## The skills themselves

`skills/<name>/` is the shipped payload, not documentation about it. Each skill owns its
`SKILL.md` router plus whatever `references/` — and, where a decision needed recording, its own
`CONTEXT.md` and `docs/adr/` — it needs to travel as a self-contained unit. See
[ADR 0001](docs/adr/0001-skills-carry-their-own-docs-payload.md) for why those live inside the
skill rather than here. Each skill also carries a semver `metadata.version`, a `CHANGELOG.md`,
and declared capabilities ([ADR 0009](docs/adr/0009-skills-carry-a-version-and-capabilities.md);
shape in [`docs/reference/skill-anatomy.md`](docs/reference/skill-anatomy.md)).

| Skill | Scope |
|---|---|
| `wens-dev-principles` | UI, CLI, debugging, performance, multi-agent, sync, and user-file principles |
| `repo-docs` | Retired (ADR 0014), moved to `retired/repo-docs/` and not distributed (ADR 0021): kept read-only to resolve old `repo-docs <n>` citations; use `repo-guides` |
| `repo-guides` | Per-repo guide: document layout plus paired agent conduct by profile (dev, ops, nest, work), stable rule IDs; successor to `repo-docs` |
| `rust-crossplatform-app` | One Rust core shipping to CLI/TUI/web/desktop/mobile/extension |
| `tui-components` | ratatui component specs: menu, modal, toggle tree, sidebar, split panes, floating windows, mobile view; web-UI vocabulary mapped to TUI |
| `ui-design` | Design-first static mock-ups: tokens, page layout, TypeScript states, review, handoff to GPUI/web |
| `vscode-dev-experience-pack` | VS Code extension debugging and evidence collection |
| `create-release-workflow` | Tag-triggered multi-platform Rust release workflow |
| `publishing-platform-stores` | Store submission workflows hanging off that release |
| `git-workflow` | Repo init / Gist / commit-push-tag-release |
| `slow-down` | Early-stage ideation at the user's pace: lead / offer / space moves, parking lot, hand-off recap |
| `harvest-lessons` | User-invoked: turn a project's recent experience into lessons in its own notes and send a pointer to a skill repo's inbox, each lesson once |
| `taganize-design` | Design model for one pool classified only by tags: plain tags and path tags with a place in a tree, implied ancestors, one view where the tree (direct or subtree) and keyword filters stack, name checks, local edits (move, Link, Copy), a rename of one place or of a name everywhere, mixed selections and undo, folder-like interface guidance, bitmap index, agent calls; a stdlib reference core checks the design (`selftest`) and audits a tag export (`audit`) |
| `tagname-design` | Design model for naming tags: one name per concept with aliases, no dimension or relation in a name, atomic names, English names with owner-language labels, dimensions as parallel tagging prompts, a vocabulary with lifecycle and owner approval, and an optional root map for the organizer; a stdlib script audits a tag list or vocabulary (`audit`) |

## Reading order

1. [`docs/reference/glossary.md`](docs/reference/glossary.md) — the vocabulary every other file uses.
2. [`docs/reference/README.md`](docs/reference/README.md) — the repo map.
3. [`docs/adr/README.md`](docs/adr/README.md) — why the shape is what it is.
4. `CHANGELOG.md`: the three most recent `### YYYY-MM-DD` days — what changed recently.
5. [`docs/plan/BACKLOG.md`](docs/plan/BACKLOG.md) above `## Done` — open work.
