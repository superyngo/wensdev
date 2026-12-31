# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### 2026-09-29

- Prompt-audit fixes across the skills:
  - `wens-dev-principles` docs: the status audit used `rg -L`, which is ripgrep's `--follow`,
    not "files without match", and its shell glob errors on the empty folders a fresh repo
    has. Now `rg --files-without-match … --max-depth 1 -g '*.md' -g '!README.md'`; the init
    checklist expects it to print nothing.
  - `Resolved` is allowed on `plan/BACKLOG.md` (principle 8 and the status table now agree
    with the backlog section); the pass-1 checklist names folder `README.md`s as undated too.
  - `rust-crossplatform-app`: the router lists all seven testing gates instead of "five".
  - `git-workflow` Init points at `wens-dev-principles` docs §Repo initialization for the
    `docs/` layout.
  - `vscode-dev-experience-pack`: dropped the generic "Git Safety" commands section.
- Resolved the audit's open decisions:
  - `publishing-platform-stores` VS Marketplace/Open VSX workflow now follows the skill's own
    rule: a `ref` input (defaults to `tag`) for checkout, plus an optional unused `run_id` so
    the gate's single `-f run_id` dispatch line is accepted; checklist step 5 says the same.
  - ADR 0002 (selective publish gate) status: accepted — running in production.
  - `create-release-workflow`: `aarch64-pc-windows-msvc` added as an optional target;
    `packaging-release.md` marks Windows arm64 optional. Release action pinned to
    `softprops/action-gh-release@v3` (Node 24; v1 ran on Node 16).
  - Mac App Store reference uploads with `xcrun iTMSTransporter` and installs the API key as
    `~/.appstoreconnect/private_keys/AuthKey_<KEY_ID>.p8`; the unused `notarytool
    store-credentials` step and the `altool` upload are gone.
  - `git-workflow` R.5.3 moves the existing `[Unreleased]` body verbatim under the new version
    heading, drafting from commits only when it is empty.

### 2026-10-01

- `wens-dev-principles` docs domain: added principle 4 (documents are written in English) and
  renumbered the 21 principles by section (1, 2, 15 unchanged); updated all in-skill references.
  Numbers are no longer frozen, and the skill's own maintenance is exempt from its ADR rules.

### 2026-10-12

- Added the `tui-components` skill: ratatui 0.30 component specs for menu/dropdown/context
  menu, modal/dialog/confirm, toggle tree, and sidebar list navigation, each with state,
  geometry, render, input, edge cases, and acceptance; shared contracts (frame hit map, overlay
  stack, keymap, mouse, geometry safety, display width, theme roles, persistence by id); a
  catalog mapping the web UI vocabulary to terminal equivalents; and an ecosystem catalog of
  crates checked against ratatui 0.30, with herdr as the reference application. Every Rust
  snippet compiles and is unit-tested against ratatui 0.30. Design record:
  `docs/spec/2026-10-12-tui-components-skill.md`; later phases tracked in the new
  `docs/plan/BACKLOG.md`.
- `wens-dev-principles docs 4` now also covers skills: English throughout, except passages in
  guidance whose subject is a specific language (e.g. Chinese typesetting), which may use that
  language where needed.

### 2026-10-13

- skill(tui-components): add `split-panes.md` (split tree, one-cell shared dividers, drag-to-resize,
  preset layouts with identity-preserving re-tiling) and contract C11 "Drag sessions". Fix the
  hit-map push order in `menu-dropdown.md`/`modal-dialog.md`: the body went last, which shadowed
  every row under last-wins hit testing; it now goes first. Add a target → menu example and the
  pty/SGR-mouse real-artifact test row. Worked out on the `wens-tui-lab` demo.
- skill(tui-components): add `floating-windows.md` (z-order as Vec order, move/resize drag
  sessions, hidden snap grid shown during drag, edge snap, maximize/restore, taskbar in creation
  order, per-target right-click menus) and catalog rows for floating windows and the taskbar.
  Note the pyte orphan-cell caveat in contracts C10.

### 2026-10-14

