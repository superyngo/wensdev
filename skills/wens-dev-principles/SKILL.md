---
name: wens-dev-principles
description: Use when building or reviewing any user-facing UI (TUI, web, touch, app shell) — keyboard navigation, lists, text input, focus/selection, popups, inline editing, reorderable lists, cross-platform sharing, i18n, PWA. Also programs that save, move or delete the user's files, clients that sync a local copy of remote data, CLI conventions, error messages for user mistakes, debugging discipline, performance work, and multi-agent execution in worktrees. Applies even when the user never says "principles".
allowed-tools: Read, Grep, Glob
metadata:
  version: "2.7.1"
  capabilities: "audit guide"
---

# Wen's Development Principles

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `audit` | `/wens-dev-principles audit`, or reviewing code or a change against the principles | §Audit |
| `guide` | Building or reviewing UI, CLI, debugging, performance, multi-agent work, sync, or saving the user's files | §How to Use, §Domains |

## Overview

Cross-project engineering conventions — high-level and implementation-agnostic. These are
*principles*, not code: apply the spirit, pick the implementation that fits the stack.

This file is a **router only**. Every principle lives under `references/`, grouped by domain.
Universal coding conduct in one line each — minimal changes, "reproduce before and after",
commit and tooling rules — is *not* here; that is the agent instruction file's job. This skill holds the
domain conventions too detailed for it, including what "reproduce" and "measure" actually
require (the `debug` and `perf` domains). Concrete ratatui component specs that apply the `ui`
domain (menu, modal, toggle tree, sidebar) live in the `tui-components` skill. How pixel UI
*looks*, and how that look is agreed before code, lives in the `ui-design` skill. The data model
of tag-based organizers (one pool, path tags, tree and flat views) lives in the `taganize-design`
skill. Repository
documentation layout — `CONTEXT.md`, `docs/`, ADRs, backlog, changelog — lives in the
`repo-guides` skill, which pairs that layout with a per-profile agent conduct baseline (its predecessor
`repo-docs` is retired).

## How to Use

1. Open the domain's principle list below and match the surface you are building to a
   principle — default to it rather than inventing behaviour.
2. Follow that principle's link into a deep reference only when implementing its contract.

## Importance Grades

Every principle in every domain reference is tagged with one of three grades, prefixed inline
as `**[MUST]**` / `**[SHOULD]**` / `**[CONSIDER]**` immediately after its number:

| Grade | Meaning | Deviating |
|---|---|---|
| `MUST` | Violating it is a bug — the user directly experiences breakage or lost work/state. | Record an ADR (`repo-guides docs.deviation-adr`, `docs.adr-scope`). |
| `SHOULD` | Default behavior. Deviation is not automatically wrong but needs a stated reason. | One-line reason in the commit body. |
| `CONSIDER` | A recommendation to adopt where it fits; not a default. | No justification needed. |

These grades and the ADR/commit-reason rules govern the repos that *use* this skill. They do not
bind the maintenance of this skill itself: editing it needs no ADR. Its version and history
follow ADR 0009 (`metadata.version`, [CHANGELOG.md](CHANGELOG.md)).

## Domains

| Domain | Principle list | Scope |
|---|---|---|
| UI (all surfaces) | [references/ui/principles.md](references/ui/principles.md) | 35 principles (16 MUST / 18 SHOULD, three with an inline CONSIDER / 1 CONSIDER) + Common Mistakes: architecture, focus/selection, typed text, batch edits, late answers, error messages, unasked dialogs, keyboard & input, popups, reorderable lists, chrome/layout, web PWA |
| CLI (command-line programs) | [references/cli/principles.md](references/cli/principles.md) | 11 principles (7 MUST / 4 SHOULD) + Common Mistakes: argument degradation, error messages that show what is valid, output checked before the work, unknown is not absent, untrusted text on a terminal, XDG file placement, a database shared by processes, one writer per app folder, ambient-config leakage, next-step prompt vs hint, dependency checks |
| Debug (diagnosing and fixing defects) | [references/debug/principles.md](references/debug/principles.md) | 22 principles (10 MUST / 11 SHOULD / 1 CONSIDER) + Common Mistakes: evidence, re-measuring a filed cause, unproven causes, changing a rule that guesses, random and repeated edits, recorded responses, instrument choice, shared-layer fixes, cross-engine verification, observed vs assumed ordering, record-don't-bundle, sibling paths, regression tests seen failing, tests kept off real user files, flaky tests, evidence-only-where-it-ran, shipping the tested build |
| Perf (performance work) | [references/perf/principles.md](references/perf/principles.md) | 13 principles (5 MUST / 7 SHOULD / 1 CONSIDER) + Common Mistakes: phase profiling, choosing the axis, context vs algorithm, unmeasured fallback branches, reporting regressions |
| Agents (multi-agent execution) | [references/agents/principles.md](references/agents/principles.md) | 4 principles (2 MUST / 2 SHOULD) + Common Mistakes: absolute paths across checkouts, verifying a subagent's writes, auditing the other worktree |
| Sync (a local copy of remote data) | [references/sync/principles.md](references/sync/principles.md) | 14 principles (9 MUST / 5 SHOULD) + Common Mistakes: what to send, retries, writes that waited, deletions and older copies, first load, resuming, failures by source, the local copy, deadlines, periodic work, visible status |
| Files (files the user owns) | [references/files/principles.md](references/files/principles.md) | 9 principles (5 MUST / 4 SHOULD) + Common Mistakes: proof before deleting, the save contract, undo after a save, copy times, backups, checks on open, broken config, encodings, moving links |

