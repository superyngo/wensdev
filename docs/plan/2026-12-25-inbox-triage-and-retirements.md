# Plan: inbox triage of 45 lessons, and practices to retire (T52–T56)

Status: Shipped (2026-12-25)
Summary: Took in 44 of 45 lessons from five projects as 19 new principle IDs and corrections to seven
skills, and retired 17 practices that were out of date or that the owner's own tools contradicted.

Backlog rows: T52–T56, one commit each, in that order. Source: 14 inbox lines of 2026-12-25 from four
public projects (confy, agm, wenget, wedi) and one private local-first client.

## What the lessons have in common

| Theme | Projects | Becomes |
|---|---|---|
| "Unknown" was handled as "no": an unreadable file counted as blank, a 403 as "not found" | agm, wenget; `sync.absence-is-not-deletion` is the same rule | `files.prove-before-destroy`, `cli.unknown-not-absent` |
| Saving a user's file lost data in a different way in each project | confy, agm, wedi, wenget | A new `files` domain with one save contract |
| One correct step, wrong when repeated or combined | confy, agm | `debug.beyond-one-step`, `ui.batch-one-edit` |
| A late or missing answer acted on the wrong thing | confy, the client | `ui.late-answer`, `sync.deadline` |
| A release pipeline trusted more than it checked | agm, confy, wedi | `create-release-workflow`, `git-workflow` |

## Retire or correct

