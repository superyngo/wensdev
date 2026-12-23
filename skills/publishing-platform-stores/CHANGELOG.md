# Changelog — publishing-platform-stores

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
