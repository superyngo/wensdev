---
name: publishing-platform-stores
description: Use when adding a GitHub Actions workflow that publishes desktop, mobile, or extension builds (editor plugins, app plugins, or browser extensions) to a platform store (Microsoft Store, Mac App Store, Steam, Google Play, Apple App Store, VS Marketplace, Open VSX, Obsidian, Chrome Web Store, Edge Add-ons, Firefox AMO) — or wiring a new store into an existing tag-triggered release pipeline.
allowed-tools: Read, Write, Edit, Bash, Grep, Glob, AskUserQuestion
argument-hint: "[init|audit|update]"
metadata:
  version: "1.5.0"
  capabilities: "init audit update"
---

# Publishing to Platform Stores

`create-release-workflow` builds and tags; this skill starts where that release ends. A project with one store and no
need for an approval can do with one publish job in its release workflow.

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `init` | Wiring a store into a tag-triggered release pipeline | §Core pattern, §Wiring a store |
| `audit` | `/publishing-platform-stores audit`, or "check my store publishing" | [audit-and-update.md](references/audit-and-update.md) §Audit |
| `update` | `/publishing-platform-stores update` in a repo whose publish workflows this skill wrote | [audit-and-update.md](references/audit-and-update.md) §Update |

## Core pattern

```
release.yml                 build, tag → GitHub Release
   │ workflow_run, completed
publish-gate.yml            one approval per release
   │ gh workflow run, one line per store: tag, run_id
publish-<store>.yml         download the artifact, sign in, upload, submit
```

- **One workflow per store.** Stores fail on their own schedule: an expired secret, a rejected review. Each one can
  then run again alone, with the same `tag` and `run_id`, and never blocks the build or the release.
- **One approval per release**, in the gate only. Choosing stores for each release keeps that one visit
  ([publish-gate.md](references/publish-gate.md) §Choosing stores).
- **Artifacts, not rebuilds.** A store that takes a built file gets the exact file of the release run:
  `actions/download-artifact` with `run-id` **and** `github-token`, in a job with `actions: read`. Without the token the
  action ignores `run-id` and looks in its own run.
- **A source-building store takes `ref` apart from `tag`** (VS Marketplace and Open VSX, Mac App Store, Apple App
  Store): `ref: ${{ inputs.ref || inputs.tag }}`. `tag` is what the publish is recorded against and what the manifest
  version is checked against; `ref` is what gets built. A mistake found after tagging then needs only another `ref`, not a
  moved tag and a new build of every platform.

## Stores

Open only the reference of the store at hand.

| Category | Store | Mechanism | Reference |
|---|---|---|---|
| Desktop | Microsoft Store | `msstore` CLI / Partner Center Submission API | [desktop-microsoft-store.md](references/desktop-microsoft-store.md) |
| Desktop | Mac App Store | Transporter (`iTMSTransporter`) + App Store Connect API | [desktop-mac-app-store.md](references/desktop-mac-app-store.md) |
| Desktop | Steam (Linux/cross-platform) | `steamcmd` via `game-ci/steam-deploy` | [desktop-steam.md](references/desktop-steam.md) |
| Desktop | winget (Windows Package Manager) | `vedantmgoyal9/winget-releaser` (Komac) → PR to `microsoft/winget-pkgs` | [desktop-winget.md](references/desktop-winget.md) |
| Mobile | Google Play | Play Developer API via `r0adkll/upload-google-play` | [mobile-google-play.md](references/mobile-google-play.md) |
| Mobile | Apple App Store / TestFlight | App Store Connect API via fastlane `pilot`/`deliver` | [mobile-apple-app-store.md](references/mobile-apple-app-store.md) |
| Extension | VS Marketplace + Open VSX | `vsce` / `ovsx` | [extension-vscode-openvsx.md](references/extension-vscode-openvsx.md) |
| Extension | Obsidian community plugins | GitHub Release assets, no API | [extension-obsidian.md](references/extension-obsidian.md) |
| Extension | Chrome Web Store | Chrome Web Store API v2 | [browser-chrome-web-store.md](references/browser-chrome-web-store.md) |
| Extension | Microsoft Edge Add-ons | Edge Add-ons Update REST API | [browser-edge-addons.md](references/browser-edge-addons.md) |
| Extension | Firefox Add-ons (AMO) | `web-ext sign` | [browser-firefox-amo.md](references/browser-firefox-amo.md) |

A store that is missing here follows the same pattern and the shape of these references: mechanism, one-time setup,
secrets, workflow, gotchas, official docs. Its workflow starts with
`# publishing-platform-stores template publish-<store> v1 @<version>`.

## Wiring a store

1. **First listing by hand:** a form in the store's dashboard, or one manual submission for winget. No API creates it;
   only Firefox's `web-ext sign` can.
2. Read the store's reference in full before writing YAML, its runner requirement included.
3. Add the secrets, named `<STORE>_<FIELD>` in capitals. Use trusted publishing instead where the store has it.
4. Add the store's dispatch line to `publish-gate.yml`; a repo without one gets it from
   [publish-gate.md](references/publish-gate.md).
5. Write `publish-<store>.yml` from the reference, marker line first, with `@<version>` set to this skill's
   `metadata.version`. Inputs: `tag` and `run_id`; a source-building store takes `tag`, an optional `ref`, and
   an unused optional `run_id`, so that the gate's line is accepted. winget reads the public release: `tag`, and the
   same unused `run_id`.
6. **Pin every action to a commit** looked up now, in the gate and in every store workflow:
   `owner/name@<commit> # <version>`. The `@vN` in the references only shows which version the template was written for. A tag
   can be moved to other code, and these jobs hold the store secrets.
   ```bash
   gh release view --repo <owner>/<name> --json tagName --jq .tagName
   gh api repos/<owner>/<name>/commits/<tag> --jq .sha
   ```
   Offer Dependabot for `github-actions`: nothing else updates a pin.
7. A manifest that follows the app's version: compare it with `tag` (without the `v`) before the upload, and fail on
   a difference. Obsidian: the plugin's own release tag equals `manifest.json`'s `version`, without a `v`.
8. When the submit is hard to reverse (production track, public review), add a `dry_run` input that stops before it;
   the VS Marketplace reference shows one.
9. Record the store in the project's release-status map: channel, method, trigger, current version, status. Schedule the
   renewal of a credential that expires: Edge API key, Steam session, Chrome refresh token in "Testing" mode.

CI automates the upload, not the approval: Chrome, Firefox listed, Apple and Google Play closed reviews take hours to
days for every release. Report such a store as submitted, not as published.
