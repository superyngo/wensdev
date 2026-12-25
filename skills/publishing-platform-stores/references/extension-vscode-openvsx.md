# VS Marketplace + Open VSX

**Basis:** production (confy, live since M1.5) for build, package and publish order. Publishing without a
token follows official documentation and was not run by the authoring project yet.

## Mechanism

`vsce` (VS Marketplace, npm package `@vscode/vsce`) and `ovsx` (Open VSX): thin CLIs over the two
publisher APIs, both take a prebuilt `.vsix`. Both support **trusted publishing**: the store trusts one
workflow file of one repo, and the job proves itself with a short-lived GitHub token (OIDC). No publishing
secret is stored.

Do not set up a Marketplace personal access token. Global Azure DevOps PATs, the kind `VSCE_PAT` holds, are
retired on **2027-01-27** and publishing with one stops.

## One-time setup

- **VS Marketplace**: create a publisher at marketplace.visualstudio.com/manage. Open it, then *Trusted
  Publishing → Create*: repository owner, repository, workflow file name (`publish-vscode.yml`), and the
  GitHub environment only if the job names one.
- **Open VSX**: sign in at open-vsx.org with GitHub, create the namespace (the `publisher` of
  `package.json`) and claim its ownership; it is separate from the Marketplace publisher. Then register the same
  workflow under *Settings → Trusted publishers*.
- **Extension project**: `@vscode/vsce` 4.0.0 or later and `ovsx` 1.5.0 or later as dev dependencies, on
  Node 22 or later.
- **Private repo**: the Marketplace policy lapses unless the workflow publishes within 48 hours of its
  creation. Open VSX gives a code, valid for 7 days, for the first publish (`OVSX_REGISTRATION_CODE`).

## Required secrets

None with trusted publishing. `OVSX_PAT` still works for Open VSX when a trusted publisher cannot be
registered; when it is set, it takes precedence.

## Moving from tokens

1. Register both trusted publishers. Keep the `VSCE_PAT` and `OVSX_PAT` secrets for now.
2. Change the workflow to the one below and publish the next release with it.
3. Only after both publishes succeeded, delete the two secrets and revoke the tokens. If a publish fails, the
   old workflow still works until the retirement date.

## Workflow

```yaml
# publishing-platform-stores template publish-vscode v2 @<version>
name: Publish VS Code Extension
on:
  workflow_dispatch:
    inputs:
      tag:
        description: "App release tag to publish and validate package.json against (e.g. v0.18.0)"
        required: true
      ref:
        description: "Branch/SHA to check out and build; defaults to tag (set it to publish a post-tag fix without retagging)"
        required: false
      run_id:
        description: "Run ID of the Release workflow (unused — this store builds from source; accepted so the gate's dispatch line works)"
        required: false
      dry_run:
        description: "Build + package only, skip Marketplace/Open VSX publish"
        type: boolean
        default: false

permissions:
  contents: read
  id-token: write   # trusted publishing

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          ref: ${{ inputs.ref || inputs.tag }}

      - uses: actions/setup-node@v7
        with:
          node-version: 22   # the minimum of vsce 4 and ovsx

      # ... build steps producing the extension's webview bundle ...

      - name: Install extension deps
        working-directory: <EXTENSION_DIR>
        run: npm ci

      - name: Build extension
        working-directory: <EXTENSION_DIR>
        run: npm run build

      - name: Verify package.json version matches tag
        working-directory: <EXTENSION_DIR>
        env:
          TAG: ${{ inputs.tag }}
        run: |
          tag_version="${TAG#v}"
          pkg_version="$(node -p "require('./package.json').version")"
          if [ "$tag_version" != "$pkg_version" ]; then
            echo "::error::tag $TAG does not match package.json version $pkg_version"
            exit 1
          fi

      - name: Package .vsix
        working-directory: <EXTENSION_DIR>
        run: npx @vscode/vsce package -o extension.vsix

      - uses: actions/upload-artifact@v7
        with:
          name: extension-vsix
          path: <EXTENSION_DIR>/extension.vsix

      - name: Publish to VS Marketplace
        if: ${{ inputs.dry_run != true }}
        working-directory: <EXTENSION_DIR>
        run: npx @vscode/vsce publish --oidc --packagePath extension.vsix

      - name: Publish to Open VSX
        if: ${{ inputs.dry_run != true }}
        working-directory: <EXTENSION_DIR>
        run: npx ovsx publish extension.vsix --trusted-publishing
```

## Gotchas

- **Write `@vscode/vsce`, not `vsce`.** The npm package `vsce` is deprecated and stays at 2.15.0; `npx vsce`
  fetches it whenever the project has no local copy of the real one.
- **The policy names the workflow file.** Renaming `publish-vscode.yml`, moving the repo, or adding an
  `environment:` to the job breaks the match until the policy is changed.
- **Version lockstep**: if the extension is versioned in lockstep with a parent app release
  (one tag, multiple targets), verify `package.json`'s version against the tag *before*
  publishing and fail loud on mismatch — a silent mismatch ships the wrong version number to
  the Marketplace with no easy undo.
- `dry_run` input builds and packages the `.vsix` (uploaded as a workflow artifact for manual
  inspection) without publishing — cheap way to test the pipeline without touching either
  Marketplace.
- Marketplace and Open VSX are two independent publishes with two separate policies; either
  can fail without the other — don't assume one implies the other succeeded.
- Open VSX requires separate namespace-ownership verification even if you already own the
  Marketplace publisher of the same name.

## Docs

- vsce: <https://github.com/microsoft/vscode-vsce>
- ovsx, with trusted publishing: <https://github.com/eclipse/openvsx/tree/master/cli>
- Marketplace publishing, trusted publishing and the PAT date: <https://code.visualstudio.com/api/working-with-extensions/publishing-extension>
