# Changelog — publishing-platform-stores

## [1.6.0] - 2026-12-25

- Microsoft Store: the upload stops when the package version is not the tag's, and a dry run checks without submitting.
  Secrets belong to the repository, not to an environment.
- The alias reference no longer mentions `uap11:Subsystem`: it is optional, and the verified example works without it.
- The audit also checks the version of a package that carries the app's version.

### Artifacts

- `publish-msstore` v4: a step that compares the package version with `tag` before sign-in; input `dry_run`, which reads
  the app record and skips the submission.

## [1.5.0] - 2026-12-25

- New `references/desktop-msix-package.md`: how to build an MSIX package from a Tauri app or another desktop executable.
- Microsoft Store: a signed package is not rejected, the Store replaces the signature; the release notes do not come from
  a CSV in the repo; never use `--noCommit`. The alias reference names the namespaces it needs.

### Artifacts

- `pack-msix` v1 — new: packs built executables into an unsigned `.msix`.

## [1.4.1] - 2026-12-25

- Fixed after an independent review: the version check applies only to a manifest that follows the app's version; the
  marker for a store without a reference, the winget inputs and the Chrome token are named again.
- No artifact change.

## [1.4.0] - 2026-12-25

- `SKILL.md` is a router. Audit and update are in `references/`, and `desktop-msix-cli-alias.md` holds the part of the
  Microsoft Store reference that only an app with a console binary needs.
- New `references/publish-gate.md`: a complete gate workflow. Before, it was described but never shown, and the
  `actions: write` it needs was not mentioned.
- Actions are pinned to a commit in the gate and in every store workflow. Retired: "pin to a tag". A tag can be moved,
  and these jobs hold the store secrets.
- Retired: §Common Mistakes, which repeated the pattern, the checklist and the store references.

### Artifacts

- `publish-gate` v2: `permissions: actions: write`; a manual trigger with `tag` and `run_id`; one store that cannot
  start does not stop the others.
- `publish-chrome` v4, `publish-app-store` v4, `publish-edge`, `publish-firefox`, `publish-mac-app-store`,
  `publish-msstore`, `publish-steam`, `publish-obsidian`, `publish-vscode`, `publish-play` v3, `publish-winget` v2:
  every `uses:` becomes `owner/name@<commit> # <version>`, looked up when the change is made.

## [1.3.0] - 2026-12-25

- VS Marketplace and Open VSX publish with trusted publishing (OIDC). The Marketplace token is retired: global
  Azure DevOps PATs stop on 2027-01-27. `npx vsce`, a deprecated package, becomes `npx @vscode/vsce`. Basis:
  official documentation and the CLIs' own help; not run against a live extension.
- Fixed: seven stores download an artifact of another run, and six of them lacked `github-token`, without which
  the action ignores `run-id` and looks in its own run. All now have it and `actions: read`.
- Fixed: the App Store workflow used `webfactory/ssh-agent@v0.9`, a tag that does not exist; the Obsidian
  workflow called `gh release create` with neither a checkout nor `GH_REPO`, and failed without a `styles.css`.
- Fixed: seven workflows did not parse. `{ run-id: ${{ … }} }` on one line is not valid YAML; those steps are
  now written over several lines.
- Obsidian: the first submission goes through community.obsidian.md, no longer through a pull request.
- Edge: the v1 credentials are removed (ended January 2025); an API key lasts 72 days.
- Firefox: `data_collection_permissions` is required, and `web-ext sign` can create the first listing.

### Artifacts

- `publish-vscode` v2: `id-token: write`; `setup-node` with Node 22; `npx @vscode/vsce publish --oidc`;
  `npx ovsx publish … --trusted-publishing`; the tag reaches the shell through `env`. Register both trusted publishers
  first, and delete `VSCE_PAT` and `OVSX_PAT` only after a release was published this way.
- `publish-chrome` v3, `publish-edge`, `publish-firefox`, `publish-steam`, `publish-play`, `publish-obsidian`,
  `publish-msstore` v2: `actions: read`; `download-artifact@v8`; `github-token: ${{ github.token }}` where
  missing.
- `publish-firefox` v2: also `--approval-timeout 0`.
- `publish-msstore` v2: also `microsoft-store-apppublisher@v1.4`.
- `publish-obsidian` v2: also `GH_REPO`, `--target` at the app tag's commit, `styles.css` only if present.
- `publish-app-store` v3: `webfactory/ssh-agent@v0.10.0`.

## [1.2.0] - 2026-12-23

- Chrome Web Store: the workflow uses API v2 (`chrome-extension-upload` v7) and needs the new secret
  `CHROME_PUBLISHER_ID`. API v1.1 reached end of support on 2026-10-15. Basis: the action's README and
  Google's documentation; not run against a live item.
- Mac App Store and Apple App Store: the checkout takes `ref`, else `tag`, as §Audit requires.
- The list of stores that build from source names the right ones: VS Code and the two Apple stores.

### Artifacts

- `publish-chrome` v2: action `@v7.0.0` with `publisher-id: ${{ secrets.CHROME_PUBLISHER_ID }}`; add the
  secret first, and remove `publish-target` if it is set.
- `publish-mac-app-store` v2, `publish-app-store` v2: checkout `ref: ${{ inputs.ref || inputs.tag }}`;
  the workflow gains an optional `ref` input if it has none.

## [1.1.1] - 2026-12-17

- Each store reference opens with a basis line (`**Basis:** production (...)` or `**Basis:**
  official documentation; ...`) in place of the Verified / Unverified banners. Same meaning; caveats
  kept. No artifact change.

## [1.1.0] - 2026-12-09

- Adds `audit` (§Audit: a read-only checklist of the gate and per-store workflows) and `update`
  (§Update).
- `publish-gate.yml` and every store snippet now start with an artifact marker.

### Artifacts

- `publish-gate` and `publish-<store>` (chrome, edge, firefox, mac-app-store, msstore, steam,
  winget, obsidian, vscode, app-store, play) v1 (new): line 1
  `# publishing-platform-stores template <artifact> v1 @<version>`. A workflow written before
  1.1.0 has none (v0); `update` audits it and stamps the marker.

## [1.0.0] - 2026-12-09

- Baseline version (ADR 0009) of the skill as it stood on this date; capabilities: init.