| # | Current practice | Where | Why it goes | Replacement |
|---|---|---|---|---|
| R1 | Publish to VS Marketplace with a stored `VSCE_PAT` | stores: `extension-vscode-openvsx.md` | Global Azure DevOps PATs stop on **2027-01-27** ([VS Code docs](https://code.visualstudio.com/api/working-with-extensions/publishing-extension)) | Trusted Publishing: a publisher policy, `id-token: write`, `@vscode/vsce` 4+ on Node 22+, `publish --oidc`. The PAT is removed only after the first OIDC publish succeeds |
| R2 | `npx vsce` | same | The npm package `vsce` is deprecated and stays at 2.15.0; without the local dependency `npx` fetches that one | `npx @vscode/vsce` |
| R3 | `download-artifact` with `run-id` and no `github-token` | stores: Chrome, Edge, Firefox, Play, Steam, Obsidian | The action ignores `run-id` without the token and looks in the current run, where the artifact does not exist (its `action.yml`). The Microsoft Store file has the token | Add `github-token` and `actions: read` |
| R4 | A pull request to `obsidian-releases` for the first listing | stores: `extension-obsidian.md` | Submission moved to [community.obsidian.md](https://docs.obsidian.md/Plugins/Releasing/Submit+your+plugin) | The web form and its review |
| R5 | Edge API v1 shown as a second current option; "72 days, not confirmed" | stores: `browser-edge-addons.md` | v1 ended in January 2025, and Microsoft states the 72 days ([announcement](https://blogs.windows.com/msedgedev/2024/09/30/enhanced-security-for-extensions-with-new-publish-api)) | v1.1 only |
| R6 | Firefox file does not mention `data_collection_permissions` | stores: `browser-firefox-amo.md` | Required for new add-ons since 2025-11-03 ([Extension Workshop](https://extensionworkshop.com/documentation/develop/firefox-builtin-data-consent)) | A setup step |
| R7 | `contents: write, actions: write` for the whole workflow; the audit demands it | release | Not needed: agm released v0.19.0 and v0.19.1 without it | `contents: read`; `contents: write` in the publish job only |
| R8 | Mutable action tags, `dtolnay/rust-toolchain@stable`, `cross` from the head of its repository | release | An upstream change can alter a release | Pin to a commit looked up when the workflow is generated, version in a comment; `rustup` directly; `cross --rev`. The skill stores no commit IDs, so they cannot go stale there |
| R9 | Tests listed as an optional extra | release | confy: 151 commits without a Rust CI run, and nothing would have stopped a release | A `test` job that publishing needs; the audit lists disabled workflows |
| R10 | `linux-gnu` builds on `ubuntu-latest` | release | The label moved to a newer image, and the glibc floor moves with it. The current gnu binaries of agm, wedi, wenget and confy all ask for glibc 2.39; agm's fails to start on Debian 12 (`GLIBC_2.39 not found`) and runs on Ubuntu 24.04 | musl is the portable download. gnu builds name their image, and the release says which glibc they need |
| R11 | `git add -A` in release mode | git-workflow | Takes in whatever else is in the tree, such as other agents' work or a stray secret | Explicit paths, shown first |
| R12 | `git push origin --tags` | git-workflow | Pushes every local tag, and each `v*` tag starts a release | Push the one tag |
| R13 | A `PRIVACY.md` that says no data is collected, written without a check | git-workflow | A false statement for any app with network calls or telemetry | Written only after the claim is checked against the code; otherwise ask |
| R14 | `actions/setup-*` v4 and v5 in the table | git-workflow | v7 is current | Names without versions; look the version up when used |
| R15 | "Most terminals do not transmit Shift+arrows" | `text-editing-contract.md` | xterm-style terminals send them and crossterm parses them; wedi ships Shift+movement as its main way to select | Shift+arrows first, and still one fallback for terminals that drop them |
| R16 | "Never bind Ctrl+C to copy in a TUI" | same, and `ui` Common Mistakes | wedi copies with Ctrl+C. The harm is losing an edit, not the key | Allowed in a full-screen editor, if Ctrl+C never quits with unsaved work |
| R17 | `~/.config` forbidden on macOS (MUST) | `cli.xdg-paths` | agm and confy use it on purpose, as terminal tools commonly do | Terminal tools may use `~/.config` on macOS; GUI apps use Application Support |

R15–R17 relax a rule, so the IDs stay.

## Outcome per lesson

### wens-dev-principles 2.5.0 (T55)

New domain `files`: a program that reads, saves, links or moves files the user owns.

| ID | Grade | From | Rule |
|---|---|---|---|
| `files.prove-before-destroy` | MUST | agm files 1 | Delete or replace only what is proven empty, a copy, or the tool's own. Unknown means keep or back up |
| `files.save-contract` | MUST | confy editing 4, agm files 2, wedi saving 1 | Only text actually written counts as saved. Compare content before overwriting: a document asks, a setting is applied to the file as it is now. Resolve the symlink; temp file exclusive, random name, owner-only; keep mode and owner; where the rename is refused, write in place |
| `files.valid-on-open` | MUST | confy editing 3 | A condition that edits rely on is checked when the file opens |
| `files.broken-config` | SHOULD | wenget failures 3, agm files 2 | Fall back setting by setting; keep a setting that says where files are; never overwrite the file |
| `files.named-encoding` | SHOULD | wedi saving 2 | A named encoding wins over detection, and the tool can reopen what it wrote |
| `files.relative-links` | SHOULD | agm files 4 | Handle relative links before moving a directory |

New IDs in existing domains:

| ID | Grade | From |
|---|---|---|
| `cli.unknown-not-absent` | MUST | wenget failures 1 |
| `cli.visible-control-chars` | MUST | wedi terminal 1; only programs that print directly |
| `ui.batch-one-edit` | MUST | confy editing 2 |
| `ui.late-answer` | MUST | confy editing 5 |
| `ui.stacked-lists` | SHOULD | client 9; folding sections (10) as an inline CONSIDER |
| `sync.bounded-reads` | SHOULD | client 1 and 3 as one rule. Proposed as MUST; a short read may start over |
| `sync.local-write-fails` | MUST | client 5 |
| `sync.status-visible` | SHOULD | client 2 and 6 as one rule |
| `sync.failure-per-source` | SHOULD | wenget failures 2 |
| `debug.beyond-one-step` | SHOULD | confy editing 1 and agm files 5 as one rule: random edits on random documents; do and undo over several cycles |
| `debug.snapshot-before-rule-change` | SHOULD | wenget heuristics 1 |
| `debug.recorded-responses` | SHOULD | client testing 1 |
| `debug.cause-unproven` | SHOULD | client 8 |

Extensions without a new ID: `sync.deadline` (client 4), `debug.diagnostic-channel` (7),
`ui.panes-adjustable` (11, as CONSIDER), `pointer-ui-gotchas.md` item 22 (12), `sync` Common Mistakes (13),
`debug.every-engine` (client testing 2), `typed-text.md` (the shared question of confy editing 4),
`text-editing-contract.md` (wedi terminal 3), `scrollable-list-viewport.md` (wedi terminal 4).

### Other skills

| Skill | From | Change |
|---|---|---|
| `publishing-platform-stores` 1.3.0 (T52) | – | R1–R6 |
| `create-release-workflow` 1.4.0 (T53) | agm release 1, confy shipping 4 | R7–R10 |
| `git-workflow` 1.2.0 (T54) | wedi release 4 | R11–R14; the tag is a separate step after the commit, on one commit ID, with the version and lockfile read from that commit |
| `rust-crossplatform-app` 1.2.0 (T56) | confy shipping 1–3, agm files 3, wenget scripts 1–2 | Tauri dot-paths and Quit, redirected pages in a service worker, webview edits that carry their base text; a new Windows section for hardlinks, batch files and `irm \| iex` |
| `tui-components` 1.6.0 (T56) | wedi terminal 2 | Ctrl and Alt chords neither type nor answer; AltGr stays |
| `ui-design` 1.2.0 (T56) | client theme 1 | Text and fill are separate colour roles, checked for contrast in every theme |

### Declined or cut from the inbox

| Lesson | Why |
|---|---|
| Client 14, a test run ends its browsers | A small script fix; its author offered to leave it out |
| Client testing 2, the details about one browser driver | Bound to one version; only the general half is kept |

## Tasks

1. **T52** first, because R1 has a date. Artifacts: `publish-vscode`, `publish-edge`, `publish-firefox`,
   `publish-play`, `publish-steam`, `publish-obsidian` v2, `publish-chrome` v3.
2. **T53**: artifact `release` v4.
3. **T54**.
4. **T55**: new `references/files/principles.md`, the entries above, counts in `SKILL.md`, §Audit step 1
   and the description name the new domain.
5. **T56**: three skills, one version each.
6. Each task: skill changelog and version, root `CHANGELOG.md`, backlog, one commit; then push.
7. Source projects, a separate commit in each: lessons become `Absorbed` or `Declined`. Then their inbox
   lines go.

Out of scope: changing the workflows or code of the five projects. R1, R7, R8 and R10 affect them; each gets
a proposed backlog line instead.

## Checks

- `uv run --no-python-downloads scripts/check_structure.py` passes before each commit.
- Each new ID has one grade in index and body; the counts in `SKILL.md` equal the index rows.
- `actionlint` accepts every changed workflow snippet, put into a complete workflow.
- R10: a gnu build on the named image starts in a container of the oldest system the text names.
- No private project name in a tracked file.
- Not checkable here: a real OIDC publish (needs the publisher's policy) and the store uploads. They go
  to `Pending verification`.

## Limits

- Read in full: the seven skills changed here, except most component specs of `tui-components` and most
  references of `ui-design`. Also read: `vscode-dev-experience-pack`, where nothing was found out of date.
  Not reviewed for age: `repo-guides`, `slow-down`, `harvest-lessons`, `taganize-design`, `tagname-design`.
- R3 comes from the action's own description; no run was made without the token.
- Checked during T52: Open VSX has trusted publishing too (ovsx 1.5.0), so `OVSX_PAT` becomes a fallback.
