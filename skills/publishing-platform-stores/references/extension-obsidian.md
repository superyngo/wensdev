# Obsidian Community Plugins

**Basis:** official documentation; not run in production by the authoring project.

## Mechanism

No CLI or REST API for version releases. Obsidian's client reads `community-plugins.json` for
search metadata, then fetches `manifest.json`/`README.md` directly from the plugin's GitHub
repo, and downloads `manifest.json`, `main.js`, `styles.css` (if present) as **GitHub Release
assets** from a release **tagged exactly to `manifest.json`'s `version`** (no `v` prefix — this
is a hard client-side match, not a convention).

The first version is submitted once, at [community.obsidian.md](https://community.obsidian.md/):
sign in with an Obsidian account, link the GitHub account that owns the repo, add the plugin. The review
is automatic and reads `manifest.json` at the head of the default branch; the plugin is not installable
until its errors are fixed, each fix in a new release with a higher version. Later releases need no
submission. The old way, a pull request to `obsidianmd/obsidian-releases`, is gone from the official
guide, although older READMEs still describe it.

## Required files (as release assets)

- `manifest.json` — `id`, `name`, `version`, `minAppVersion`, `description`, `author`,
  `authorUrl`, `isDesktopOnly`. The version is plain `x.y.z`; the `id` is unique and does not contain
  `obsidian`. The same file is committed in the repo root.
- `main.js` — built/bundled entry point
- `styles.css` — optional, include only if present
- `README.md` and `LICENSE` (repo root, not release assets) — required for the submission
- `versions.json` (repo root, not a release asset) — maps historical plugin versions to
  `minAppVersion`, consulted client-side when a user's Obsidian is older than the current
  manifest requires, so an older-but-compatible release can still resolve

## Workflow

Obsidian's own `obsidian-sample-plugin` template ships the workflow most plugin authors copy:

```yaml
name: Release Obsidian plugin
on:
  push:
    tags:
      - '*'

jobs:
  build:
    runs-on: ubuntu-latest
    permissions:
      contents: write
      id-token: write
      attestations: write
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-node@v6

      - name: Build
        run: npm ci && npm run build

      - name: Check for styles.css
        id: styles
        run: echo "exists=$([ -f styles.css ] && echo true || echo false)" >> "$GITHUB_OUTPUT"

      - name: Attest build provenance   # recommended by Obsidian for a submission
        uses: actions/attest@v4
        with:
          subject-path: |
            main.js
            ${{ steps.styles.outputs.exists == 'true' && 'styles.css' || '' }}

      - name: Create release
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          tag="${GITHUB_REF#refs/tags/}"
          gh release create "$tag" --title="$tag" --draft main.js manifest.json \
            ${{ steps.styles.outputs.exists == 'true' && 'styles.css' || '' }}
```

This is the shape for a standalone, single-purpose plugin repo. When Obsidian is one store
among several in a larger multi-store pipeline, adapt it to the same
`workflow_dispatch(tag, run_id)` shape every other store in this skill uses — the main build
workflow produces the plugin bundle as one more artifact, and a dispatched `publish-obsidian.yml`
downloads it and runs the same `gh release create` call as its **submit** step. Minting this
second, differently-tagged GitHub Release *is* the submission here — there's just no third
party on the other end of it (see "Submit" in `CONTEXT.md`):

```yaml
# publishing-platform-stores template publish-obsidian v2 @<version>
name: Publish to Obsidian
on:
  workflow_dispatch:
    inputs:
      tag: { description: "App release tag to publish (e.g. v0.18.0)", required: true }
      run_id: { description: "Run ID of the build that produced the plugin bundle", required: true }

permissions:
  contents: write
  actions: read   # download-artifact reads another run

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/download-artifact@v8
        with:
          name: <PLUGIN_BUNDLE>
          path: build
          run-id: ${{ inputs.run_id }}
          github-token: ${{ github.token }}   # without it, run-id is ignored

      - name: Create Obsidian release
        env:
          GH_TOKEN: ${{ github.token }}
          GH_REPO: ${{ github.repository }}   # no checkout here, so gh cannot infer it
          TAG: ${{ inputs.tag }}
        run: |
          version="$(node -p "require('./build/manifest.json').version")"
          files=(build/main.js build/manifest.json)
          if [ -f build/styles.css ]; then files+=(build/styles.css); fi
          gh release create "$version" --title="$version" --draft \
            --target "$(gh api "repos/$GH_REPO/commits/$TAG" --jq .sha)" "${files[@]}"
```

## Gotchas

- **Tag must equal `manifest.json`'s `version` verbatim** — exact string, case-sensitive, no
  `v` prefix. The most common CI mistake here.
- The job needs `contents: write` to create the release. The `permissions:` block above grants it; the
  repo-wide "Read and write permissions" setting is not needed for that.
- The workflow creates a **draft** release — a human must click Publish; this is an
  intentional manual checkpoint even with full automation.
- No release-please/semantic-release convention in the ecosystem; version bumps go through the
  sample plugin's `version-bump.mjs` invoked via `npm version` hooks, keeping `package.json`,
  `manifest.json`, `versions.json` in lockstep before tagging.

## Docs

- `obsidianmd/obsidian-sample-plugin`: <https://github.com/obsidianmd/obsidian-sample-plugin>
- Submit a plugin: <https://docs.obsidian.md/plugins/releasing/submit-plugin>
- Release with GitHub Actions: <https://docs.obsidian.md/plugins/releasing/github-actions>