- skill(tui-components): link the worked-demo references to the public
  [wens-tui-lab](https://github.com/superyngo/wens-tui-lab) repo, and list it under SKILL.md References.
- skill(tui-components): touch targets must be at least 2 rows × 5 columns (contracts C12), from
  on-device feedback: cell-exact taps don't make 1-row targets finger-friendly. Mobile shell app
  bar, tab bar (icon over label) and snackbar become 2 rows; bottom sheet grabber, items and
  Cancel become 2 rows, and the half detent grows to 2/3 of the height so an action sheet still
  fits with the keyboard open. Acceptance adds a hit-map size test.
- skill(tui-components): add mobile view specs: `mobile-shell.md` (width breakpoint, app bar,
  stack navigation, bottom tab bar, FAB, snackbar with undo instead of confirm, damped wheel,
  pull-to-refresh, tick loop), `bottom-sheet.md` (scrim, grabber detent, 2-row destructive items)
  and `swipe-actions.md` (tap/key/drag paths to one reveal state). New contract C12 Touch input
  (Termux gesture table, act-on-release, soft-keyboard reflow). Catalog: FAB, swipe actions, pull
  to refresh, bottom sheet, snackbar, bottom navigation and app bar. Contracts C10 now says pyte
  orphan cells are an emulator artifact. Worked out on `wens-tui-lab`.

### 2026-11-03

- skill(ui-design): add a design-first static mock-up skill (TSX + Tailwind v4 → script-free
  HTML, reviewed before app code), adapted from OpenCut's `ui-design`. Adds what that version
  left unenforced: role-named tokens for text sizes, radii and shadows (not just colours) with a
  literal-value audit, a GPUI-mappable CSS subset with margin notes for the rest, TypeScript rules
  (`deno task check` before build, state unions, `ColorToken` props, `on*`/`className` as type
  errors), a fixed-width screenshot task, and a Tailwind → GPUI/web handoff. Ships a runnable
  `scripts/scaffold/`.

### 2026-11-12

- skill(repo-docs): split the `docs` domain out of `wens-dev-principles` into its own skill.
  Both reference files move unchanged to `skills/repo-docs/references/`; no principle is
  renumbered. New citations are written `repo-docs <n>`, and `wens-dev-principles docs <n>` is a
  permanent alias, so no citing document changes. The new router maps tasks to principles and
  lists the procedures (repo init, changelog and tmp archiving, status audit, documentation
  audit). `wens-dev-principles` drops the docs triggers from its description and now has five
  domains; `git-workflow` init points at `repo-docs`. Decision: ADR 0003; design record:
  `docs/spec/2026-11-12-repo-docs-skill.md`. Follow-ups T4-T6 in `docs/plan/BACKLOG.md`.
- skill(repo-docs): replace "archive `tmp/` when stale" with a sweep procedure run at each
  release. Principle 13 keeps its number and grade; §Archiving tmp/ becomes §Sweeping tmp/:
  inventory, classify (Promote / Regenerable / Stale / Live), report and wait for approval every
  time, then archive tracked files and move untracked files and build output to the OS trash,
  never `rm`. `git-workflow` release offers the sweep as its last step. Measured across 19
  repos: 1817 MB of `docs/tmp/`, 93% build output, 5 repos ever archived. Follow-up T7 in
  `docs/plan/BACKLOG.md`.
- skill(repo-docs): add `docs/memo/`, a free space for people, as principle 22 (`CONSIDER`,
  appended; no number moves). Any filename, structure, or language; no `Status:`, no freeze, no
  required index. Not canonical, and agents edit it only on request. Principle 2 becomes "these
  seven, plus `memo/` where used"; principle 4 exempts it from English; the `tmp/` sweep can
  promote into it; new repos get `docs/memo/README.md` at init. This repo adds its own
  `docs/memo/`. Decision: ADR 0004.

### 2026-11-18

- Added the `slow-down` skill: early-stage ideation at the user's thinking pace, one move per
  turn (Lead / Offer / Space), a parking lot for foreseen issues, and a Decided / Still open /
  Parking lot recap on hand-off. Listed in `CONTEXT.md`, `README.md`, and `plugin.json`.

### 2026-11-19

- skill(repo-docs): add profiles, `docs/note/`, finding routing, and an ADR scope test, derived
  from an operations repo built on the skill. New principles 23 (`note/`: living, topic-named
  knowledge, `## Cases` back-links, no lessons-learned catch-all), 24 (route each finding by its
  nature; a lesson edits the procedure step itself), and 25 (`Profile:` line in `CONTEXT.md`).
  Principle 2 admits optional `note/`; 13 sweeps at the profile's cadence when there are no
  releases; 16 limits ADRs to decisions expensive to reverse and meant to stay fixed — never
  procedures, and in development weighed by stage and room to switch. New
  `references/profiles/` (contract, `dev.md`, `ops.md`) and layout sections §Where a finding
  goes and §ADR scope. No existing number moves. See ADR 0005.
- skill(repo-docs): give agent scratch a shape and an exit. Principle 13: one dated directory
  per task under `docs/tmp/<agent>-scratch/`, each script opening with its purpose and how to
  run it; clones, mirrors, downloaded pages, and `__pycache__/` count as regenerable; backups
  (a `.git` copy, `*.orig`, `*-backup*`) are never stale by age. Principle 14: the agent that
  made the scratch triages it at task end, before reporting done. New layout section §Scratch
  shape and task end; §Sweeping tmp/ gains a Backup class. Measured across 18 repos: flat
  numbered files (`q3.py` … `q9.py`) that cannot be triaged, and 12 conclusions left in
  gitignored scratch in 6 repos. Grades and numbers unchanged.
- skill(repo-docs): add the `life` profile and let a profile map the folder set. Principle 25:
  a profile may replace `spec/`, `plan/`, `debug/`, `audit/`, and the backlog's location with a
  subject-organized layout (e.g. `areas/<area>/`) and name extra root files, provided its
  mapping table gives each one exactly one lifecycle class from the closed list in
  `profiles/README.md`. Principles 1, 2, and 19 defer to that mapping. New classes: event log
  (dated, frozen on write, no `Status:`), capture queue, outside git. New `profiles/life.md`,
  built from `~/life`: areas with living README and BACKLOG, event logs, decisions, and
  out-of-git files; root `NOW.md` and `INBOX.md`; a weekly NOW rewrite triggered when
  `Week of` is over 7 days old; cross-cutting checks in an area of their own; other repos'
  systems indexed only. See ADR 0006.
- docs(plan): backlog T8 (ADR index is missing 0005) and T9 (`~/life` adopts the `life` profile).
- docs(adr): index ADR 0005 in `docs/adr/README.md` (backlog T8).
- docs(plan): close backlog T7 (`.gitignore` already ignores scratch) and T9 (`~/life` adopted the `life` profile).

### 2026-11-20

- docs: align with repo-docs rules — `Profile: dev` in `CONTEXT.md`; audit 2026-09-09 line 2
  trimmed to the bare `Status: Resolved (2026-09-09)`, its follow-up note moved to the
  `docs/audit/README.md` row note; `docs/plan/README.md` carries the template's BACKLOG line;
  `publishing-platform-stores` ADR index statuses dated (`Implemented (YYYY-MM-DD)`).
- docs: repo-docs wave B — BACKLOG gains `Pending verification` and `Awaiting external`
  sections, T6 closed (both skills linked since 2026-11-12), T8 cites its hash; the structure
  check is copied to `scripts/check_structure.py` (skips `docs/tmp/`) and `reference/` points
  at it; `CONTEXT.md` sets a monthly tmp-sweep cadence and lists BACKLOG in the reading order;
  CHANGELOG day headings reordered; plugin description names `repo-docs`.
- docs(spec): draft `my-home` skill spec: a home-directory steward with a `~/Docs` notebook, `~` as a
  whitelisted git repo, and a one-line `~/AGENTS.md` pointer; standalone, not a repo-docs profile.
- docs(spec): `my-home` recast as an init-type skill (`init`/`update`); standing guidance moves to
  home files (`~/AGENTS.md` safety floor, `~/Docs/GUIDE.md`), templates carry version markers.
- feat(my-home): new init-type skill — `init`/`update` lay down and upgrade `~/AGENTS.md`,
  `~/Docs/GUIDE.md` and the notebook, and the whitelisted `~` git repo; templates and per-OS
  commands in `references/`. Spec shipped.

### 2026-11-21

- docs(plan,audit): promote `wens-tui-lab`'s gitignored scratch plan into frozen records —
  `docs/plan/2026-10-13-tui-demo.md` (Shipped 2026-10-14) and
  `docs/audit/2026-10-13-tui-demo-mobile-view-evaluation.md` (Resolved 2026-10-14); indexed in
  both folder `README.md`s.

### 2026-11-22

- feat(skills): fold lessons from `agm` v0.18.0 into skills. `wens-dev-principles` CLI domain
  gains section D — principle 4 (SHOULD): a next step the tool owns is a confirm prompt that
  runs it in place, an external command is a printed hint; principle 5 (MUST): every tool
  checks its runtime dependencies and reports each missing one with a platform install hint,
  never failing silently — plus a Common Mistake on Windows `dirs::home_dir()` ignoring `HOME`
  in test isolation. `create-release-workflow` gains a default VirusTotal scan of Windows
  artifacts (`crazy-max/ghaction-virustotal@v5`, `VT_API_KEY` guard, `environment:` for
  environment secrets, links spliced into the release body).
- fix(tui-components): trim description 703 → 426 chars to fit the 550-char budget; `check_structure.py` passes.

### 2026-12-08

- docs(plan): BACKLOG T10 — six open design points for the `repo-docs` life profile from `~/life` ADR 0003 (service inbox, `bin/`), plus the owner's direction to converge life's positioning on the agent's central entry point.

### 2026-12-09

- feat!: retire the `my-home` skill (ADR 0007); the life base, renamed `~/wenest`, is the one assistant entry point. Spec marked Retired; README, CONTEXT, plugin description updated; BACKLOG T4 and T10 record what is reusable from it and the owner's decisions on the base.
- docs(plan): T10 evidence path `~/life` → `~/wenest` (the base was renamed; wenest ADR 0004).
- docs(plan): add T11 — standardize agent instruction files from `CLAUDE.md` to `AGENTS.md` across repos (owner request; survey and open design points in the row).
- docs(plan): T10 point (7) — wenest repo skills (wenest ADR 0005) have no slot in the life profile.
- skill(repo-docs): extend the `ops` profile from three weeks of practice in the operations repo it was built from. Plan contents: an evaluation closes as `Superseded by` its MOP; open decisions answered once and copied in with date; pilot then batch, with pilot fixes edited into the steps first; execution-log entries name time, host, who ran it, approval, privilege, and the host-side trail; recurring MOPs become `reference/` runbooks. Status roll-ups live in `plan/` and only link. Ownership findings edit the responsibility matrix; malware samples are prose only. Conduct gates listed by kind, runbook steps link the gate. External evidence store indexed in `reference/`. Cadences add a weekly lifecycle check, a window close-out, and a BACKLOG `## Recurring` section; changelog entries are written to cut period reports. Four new common mistakes. Core: a principle 14 mistake (living docs citing gitignored scratch) and a backlog-template rule that a profile may add non-finding sections.
- docs(spec): `repo-guides` skill spec (Draft) and ADR 0008 — a successor beside `repo-docs` where each profile ships layout and paired conduct; BACKLOG T11.
- docs(glossary): add **Rule** and **Namespace** (repo-guides); **Grade** covers rules too.
- docs(spec): repo-guides spec revised after review — Rule/Namespace terms (glossary), `conduct.*`, pinned MUST lines, `Overrides:`, versioning, profile `nest` replaces `life`.
- feat(repo-guides): new skill `repo-guides` (ADR 0008, spec shipped) — core `docs.*`/`conduct.*` rules, lifecycle classes, templates with version markers, procedures, profiles `dev`/`ops`/`nest`, migration from `repo-docs`; `check_structure.py` checks rule IDs, `Leaves:`, `Tightens:`, Retired, profile sections, and a target repo's pinned rules (`--guide-repo`); `repo-docs` marked frozen with a successor pointer; glossary duplicate Rule/Namespace entries removed, Profile and Lifecycle class widened; BACKLOG T4/T10 retargeted, T11 done.
- docs(adr): ADR 0009 — every skill carries a semver `metadata.version`, a skill `CHANGELOG.md`, declared capabilities (`init` `audit` `debug` `workflow` `guide`, secondary `update`), and artifact markers stamped `@<version>`; `skill-anatomy.md` gains §Capabilities, §Version, §Artifact markers, §Update; glossary adds Skill version, Skill changelog, Capability, Artifact marker; plan `2026-12-09-skill-versions-and-capabilities.md` (batch 1 approved); BACKLOG T12–T16.
- feat(skills): baseline every skill at `metadata.version` 1.0.0 with declared `metadata.capabilities`, a `## Capabilities` table, and a skill `CHANGELOG.md` (ADR 0009); `check_structure.py` parses nested `metadata` and checks semver, capability set and rules (≥1 primary, `update` needs `init`), table vs metadata, changelog head vs version, migrations per MAJOR, artifact marker ownership and consistency, `update` needs a marker; README lists capabilities; CONTEXT points to ADR 0009; BACKLOG T16 adds the non-strict YAML frontmatter of `repo-docs` / `repo-guides`.
- feat(repo-guides): 1.1.0 — capability `update` (procedures §Update: baseline from `Guide:` and markers, skill changelog since, new rules checked, template changes as hunks the owner accepts or skips, markers restamped); `argument-hint: [init|audit|update]`; `Guide: repo-guides <version>` semver (legacy `v1` = 1.0.0) and markers stamped `@<version>`; templates `context`/`instructions` v2; audit reports version drift; `check_structure.py --guide-repo` checks the `Guide:` version and markers; BACKLOG T4 narrowed to `archive` + skeleton script; plan batch 1 landed.
- feat(create-release-workflow): 1.1.0 — capabilities `audit` (read-only checklist of the workflow's MUSTs) and `update` (changes from the skill changelog, or audit findings when the baseline is unknown, offered as hunks; marker restamped); the generated `release.yml` starts with marker `release v1 @<version>`; `argument-hint: [init|audit|update]` (plan C4).
- feat(publishing-platform-stores): 1.1.0 — capabilities `audit` (read-only checklist of the publish gate and per-store workflows) and `update` (changes from the skill changelog, or audit findings when the baseline is unknown, offered as hunks; markers restamped); `publish-gate.yml` and every store snippet start with marker `publish-<store> v1 @<version>`; `argument-hint: [init|audit|update]` (plan C5).
- feat(ui-design): 1.1.0 — capability `update` (scaffold changes since each file's marker, from the skill's git history or `### Artifacts`, offered as hunks; markers restamped; `deno task build`); the five scaffold-owned files (`deno.json`, `build.ts`, `shot.ts`, `jsx-runtime.ts`, `page.tsx`) start with marker `<artifact> v1`, stamped on copy; a scaffold file without a marker is v0, the pre-marker template in the skill history; BACKLOG T17 records that `repo-guides` §Update misses changes when a repo is two or more template versions behind (plan C6).
- feat(skills): 1.1.0 — `rust-crossplatform-app`, `tui-components`, `wens-dev-principles` gain capability `audit` (read-only §Audit against the doctrine and references, contracts C1–C12 and spec Acceptance lists, and the principle lists by grade); `wens-dev-principles` maintenance note points to ADR 0009 instead of "history is not kept"; plan shipped, BACKLOG T12 done (plan C7).
- fix(repo-guides): 1.1.1 — §Update step 4 takes a template change as the cumulative diff from just before the commit that introduced `v<N+1>` to `HEAD`; the old `git log -p -S` form missed steps after `v<N+2>` (repo three or more versions behind); BACKLOG T17 done.
- docs(plan): BACKLOG T10 rewritten against what `~/wenest` runs (ADR 0003–0005): owner's positioning decisions (a)–(e) kept, ten points each stating the practice and what stays open (service inbox ownership and tracking, session-start triggers, `bin/` tool rules, repo skills, incubator, home-file rules, face-value confirmations); acceptance targets the `repo-guides` `nest` profile and wenest's migration to it.
- docs(plan): BACKLOG T18 — evaluate and optimize the `repo-guides` conduct guidance as a whole (core and profile rules against live instruction files).
- fix(skills): `repo-guides` 1.1.2, `repo-docs` 1.0.1 — frontmatter `description` quoted so it parses as strict YAML; glossary **Grade** no longer reads "a **Rule** or a **Rule**"; the `repo-guides` Done row in BACKLOG renumbered T11 → T19 (ID clash with the open T11); BACKLOG T16 done.
- docs(plan): BACKLOG T5 closed (fixed by `51f8808` on 2026-11-22, row left open); T18 raised to P2 (owner).
- docs(plan): BACKLOG T10 lands now without an observation period, its points (9)–(10) move to T18; T11 records the owner's decision (`CLAUDE.md` = `@AGENTS.md`, skills first); new T20 — which instruction files each agent tool loads, with the Claude Code 2.1.340 results.
- feat(skills): repo-guides 1.2.0 — new rule `docs.instruction-file` (SHOULD): `AGENTS.md` holds the instructions and `CLAUDE.md` is the single line `@AGENTS.md`; `init`, `audit` and the repo-docs migration follow it, and `check_structure.py --guide-repo` notes a `CLAUDE.md` that is anything else. wens-dev-principles and rust-crossplatform-app 1.1.1 stop naming `CLAUDE.md`. ADR 0010; BACKLOG T11 skills part done.
- docs(plan): BACKLOG T10 records the owner's answers on the `nest` profile points; (5) and the two-inbox question stay open.
- docs(plan): BACKLOG T10 records the owner's one-queue choice (retire `INBOX.md`); T20 adds that Claude Code does not discover `.agents/skills/`.
- docs(plan): BACKLOG T10 records the owner's choices: tools unify in `scripts/` across profiles (host-OS dependencies for ops/nest), repo skills go to core as CONSIDER, core evaluated first.
- feat(skills)!: repo-guides 2.0.0 — core carries the rules every profile shares (`conduct.verify-real`, `conduct.no-secrets`, `conduct.backup-outside-git`, `conduct.read-only-first`, `docs.tools` in `scripts/`, `docs.repo-skills`, `docs.service-inbox`, `docs.one-home`); `ops`/`nest` service-inbox MUST; `nest` settled; migration `v1-to-v2.md`; ADR 0011.
- docs(plan): close T10 — `~/wenest` on repo-guides 2.0.0 `nest` (wenest `a671c85`), 1min-daily caller path (`f8eda1c`); T11 notes wenest done
- docs: fix a wrong reference — macmini-ops has no OPS-23; ADR 0011 and the T10 Done row now point to T11, where macmini-ops adopts repo-guides 2.0.0 with its `AGENTS.md` move
- docs(plan): close T11 — every repo keeps its instructions in `AGENTS.md` with `CLAUDE.md` = `@AGENTS.md`; macmini-ops on repo-guides 2.0.0 `ops`
- docs(reference): instruction-file loading matrix for Claude Code and omp; `repo-guides` 2.0.1 cites it; close T20
- docs(audit): conduct rules whole-set audit (T18), 12 findings and 2 decisions awaiting the owner
- feat(repo-guides): 3.0.0 lands the T18 conduct audit (task-commit and service-inbox MUST in core, dev.bugfix-report, new SHOULDs, relaxations keep their IDs); T18 closed
- fix(create-release-workflow): 1.1.1 — the VirusTotal and Version Consistency Gate snippets move to `references/`; `SKILL.md` keeps a short summary and routes to them; close T15
- feat(scripts): `check_structure.py --artifacts <repo>` scans a target repo's own files for every `<skill> template <artifact> v<N>` marker across all skills and reports each behind the skill's current `v<N>` or `@` version; `docs/reference/skill-anatomy.md` documents it; close T14
- feat!(wens-dev-principles): 2.0.0 — all 58 principles cite a stable `<domain>.<slug>` ID instead of a number (ID policy and Retired table as `repo-guides`, `references/migrations/v1-to-v2.md`); `tui-components` 1.1.1 updates its ~50 citations to match; glossary **Domain** and the Grades table's ADR-deviation reference updated; close T13
- feat(repo-guides): 3.1.0 — new `archive` entry point (capability `workflow`) routing to the existing procedures §Archive the changelog; new `scripts/skeleton.py <repo> --profile dev|ops`, a create-if-absent initializer that reads the skill's own references/ at run time; close T4
- docs(plan): BACKLOG re-verified T1–T3 against wens-tui-lab and rewrote T1/T2/T3 acceptance to the owner's 2026-12-09 decisions (lab is the example repo and gallery; specs written from lab code; unpublished workspace crate); new T21 (`skeleton.py` pins lack the rule text); ratatui Watching row re-read (0.30.2, 0.31 unreleased). Same pass, outside this repo: live old principle-number citations fixed (sshi `d2dbc7a`, wens-tui-lab `5114bf0`; frozen records left as is), wenest `97d62cb` and macmini-ops `70a9a09` re-pinned to repo-guides 3.1.0, wens-tui-lab `7bf0a10` adopts repo-guides 3.1.0 profile dev
- fix(repo-guides): 3.1.1 — `scripts/skeleton.py` pins in `AGENTS.md` carry the template's rule text (core) and the profile Conduct table's Rule text, not a "see references" stub; close T21
- docs(tui-components): 1.1.2 — every component spec's Acceptance ends with a `Lab:` paragraph (wens-tui-lab files, symbols, tests); the lab gains a gallery mode with sidebar-nav and toggle-tree (`dd4f2a3`) and tests for every earlier Acceptance item (`5af8a50`); close T1

### 2026-12-10

- docs(tui-components): 1.2.0 — key-hint-bar, toast and progress-spinner specs written from wens-tui-lab (`90e65c6`..`a80d4ee`, 126 tests); catalog rows Specified; T3 batch a
- docs(tui-components): 1.3.0 — tabs, choice-controls (checkbox / radio / switch) and breadcrumb specs written from wens-tui-lab (`229506f`..`ff0185d`, 147 tests); catalog rows Tab, Checkbox / Radio, Toggle / Switch, Breadcrumb Specified; T3 batch b
- docs(tui-components): 1.4.0 — tooltip, table and command-palette specs written from wens-tui-lab (`a80e489`..`6832602`, 181 tests); catalog rows Tooltip, Table, Command palette Specified; close T3 (all nine rows done)
- docs(plan): close BACKLOG T2 — wens-tui-lab `9055801` is a cargo workspace whose unpublished `wens-tui-kit` crate holds theme roles, frame hit map and popup geometry; the overlay stack moves to new T22 until overlays really nest
- docs(plan): BACKLOG T22 (lab overlay stack) moves from Open to Watching — trigger-gated, and TUI work is not being pushed now
- ADR 0012: skills ignore how they are deployed and take no rules from user-level instructions;
  on a contradiction the user-level instructions win, except `conduct.no-destroy`,
  `conduct.no-secrets`, `conduct.backup-outside-git`, and `ops.remote-gate`, where the stricter
  applies. Supersedes the repo-guides spec's decision 16. Glossary gains **User-level
  instructions**; BACKLOG T23 holds the standalone conduct review, to run with the two
  agent-practice summaries in `~/wenest/areas/dev/log/`.
- `repo-guides` 3.2.0: user-level instructions win a contradiction except for four safety rules
  (ADR 0012); new procedures §Fledge for moving a nest `incubator/` project into its own repo
  with `init` first; `skeleton.py` also lays down `docs/note/`, `docs/tmp/.gitkeep`, and
  `scripts/README.md` in every profile.
- `docs/reference/skill-anatomy.md`: the skill changelog's missing `[Unreleased]` section is
  explained by the version bump on every payload commit, no longer by how skills are installed
  (ADR 0012 decision 4; ADR 0009's decision unchanged).
- `git-workflow`, `slow-down`, `wens-dev-principles`: point to `repo-guides` instead of the
  frozen `repo-docs` (PATCH each). BACKLOG T24 (migrate the 24 repos still on `repo-docs`) and
  T25 (retire `repo-docs` after T24, removal only on the owner's explicit word).
- `docs/audit/2026-12-10-conduct-on-merits.md` (T23, Draft): every `repo-guides` conduct rule
  judged on its own merits with the Osmani and Isenberg write-ups as input; seven proposals
  (P1–P7) await the owner's decision, none applied.
- `repo-guides` 4.0.0 (T26, closes T23): the seven approved proposals of
  `docs/audit/2026-12-10-conduct-on-merits.md`. New IDs `conduct.align-done`,
  `nest.file-dated-fact`, `nest.owner-decides`, `dev.diff-review`; `conduct.approve-change` gains
  an owner-written authorization list (`docs.authorization-list`); new SHOULD `conduct.handoff`,
  `conduct.report-conflict`; migration `v3-to-v4.md`; instructions template v6.
- T24: the 24 repos still on the frozen `repo-docs` adopt `repo-guides` 4.0.0, one local commit
  each (`docs/plan/2026-12-10-migrate-repo-docs-repos.md`); wensdev gains `AGENTS.md`
  (instructions v6, dev pins, four repo rules) and `CLAUDE.md` = `@AGENTS.md`, `Guide:` in
  `CONTEXT.md`. T25 unblocked; new BACKLOG T27 (checker notes on quoted template markers), T28
  (dev tmp-sweep cadence without releases).
- `repo-guides` 4.1.0 (T28, ADR 0013): the dev profile sweeps `docs/tmp/` monthly in a repo that
  cuts no releases; house-listings and sshdr keep their own cadence with `Overrides: docs.tmp`,
  wenskills adopts monthly.
- `check_structure.py --guide-repo` (T27): template markers in inline code and in `repo-guides`'
  own `templates.md` are no longer read as the repo's copies.
- `repo-docs` retired (T25, ADR 0014): description and live pointers say so (`repo-docs` 1.1.0,
  `slow-down` 1.0.2, `wens-dev-principles` 2.0.2); the files stay read-only for old citations.
- docs(spec): repo-guides work profile and init survey (T29, Draft) —
  `docs/spec/2026-12-10-repo-guides-work-profile-and-skills.md` plans three phases:
  repo-guides 4.2.0 (VCS optional, remote policy per profile, workstation survey, recommended
  skills installed at init), 4.3.0 (`work` profile with Adopt and pointer files), and new skills
  `local-resources`, `office-automation`, `outlook-ops`.
- docs(spec): T29 spec grill round (decisions 23–29) and approval; docs(plan): repo-guides 4.2.0
  plan (T29 phase 1, Draft) — `docs/plan/2026-12-10-repo-guides-4.2.0.md`.
- chore(scripts): `check_structure.py --guide-repo` checks the `VCS:` value (`git` or `none`), a
  non-empty `Backup:`, and that `## Skills` links resolve to `.agents/skills/<name>/SKILL.md`, an
  installed skill also carrying its license file; a flat pre-4.2.0 table counts as repo skills
  (T29 phase 1, task A).
- feat(repo-guides): 4.2.0 — VCS optional (`VCS: git|none`, task snapshot as undo, IDs kept),
  remote policy per profile (`dev.remote`, `ops.no-remote`, `nest.no-remote`), `Backup:` for repos
  with no remote, §Initialize as Survey → Skeleton → Skills → Backup with new
  `references/survey.md` and `references/skills.md`, `context` v3 and new `workstation` v1
  templates, `skeleton.py --vcs`. ADRs 0015–0017; glossary gains VCS line, Task snapshot, Backup
  destination, Workstation survey, Recommended skill, Repo skill, Installed skill (T29 phase 1).
- docs(plan): repo-guides 4.3.0 plan, T29 phase 2 (Draft)
- chore(scripts): `--guide-repo` checks `Location:` in each `projects/*/README.md` of a `work` repo (T29 phase 2)
- feat(repo-guides): 4.3.0 — `work` profile (5 MUST, 11 SHOULD), procedures §New project and §Adopt, location check in audit, templates `project-readme`, `playbook`, `security`, `pointer`, `skeleton.py --profile work`; a new profile no longer needs a real repo (ADR 0018); glossary gains Base, External project, Linked repo, Pointer file, Adopt (T29 phase 2)
- feat(repo-guides): 4.4.0 — `work` MUST rules hold against user-level instructions (ADR 0019); `instructions` template v7 adds `VCS: none` readings; wensdev updated to 4.4.0; T29 closed, phase 3 skills parked

### 2026-12-11

- feat(repo-guides): 4.5.0 — Windows field report fixes: core SHOULD `conduct.write-encoding`, `work.base-local` checks the path itself, skeleton run as `uv run --no-python-downloads <file>`, survey Windows column verified with registry OS row and `denied (sandbox)`, `NOW.md` dated; audit `2026-12-11-repo-guides-work-windows-field-report.md`; wensdev's `check_structure.py` command no longer needs `python3` or 3.14 (T30); T31 opened for the task-centric `work` redesign
- docs(spec): repo-guides 5.0.0 task-centric `work` profile (T31, Draft)
- docs(spec,plan): T31 spec Approved with Q1–Q5 decided; repo-guides 5.0.0 plan (Draft)
- feat(repo-guides)!: 5.0.0 — task-centric `work` profile: one BACKLOG with a Project column, task records in `docs/plan/`, events in `docs/log/`, project pages in `docs/reference/projects/`, incubate and §Graduate; pointer files and §Adopt removed; `work.project-index` → `work.task-home`, `work.ask-location` → `work.file-refs`; `migrations/v4-to-v5.md`; ADR 0020; `check_structure.py --guide-repo` checks project pages for `Type:`/`Status:` (T31)
- chore(guide): update wensdev to repo-guides 5.0.0 — restamp `CONTEXT.md` `Guide:` line and the `AGENTS.md` instructions v7 marker; dev profile needs no other change

### 2026-12-15

- docs: public install via `npx skills add superyngo/wensdev` (`README.md` `## Install`, agent ids and
  directories); `repo-docs` moves to `retired/repo-docs/` so installers ship only live skills
  (ADR 0021, amends 0014 decision 2; T32).
- feat(plugin): the repo is a plugin marketplace for Claude Code, omp and Codex
  (`.claude-plugin/marketplace.json`, one `wensdev` plugin); `plugin.json` drops `version` so installs
  follow the commit, and its description drops `repo-docs`; `README.md` install/update table (ADR 0022,
  supersedes 0009's `plugin.json` `0.1.0`; T33).

### 2026-12-16

- docs(plan): repo-guides 5.1.0 context budget plan (T34, Approved); glossary gains Signal-to-noise
  ratio (SNR) as the primary measure for documents, rules, and skills.
- feat(repo-guides): 5.1.0 — SHOULD `docs.backlog-archive` (Done keeps 10 rows, older ones move to
  `BACKLOG-done.md`) and `docs.changelog-window` (a repo that cuts no releases keeps 90 days under
  `## [Unreleased]`); `context` template v4 reads only the three latest changelog days and the
  BACKLOG above `## Done`; glossary gains Done archive, Changelog window (T34 task 1)
- feat(repo-guides): 5.1.0 — `scripts/budget.py` reports a repo's cold-start read cost per
  reading-order file and flags Done rows over 10, stale `## [Unreleased]` days, unresolved links;
  §Documentation audit runs it; glossary gains Context budget (T34 task 2)
- feat(repo-guides): 5.1.0 — SHOULD `docs.summary-line` (`Summary:` after `Status:`, goal then
  outcome, never backfilled); `task-record` template v2; §Lifecycle check; glossary gains Summary
  line; T35 opened (§Update vs frozen task-record markers) (T34 task 3)
- chore(guide): update wensdev to repo-guides 5.1.0 — reading order reads the three latest
  changelog days and the BACKLOG above `## Done`; 23 Done rows → `docs/plan/BACKLOG-done.md`; days
  2026-09-02…09-16 → `docs/reference/changelog/2026.md`; cold-start read 88.0 K → 33.5 K; T34 closed
- fix(repo-guides): 5.1.1 — §Update leaves a landed `task-record` marker as it landed; `check_structure.py`
  `--guide-repo` and `--artifacts` skip markers quoted in Markdown code, a skill's own files (an
  installed skill), and landed task records; wensdev updated to 5.1.1 (T35)
- docs(spec): tag-pool design concept (Draft, T36): resources live in one pool, classified only by
  path tags with implied ancestors; tree, flat, and derived views (filtered tree, pivot, facets,
  saved query, crosstab, timeline, health); move/copy/delete-source and empty-tag operations;
  performance model (node IDs, interned segments, bitmaps, subtree caches). A script-level proof of
  concept on 9,863 bookmarks (script and data kept in scratch, not committed) shows 0 mismatches over
  1,000 queries and sub-millisecond queries at 10× scale. Open: keyword case folding, identical-member tags
- docs(spec): tag-pool concept Approved (T36): D11 keyword matching ignores case by default, with an
  optional case-sensitive switch; D12 the health view reports every identical-member tag group,
  across facet roots too, with exclusion filters for finer control
- docs(plan): taganize-design skill 1.0.0 plan (Draft, T36): guide + audit, design model and agent
  layer in references, data-free stdlib reference core (`selftest`, `audit <jsonl>`), pointers from
  ui-design, tui-components and wens-dev-principles
- feat(taganize-design): new skill 1.0.0 (guide, audit) from the approved tag-pool spec (T36, plan
  step 1): 31 rule IDs across model, views, query, operations, performance and agent layer;
  stdlib reference core `scripts/taganize.py` with `selftest` (brute-force and full-recompute
  checks, both case modes) and `audit` (health report for a JSONL tag export); registered in
  README, CONTEXT and the plugin manifest
- docs(skills): point ui-design 1.1.1, tui-components 1.4.1 and wens-dev-principles 2.0.3 to
  taganize-design (T36, plan step 2)
- docs(taganize-design): frame the design as the core and `scripts/taganize.py` as an executable
  check of it, not code to ship; folded into the unreleased 1.0.0 (T36)
- docs(plan): close T36: tag-pool spec and taganize-design plan Shipped (2026-12-16) and moved to
  Landed; T36 Done, T28 archived to BACKLOG-done
- docs: CONTEXT and README describe the taganize-design reference core as a check of the design
  and an audit tool, matching the skill

### 2026-12-17

- docs(taganize-design): 1.0.1 — new research reference `references/prior-art.md` (folder parity,
  prior systems checked against primary sources, lessons); no rule changes
- docs(taganize-design): 1.1.0 — operation parity with folders: `op.delete-tag`,
  `op.folder-copy`, `op.fork` ("Copy (fork)"), recoverable delete source with restore;
  `op.drag-moves` becomes `op.move-copy` (semantics only), gestures and names become ungraded
  guidance; reference core and self-test cover the new operations
- docs(reference): new `skill-notes.md` for standing per-skill content decisions; first entry:
  taganize-design treats UX, gestures included, as guidance, never a graded rule
- docs(reference): skill-anatomy gains §Document kinds (rule, procedure, evidence, pattern
  decision, glossary, development record, scratch), the evidence-reference format and the basis
  line; glossary adds Evidence reference and Basis line
- chore(check): `check_structure.py` fails a skill link that leaves its skill folder, an evidence
  line without a valid date, and a grade word in an evidence reference
- docs(skills): retrofit to the document kinds: taganize-design 1.1.1 (prior-art evidence line),
  tui-components 1.4.2 (adopt-or-self-write rule moves to catalog.md; ecosystem.md becomes
  evidence), publishing-platform-stores 1.1.1 (basis lines replace Verified / Unverified banners)
- docs(plan): open T37 — repo-guides nest profile lacks an entry rule for `incubator/` (a
  new-project evaluation landed in wenest `areas/dev/log/`); wenest docs follow after the release
- docs(repo-guides): 5.1.2 — nest profile §Incubating: a new project idea starts in
  `incubator/<name>/` from its first note, evaluation included; work on a project with its own
  repo is recorded there; the `areas/<area>/log/` row no longer covers project evaluations (T37)
- docs(plan): close T37 — wenest re-pinned to repo-guides 5.1.2 and updated (`760ea3b`); T27
  moved to BACKLOG-done
- chore(tmp): December sweep — 7 stale untracked scratch entries (incl. 273M `tui-verify`
  build output) to the OS trash; `### 2026-09-17` moved verbatim to
  `docs/reference/changelog/2026.md` (`docs.changelog-window`)
- docs(repo-guides): 5.1.3 — close T29 phase 3 (owner): existing Outlook/Office MCP servers and
  document skills replace `outlook-ops` and `office-automation`; `local-resources`' index format
  folded into the work profile's `docs/reference/resources/` row
- feat(repo-guides): 5.2.0 — core SHOULD `conduct.sync-on-touch` (a task that finds this repo's
  record of another location stale updates it, or proposes a line for that location's inbox;
  stays on task, never polls, asks before writing outside the repo) and `conduct.backup-ledger`
  (pre-change backups beside the original as `<name>.bak-YYYYMMDD`, a `Pre-change backup:` record
  line, listed at the tmp sweep 30 days after the task's changelog entry); reviewer findings
  S1–S8, N1–N3 applied; nest, work, ops paragraphs; plan
  `2026-12-17-repo-guides-sync-on-touch-and-backup-ledger.md`; T38 closed, T29 to BACKLOG-done
- docs: re-pin this repo's own `Guide:` line to repo-guides 5.2.0 (self-hosting repo, same release)

### 2026-12-18

- feat(taganize-design)!: 2.0.0 — tags first: a compound tag (`a/b/c`) states its keywords and one
  tree position and is itself one tag; "flat view" becomes the keyword view (keywords only in the
  list, keywords and compound tags in the search box, comma or space separators); new `path.valid`
  (MUST: NFC, trimmed segments, no empty segment, control character, leading `-`/`+` or `*`
  segment; import reports changes); `view.leaf-placement` becomes the default and new
  `view.subtree-mode` (CONSIDER) lists subtree members with marked indirect entries and edits
  every tag inside the subtree; operations split into resource and tag edits and renamed to file
  meaning (Link adds a tag, Copy makes a new resource, Link folder; rule IDs unchanged);
  `scripts/taganize.py` and its self-test follow; migration `references/migrations/v1-to-v2.md`
- docs(spec): tag-name concept for a new `tagname-design` skill (T39) — one name per concept, no dimension or relation in a name, dimensions as parallel tagging prompts; evidence from the wenlinks snapshot; D1–D14 proposed, awaiting the owner
- docs(spec,plan): tag-name concept Approved by the owner (D1–D14; D3 qualify only the rarer sense, D8 English name and Chinese label always both, D14 agents propose and the owner approves); plan for `tagname-design` 1.0.0 proposed (T39)
- feat(tagname-design): 1.0.0 — new skill for naming tags (`guide audit`, T39): 18 rule IDs from the tag-name concept D1–D14; references naming, format, dimensions, vocabulary, audit, prior-art; `scripts/tagname.py` `audit` (tag list, optional vocabulary) and `selftest`
- docs: register `tagname-design` in README, CONTEXT and the plugin description
- docs(plan): close T39 — tag-name spec and `tagname-design` plan Shipped; T39 to Done (oldest Done row archived)

### 2026-12-19

- feat(tagname-design): 1.1.0 — new `vocab.roots` (CONSIDER): flat vocabulary plus an optional root map (root names and their members, many to many, two levels) as a hint for the organizer; `tagname.py audit --roots` checks it
- feat(taganize-design): 2.1.0 — keyword view: picking a selected keyword removes it; suggested gestures (click include, Alt/Option-click exclude,
  click again removes, long press on touch); new `view.keyword-tiers` (CONSIDER, list in sections
  by shallowest depth, roots first) and `view.keyword-related` (CONSIDER, selected / related /
  normal / dimmed while filtering); reference core `keyword_tiers`, `keyword_levels` with
  self-test against a linear scan

### 2026-12-21

- feat(taganize-design): 2.2.0 — interface guidance (`references/interface.md`, ungraded: node
  view, crumbs and drop targets, create here, menus, Delete vs Remove, undo, one word per
  operation, anonymized field evidence) and four rules: `op.node-link` (SHOULD), `view.child-rows`,
  `op.undo`, `op.mixed-selection` (CONSIDER); new terms; reference core `do`, `undo`, `batch`,
  `node_view` with self-test (T40)
- feat(wens-dev-principles): 2.1.0 — `ui.panes-adjustable` and `ui.truncate-not-push` (SHOULD),
  empty-space click clears the selection, tree double-click and indentation items; tui-components
  1.5.0 split-panes collapse, reset and persistence (T41)

### 2026-12-23

- docs: `service-inbox/` — intake for other projects' experience: one pointer line per message, the lessons stay in their source project; gitignored except its README, since this repo is public and a source may be private
- fix(wens-dev-principles): 2.1.1 — an explicit clear also removes the row highlight where a detail panel follows the cursor (exception in `ui.focus-visible`); a data refresh keeps the selection by stable key (T42)
- docs(plan): draft plan for `wens-dev-principles` 2.2.0, a `sync` domain (T43)
- feat(wens-dev-principles): 2.2.0 — a `sync` domain, nine principles for clients that keep a local copy of remote data (T43)
- feat(wens-dev-principles): 2.3.0 — `cli.error-shows-valid` and `ui.error-shows-valid` (MUST): an error the user caused says what is valid and what to do next (T44)
- feat(wens-dev-principles): 2.4.0 — typed text, unasked dialogs, key targets, regression and flaky tests, shipping the tested build, writes that waited: 11 new principles and `references/ui/typed-text.md` (T45)
- feat(taganize-design): 2.3.0 — `view.saved-query`, `op.node-rows-only`, and `references/hosted-backends.md` for services that store only tag strings (T46)
- feat(create-release-workflow): 1.2.0 — the publish job fetches the tag again before reading its notes (`references/release-notes.md`, artifact `release` v2), so the Release page no longer shows the commit message (T47)
- fix(create-release-workflow): 1.2.1 — the tag is overwritten only when the checkout step has no `ref:` input; the audit accepts a checkout that sets it (T47)
- feat(git-workflow): 1.1.0 — tags keep `#` headings, and an auto-release ends with a check of the published page (T47)
- fix(skills): prompt audit of all skills (T48) — `create-release-workflow` 1.3.0 (dry runs build again), `publishing-platform-stores` 1.2.0 (Chrome Web Store API v2, Apple checkouts take `ref`), `repo-guides` 5.3.0 (required records need no approval; a separate reviewer only for large or high-risk diffs), `rust-crossplatform-app` 1.1.2 (short pty tests allowed), and stale or contradictory text in `git-workflow` 1.1.1, `tui-components` 1.5.1, `ui-design` 1.1.2, `vscode-dev-experience-pack` 1.0.1, `wens-dev-principles` 2.4.1
- chore(guide): update wensdev to `repo-guides` 5.3.0 — `AGENTS.md` instructions template v8: records `conduct.record-now` requires need no approval
- fix(skills): prompt-audit leftovers (T49) — `slow-down` 1.0.3 drops the missing `to-spec` skill; `repo-guides` 5.3.1 pins `wens-dev-principles` 2.4.1, and its `Guide:` example and `skeleton.py` message carry no fixed version or personal path; wensdev's own `Guide:` re-pinned

### 2026-12-25

- feat(harvest-lessons): 1.0.0 — send a project's lessons to a skill repo's inbox, each once (T50); `service-inbox/README.md` gains the `Sent` state, and `skill-anatomy.md` covers user-invoked skills
- feat(skills): harvest-lessons and repo-guides agree on how lessons are recorded and sent (T51) — `harvest-lessons` 1.1.0 adds its rules for a repo-guides repo; `repo-guides` 5.4.0 routes a lesson for a shared skill, exempts an approved inbox line from backup, and reminds at the tmp sweep; wensdev's own `Guide:` re-pinned
- docs(plan): triage of 45 inbox lessons and a list of practices to retire (T52–T56)
- feat(publishing-platform-stores): 1.3.0 — trusted publishing replaces the Marketplace token that stops on 2027-01-27; workflows that did not parse or could not find their artifact are fixed; Obsidian, Edge and Firefox steps are current (T52)
- feat(create-release-workflow): 1.4.0 — read-only jobs, pins to commits, tests before publishing, musl as the portable Linux download and gnu builds on a named image with a glibc check (artifact `release` v4) (T53)
- feat(git-workflow): 1.2.0 — the tag is a separate step on one checked commit ID; commits name their paths, only the new tag is pushed, and `PRIVACY.md` follows from a search of the code (T54)
- feat(wens-dev-principles): 2.5.0 — a `files` domain for programs that save, move or delete the user's files, 13 more principles (late answers, batch edits, resumable syncs, unknown is not absent, tests beyond one step), and three rules relaxed that the owner's own tools contradicted (T55)
- feat(rust-crossplatform-app): 1.2.0 — a Windows section (hardlinks, batch files, one-line installers), Tauri dot-paths and Quit, redirected pages offline, webview edits with their base text; Marketplace tokens retired (T56)
- feat(tui-components): 1.6.0 — Ctrl and Alt chords are neither typed text nor answers; AltGr still types (T56)
- feat(ui-design): 1.2.0 — text and fill colours are separate roles, contrast computed in every theme (T56)
- docs(plan): the inbox triage is done (T52–T56): 44 lessons absorbed, one declined, 17 practices retired or corrected
- docs(service-inbox): every triage consolidates the skills it touches: keep the best and retire the rest, hold or raise signal over noise, move task-only detail to references, split a skill when needed
- docs(plan): draft plan to slim `git-workflow`, `create-release-workflow` and `publishing-platform-stores` (T57–T59)
- feat(publishing-platform-stores): 1.6.0 — `publish-msstore` v4 stops when the package version is not the tag's, and has a `dry_run` (T61)
- feat(publishing-platform-stores): 1.5.0 — how to build an MSIX package from a Tauri app, three Microsoft Store statements corrected; `create-release-workflow` 1.5.2 and `rust-crossplatform-app` 1.2.2 name the new reference (T60; opens T61)
- docs(plan): draft the plan for an MSIX packaging reference (T60)
- docs(plan): close the slimming plan (T57–T59); open T60, building an MSIX package
- fix(skills): `git-workflow` 1.3.1, `create-release-workflow` 1.5.1, `publishing-platform-stores` 1.4.1 — conditions lost in the slimming restored after an independent review
- refactor(publishing-platform-stores): 1.4.0 — router, a complete gate template, actions pinned to commits; `rust-crossplatform-app` 1.2.1 follows a moved reference (T59)
- refactor(create-release-workflow): 1.5.0 — router with debug, audit and build details in references; the dry run described (T58)
- refactor(git-workflow): 1.3.0 — router with init and release in references; sync `main` before merging (T57)

### 2026-12-26

- fix(repo-guides): 5.7.1, the license check of `docs.adapted-source` also covers an unmodified skill (T73)
- feat(repo-guides): 5.7.0, a rewritten rules document is compared with the old text by someone else, and outside code or text needs a license check and a source record (T73). Pre-change backup: `service-inbox/.bak/SERVICE-INBOX.md.bak-20261226` — 2026-12-26
- docs(note): first harvest of this repo's own experience: two lessons for `repo-guides`, on rewriting rules and on copied sources
- docs(reference): the git history with the old `ui-design` code stays; the owner reports the author's public permission (T71)
- docs(agents): each repo runs its own `repo-guides` update; a release edits only this repo (owner)
- docs(backlog): open T72, a false "does not resolve" flag in `budget.py`
- fix(repo-guides): 5.6.2, `budget.py` no longer takes a link's backticked text for a second path (T72)
- docs(changelog): 2026-09-18, older than 90 days, moved to `docs/reference/changelog/2026.md`
- feat(ui-design): 1.3.0, the code and text adapted from `waterblower/opencut` are rewritten independently (T71)
- fix(repo-guides): 5.6.1, `budget.py` flags a changelog read whole and counts recent days under released sections (T69)
- docs(plan): draft the plan to replace the copied parts of `ui-design` (T71)
- docs(reference): add `sources.md`, an index of the outside sources behind the skills; `ui-design` 1.2.1 credits `waterblower/opencut` (T70); open T71 (that repo has no license)
- docs(backlog): open T69 (`budget.py` does not flag a reading order that asks for a whole changelog)
- feat(repo-guides): 5.6.0, repos on one host find each other's facts through a host index (T68, ADR 0023); glossary gains **Context overhead** and **Host index**; `AGENTS.md` +1 line, about 28 tokens
- docs(plan): T66 and T67 are done; wenmarks, tagy and sshi follow `repo-guides` 5.5.0
- feat(repo-guides): 5.5.0, a repo records the version of each design skill it was checked against (T66)
- docs(plan): draft the skill baselines plan (T66) and the sshi update (T67)
- docs(backlog): open T66 (repos record the version of the design skills they follow)
- docs(plan): the inbox triage is done (T62–T65): 12 lessons absorbed; the plan was drafted the same day
- feat(git-workflow): 1.3.2 — after a commit, check that no part of the change was left out (T65)
- fix(create-release-workflow): 1.5.3 — the audit no longer passes a manual publish that builds another commit than its tag (T64)
- feat(rust-crossplatform-app): 1.3.0 — `windows.md`: driving PowerShell and `cmd` from another program; the Windows section moved there (T63)
- feat(wens-dev-principles): 2.6.0 — six rules: unsaved state against the disk, copy times, where backups go, a database shared by processes, output checked first, tests kept off real files (T62)

### 2026-12-27

- docs(backlog): T74 records that the owner's nest adopted `repo-guides` 5.8.0
- feat(repo-guides): `nest.linked-repo` also covers changes made by a repo's own path, still 5.8.0, not yet pushed (T74)
- feat(repo-guides): 5.8.0, a nest links the repos its owner uses often in `repos/` and never holds them (T74, ADR 0024)

### 2026-12-29

- feat(repo-guides): 5.9.0, `init` on Windows offers the shell tools the survey found missing, and the document skills' `Requires` are complete (T75, ADR 0025)
- feat(wens-dev-principles): 2.7.0, `cli.one-writer` (MUST): commands that change the same app folder take one lock for the whole run (T76)
- fix(rust-crossplatform-app): 1.3.1, `%~dp0` works only on the same drive; what to write for a target on another drive (T77)
- docs: the inbox triage plan is shipped (T76, T77); `docs/reference/` names two Windows hosts that may serve for checks
- docs(repo-guides): the Windows checks of 5.9.0 hold on a real host, still 5.9.0, not pushed before (T75)
- docs: work another repo owns goes to that repo's inbox or backlog (owner, `AGENTS.md`); T78 opened, whether `repo-guides` core gets the rule
- docs: draft plan for `repo-guides` 5.10.0, `conduct.route-work`; this repo sends without asking per item, and a nest is exempt as the sender (owner, T78)
- feat(repo-guides): 5.10.0, `conduct.route-work`: work another repo owns goes to that repo's inbox or backlog, asked per item unless the sender lists sending; a nest is exempt as the sender (T78, ADR 0026)
- docs: draft plan for the inbox triage of 4 lessons from wenmarks (T79, T80)
- feat(taganize-design)!: 3.0.0, one view where the tree and the keywords filter one list together, in place of two views; saved queries keep every filter; interface code never cuts a path at `/` (T79)
- feat(repo-guides): 5.11.0, where a message for later agents goes when git cannot hold it: the repo's own `service-inbox/`, or a file beside the host index (T80)
- docs: inbox triage keeps local environment details of a lesson out of tracked files; public repo names and examples may stay (owner); T81 opened, whether `harvest-lessons` gets the rule
- docs: draft plan for lessons without local details, kept line endings, and host names out of this repo (T81, T82, T83)
- feat(repo-guides, harvest-lessons): 5.12.0 and 1.2.0, lessons hold no local environment details; scripted edits and `skeleton.py` keep line endings (T81, T82)
- docs: the names of the Windows hosts for checks stand beside the host index, not in this public repo (T83)
- docs: the plan for lessons without local details, line endings and host names is shipped (T81, T82, T83)

### 2026-12-30
- docs(taganize-design): 3.0.1, remarks on how much the field evidence is worth are removed
- docs(wens-dev-principles): 2.7.1, the evidence limits state only what was and was not tested
- docs(skills): remarks on how much a skill's evidence is worth are removed from the other skills: `repo-guides` 5.12.1, `rust-crossplatform-app` 1.3.2, `wens-dev-principles` 2.7.2, `taganize-design` 3.0.2, `create-release-workflow` 1.5.4
- docs: README says the skills are opinionated, from Wen's own development work
- docs: README lists the public repos that use each skill or fed lessons into it; `sources.md` points to the list
- docs(tagname-design): 1.1.1, its changelog no longer names a private repo
- feat(repo-guides): 5.13.0, the owner's working preferences have a home in `AGENTS.md`, and the owner can set the pace (`direct`, `run`) for a task or until a date (T84, ADR 0027)

### 2026-12-31

- docs: draft plan for `taganize-design` 4.0.0, plain tags beside path tags that start with `/`, and a keyword renamed everywhere at once (T85)
- feat(taganize-design)!: 4.0.0, a path tag starts with `/` and has a place in the tree, a plain tag has none; a keyword is renamed everywhere at once; `tagname-design` 1.1.2 seeds `/root/member` paths (T85)