## UI Deep References

| Topic | Reference | Principles |
|---|---|---|
| Single source of truth; cross-platform adaptation order; native surfaces; About/Help panel | [references/ui/single-source-and-cross-platform.md](references/ui/single-source-and-cross-platform.md) | `ui.single-source`, `ui.adapt-order`, `ui.native-surfaces`, `ui.about-panel` |
| Selection state model (committed + preview two-set) | [references/ui/list-selection-model.md](references/ui/list-selection-model.md) | `ui.two-set-selection` |
| Sticky-cursor viewport scrolling; preserving scroll across view swaps | [references/ui/scrollable-list-viewport.md](references/ui/scrollable-list-viewport.md) | `ui.sticky-cursor`, `ui.confirm-destructive` |
| Text field contract: move + select + edit + clipboard | [references/ui/text-editing-contract.md](references/ui/text-editing-contract.md) | `ui.text-editing` |
| Typed text that is not saved yet: forms, guards, drafts, debounce | [references/ui/typed-text.md](references/ui/typed-text.md) | `ui.typed-text-survives` |
| Popup / re-render / event contract for pointer UIs | [references/ui/pointer-ui-gotchas.md](references/ui/pointer-ui-gotchas.md) | `ui.toggle-close`, `ui.resize-aware`, `ui.truncate-not-push` |
| Downward-move index correction | [references/ui/reorder-index-offsets.md](references/ui/reorder-index-offsets.md) | `ui.reorder-index` |

## Debug Deep References

| Topic | Reference | Principles |
|---|---|---|
| Fourteen shipped bug classes with symptom, mechanism, and the rule that generalizes | [references/debug/case-library.md](references/debug/case-library.md) | all |

## Perf Deep References

| Topic | Reference | Principles |
|---|---|---|
| Bench harness, phase-profile table, cost-model traps, perf-report template | [references/perf/measurement-playbook.md](references/perf/measurement-playbook.md) | `perf.phase-profile`, `perf.degrading-axis`, `perf.context-first`, `perf.identical-output`, `perf.report-regression`, `perf.bench-harness`, `perf.measure-fallback`, `perf.ceiling-fails` |

## Citation Contract

Principles are cited **by domain and ID** — ADRs, specs, and code comments carry
`wens-dev-principles <domain>.<slug>` (e.g. `` `wens-dev-principles ui.focus-visible` ``,
`` `wens-dev-principles debug.moving-instrument` ``). `wens-dev-principles docs <n>` still means
`repo-docs <n>`, numbers unchanged; that skill is retired, and `repo-guides`
`references/migrations/from-repo-docs.md` maps each number to a rule ID.

- **IDs are never renumbered, reused, or given a new meaning.** A principle whose rule tightens
  (stricter wording, a higher grade) gets a new ID and the old one moves to the Retired table
  below; a relaxation or a clarification keeps its ID, since nothing that complied becomes
  non-compliant.
- A pre-2.0.0 citation — `wens-dev-principles <domain> <n>`, or the legacy
  `ui-design-principles <n>` meaning `ui` — maps through
  [references/migrations/v1-to-v2.md](references/migrations/v1-to-v2.md).

## Retired

| ID | Successor | Retired in |
|---|---|---|

## Adding a Domain

Add `references/<domain>/principles.md`, give its principles `<domain>.<slug>` IDs directly (no
number to assign), and add one row to Domains. Deep material goes in sibling files under the
same folder; each domain also gets a `## <Domain> Deep References` table if it has sibling
files. Keep this file a router — no principle text inline.

## Audit

Read-only: check code, a change, or a repo against the domains that apply, and change nothing.

1. Pick the domains from what is under review: a user-facing surface → `ui`; a command-line
   program → `cli`; a fix → `debug`; a performance change → `perf`; multi-agent work →
   `agents`; a client that caches or edits remote data → `sync`; a program that saves, moves or deletes
   the user's files → `files`.
2. Walk each domain's principle list, `MUST` first, then `SHOULD`, plus its Common Mistakes.
   Open a deep reference when a principle's contract is in play.
3. Report one row per finding: `wens-dev-principles <domain>.<slug>`, grade, file and symbol,
   what breaks. A deviation already recorded (an ADR for `MUST`, a commit reason for `SHOULD`)
   is listed as accepted, not as a finding. `CONSIDER` items are suggestions only.
