---
name: create-release-workflow
description: Use when generating a GitHub Actions release workflow (.github/workflows/release.yml) for a Rust project with multi-platform binary builds (Linux/Windows/macOS, gnu/musl, x86/arm) triggered by v*.*.* tags
allowed-tools: Read, Write, Edit, Bash, Grep, Glob, AskUserQuestion
argument-hint: "[init|audit|update]"
metadata:
  version: "1.1.0"
  capabilities: "init audit update debug"
---

# Create Release Workflow (Rust)

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `init` | A Rust project needs a tag-triggered multi-platform release workflow | §Required Inputs through §Output |
| `audit` | `/create-release-workflow audit`, or "check my release workflow" | §Audit |
| `update` | `/create-release-workflow update` in a repo whose `release.yml` this skill generated | §Update |
| `debug` | A release run failed | §Diagnosing a Failed Release Run |

## Overview

Generates a complete `.github/workflows/release.yml` for cross-platform Rust binary releases. Acts as a DevOps engineer: collects project + target info from the user, then emits the full YAML.

## When to Use

- User wants to add release automation to a Rust project
- Need multi-platform builds (Linux gnu/musl, Windows MSVC, macOS Intel/ARM)
- Release is triggered by pushing `v*.*.*` tags
- Need SHA256SUMS, tar.gz packaging, and auto-generated changelogs

**Don't use for:** non-Rust projects or library-only crates (no binary). A project that already has a release workflow gets §Audit or §Update, not a fresh one.

## Required Inputs

Ask the user before generating:

1. **Binary name** — `<BINARY_NAME>` (Windows uses `<BINARY_NAME>.exe`)
2. **Cargo workspace?** — yes/no
3. **Build features** — e.g. `--features tls`, or none
4. **Target platforms** (let user check from the list below)
5. **Custom RUSTFLAGS per target** — e.g. armv7 needs `-C linker=arm-linux-gnueabihf-gcc`

### Target Platform Menu

**Linux (ubuntu-latest):**
- `x86_64-unknown-linux-gnu`, `i686-unknown-linux-gnu`
- `x86_64-unknown-linux-musl`, `i686-unknown-linux-musl`
- `armv7-unknown-linux-gnueabihf`, `armv7-unknown-linux-musleabihf`
- `aarch64-unknown-linux-gnu`, `aarch64-unknown-linux-musl`

**Windows (windows-latest):**
- `x86_64-pc-windows-msvc`, `i686-pc-windows-msvc`
- `aarch64-pc-windows-msvc` (optional) — cross-compiled on the x64 runner via
  `rustup target add aarch64-pc-windows-msvc`; artifact `<BINARY_NAME>-windows-aarch64.exe`

**macOS:**
- `x86_64-apple-darwin` → `macos-15-intel`
- `aarch64-apple-darwin` → `macos-latest`

## Build Strategy

### Optimization

| Platform | Strategy |
|----------|----------|
| Linux / macOS | Use `Cargo.toml` release profile (aggressive) |
| Windows | Override via env to avoid AV false positives: `opt-level=3`, `lto="thin"`, `strip=false`, `codegen-units=16`, `panic="unwind"`, `RUSTFLAGS="-C target-feature=+crt-static"` |

### Cross-Compilation

| Target group | Tool |
|--------------|------|
| musl (i686, armv7, aarch64) | `cross` (`cargo install cross --git https://github.com/cross-rs/cross`) |
| ARM GNU | install `gcc-arm-linux-gnueabihf`, configure `~/.cargo/config.toml` linker |
| Other Linux | native `cargo build` |

Any step that shells out to `apt-get install` (ARM GNU linker, musl-tools, etc.) MUST be
wrapped in a bounded timeout + retry loop, not a bare `sudo apt-get update && sudo apt-get
install -y <pkg>`. GitHub-hosted `ubuntu-latest` runners occasionally hold a background
dpkg/apt lock (e.g. `unattended-upgrades`) that makes a bare `apt-get` hang for 10+ minutes
with no error — it doesn't fail, it just never returns, silently stalling the whole matrix
(`fail-fast: false` doesn't help; the job itself never completes). Emit every such step as:

```yaml
- name: Install <pkg>
  if: matrix.kind == '<kind>'
  timeout-minutes: 6
  run: |
    for i in 1 2 3; do
      sudo timeout 90 apt-get update && sudo timeout 180 apt-get install -y <pkg> && exit 0
      echo "apt-get attempt $i failed/timed out, retrying in 10s..."
      sleep 10
    done
    exit 1
```

### Strip

| Target | Command |
|--------|---------|
| x86 Linux (gnu/musl) | `strip` |
| armv7 gnueabihf | `arm-linux-gnueabihf-strip` (skip if missing) |
| aarch64-linux-gnu | `aarch64-linux-gnu-strip` |
| aarch64-musl | skip (cross handles it) |
| Windows / macOS | no strip |

## Line Endings (`.gitattributes`)

Always emit a repo-root `.gitattributes` with `* text=auto eol=lf` alongside the workflow —
or confirm one already exists — whenever the matrix includes a `windows-latest` runner.
Windows checkouts default to git `core.autocrlf=true`, which silently rewrites LF source to
CRLF. This is invisible to any Linux-only CI (`ubuntu-latest` typecheck/test workflows never
see it) and only surfaces on the Windows leg of the release build itself — as spurious
failures in anything that does line-anchored text matching (build scripts, codegen, test
fixtures asserting on `\n`-delimited source). Diagnosed once as "Windows build fails a check
that never fails in CI" → check `.gitattributes` before anything else.

## Bundled Frontend / Webview Legs (Tauri, wasm, embedded web UI)

If a Desktop/Tauri leg builds a bundled web frontend (wasm core + TS/JS UI) as part of its
`beforeBuildCommand`, that build gate (typecheck + test) runs on every OS in the matrix —
including Windows and macOS — even if the project's separate "Web CI" workflow only runs on
`ubuntu-latest`. A frontend regression (e.g. a strict-null-check violation) can pass "Web CI"
green and still break every platform's Release build simultaneously. Before tagging a release
that touches the frontend, run its exact typecheck + test commands locally (same commands the
release workflow's frontend-build step runs, e.g. `tsc --noEmit && npm test`) — don't rely on
a same-OS CI workflow as a sufficient gate for a build step that also runs cross-platform.

## Release Artifacts

- **Linux / macOS:** `<BINARY_NAME>-<platform>.tar.gz`
- **Windows:** `<BINARY_NAME>-windows-<arch>.exe` (no archive)
- Always emit `SHA256SUMS`

## Release Metadata

- **Trigger:** push tags matching `v*.*.*`
- **Body:** annotated tag message as preamble + `generate_release_notes: true`
- `draft: false`, `prerelease: false`
- Windows legs present → the release body carries a **VirusTotal** section (see below)

## VirusTotal Scan (Windows artifacts)

Always emit this whenever the matrix includes a Windows target. Unsigned Rust `.exe`s trip
SmartScreen and AV heuristics; a public VirusTotal report linked from the release lets users
check a download before trusting it, and surfaces a false positive before users report it.

- **Where:** in the publish job, after artifacts are downloaded into the release directory and
  before `softprops/action-gh-release`. Scan only the Windows artifacts.
- **Secret:** `VT_API_KEY` (free VirusTotal account key). Guard the step with
  `if: env.VT_API_KEY != ''` so a fork or a repo without the key still releases. If the secret
  lives in a GitHub **environment** (e.g. `release`), the job MUST declare `environment:
  release` — environment secrets are invisible to jobs that don't, and the guard then skips
  the scan silently.
- **Rate:** `request_rate: 4` — the free public API allows 4 requests/minute.
- **Links into the body:** the action's `update_release_body` only works on `release` events,
  not on a tag-push workflow. Format the `analysis` output (`file=url,file=url`) into markdown
  yourself and splice it into `body:`.
- **Non-blocking:** upload only. Analysis finishes asynchronously on VirusTotal; never gate the
  release on detection counts.

```yaml
  release:
    needs: [build]
    runs-on: ubuntu-latest
    environment: release          # only if VT_API_KEY is an environment secret
    env:
      VT_API_KEY: ${{ secrets.VT_API_KEY }}
    steps:
      # ... checkout, download artifacts into release_files/, SHA256SUMS ...
      - name: VirusTotal scan (Windows)
        id: virustotal
        if: env.VT_API_KEY != ''
        uses: crazy-max/ghaction-virustotal@v5
        with:
          vt_api_key: ${{ env.VT_API_KEY }}
          request_rate: 4
          files: |
            release_files/*-windows-*
      - name: Format VirusTotal links
        id: vt_links
        env:
          ANALYSIS: ${{ steps.virustotal.outputs.analysis }}
        run: |
          {
            echo "body<<EOF"
            if [ -n "$ANALYSIS" ]; then
              echo "## 🛡️ VirusTotal"
              echo
              echo "$ANALYSIS" | tr ',' '\n' | while read -r line; do
                [ -z "$line" ] && continue
                echo "- [$(basename "${line%%=*}")](${line#*=})"
              done
              echo
            fi
            echo "EOF"
          } >> "$GITHUB_OUTPUT"
      # Create Release: add `${{ steps.vt_links.outputs.body }}` to `body:`
```

## Workflow Requirements

- `fail-fast: false` — platforms independent
- Publish job MUST `needs: [<every build job>]` — a single failed leg blocks the release; never let publish run against a partial artifact set
- Every build job MUST `needs: verify-versions` — see Version Consistency Gate below
- `permissions: contents: write, actions: write`
- Toolchain: `dtolnay/rust-toolchain@stable`
- Release action: `softprops/action-gh-release@v3` (Node 24 runtime; v1 ran on the retired Node 16)
- Ask user about extras: winget workflow_dispatch, `cargo-deny`, test runs, etc. (the VirusTotal scan is not an extra — it is default for Windows targets)

## Version Consistency Gate

Add a `verify-versions` job that every build job `needs:`, running before any platform starts
building. Check every version-bearing file in the repo against the tag being released, and
fail fast — not discovered N minutes into a multi-platform build, or worse, only at a
store-publish step run hours/days later (see `publishing-platform-stores`'s checkout-`ref`/
`tag` decoupling, whose whole reason to exist is this exact failure mode reaching all the way
to store submission after a tag is already cut and a full matrix already built).

- **Skip on dry runs.** Guard with `if: github.ref_type == 'tag'` — `workflow_dispatch` dry
  runs execute on a branch, not a release tag, and have no tag-derived version to check
  against. A skipped `needs:` dependency still counts as success for downstream jobs, so this
  doesn't block dry-run builds.
- **Every build/desktop job depends on it.** Add `needs: verify-versions` to each one (the
  publish job's existing `needs: [<every build job>]` then chains through automatically).
- **List every version-bearing file, not just `Cargo.toml`.** A workspace's crates typically
  inherit `version.workspace = true` from the root `Cargo.toml`, so one check there covers all
  of them — but a bundled web frontend (`web/package.json`), an editor extension
  (`editors/vscode/package.json`), or any other manifest with its own independent version
  field needs its own check line. Miss one and it silently drifts until something downstream
  discovers it — a publish workflow's own version-validation step, a store's manifest-mismatch
  rejection — by which point the tag is already cut and the full matrix already built.
- **Check the changelog too.** Verify `CHANGELOG.md` has a `## [vX.Y.Z]` heading matching the
  tag — catches "forgot to convert `[Unreleased]`" the same way.

```yaml
jobs:
  verify-versions:
    name: Verify version consistency
    if: github.ref_type == 'tag'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - name: Check all version files + CHANGELOG match the tag
        run: |
          tag="${GITHUB_REF_NAME#v}"
          fail=0
          check() {
            local label="$1" actual="$2"
            if [ "$actual" != "$tag" ]; then
              echo "::error::$label is '$actual', expected '$tag' (from tag ${GITHUB_REF_NAME})"
              fail=1
            fi
          }
          check "Cargo.toml [workspace.package].version" \
            "$(grep -m1 '^version' Cargo.toml | sed -E 's/version = "(.*)"/\1/')"
          # One `check` line per additional version-bearing file, e.g.:
          # check "web/package.json .version" "$(node -p "require('./web/package.json').version")"
          if ! grep -q "^## \[v${tag}\]" CHANGELOG.md; then
            echo "::error::CHANGELOG.md has no '## [v${tag}]' section"
            fail=1
          fi
          exit $fail

  build:
    needs: verify-versions
    # ...
```

## Diagnosing a Failed Release Run

The final publish job MUST gate on `needs: [<every build job>]` (already covered under
Workflow Requirements) so a single failed matrix leg blocks the GitHub Release entirely — no
partial release ever gets published. This makes failures cheap to fix forward:

- **Triage per-leg:** `gh run view <run-id>` lists every matrix leg's status;
  `gh run view <run-id> --job <job-id> --log-failed` (once the job has completed) pulls just
  the failing step's log. Don't guess from the summary — read the actual error.
- **Retry only what broke:** `gh run cancel <run-id>` then `gh run rerun <run-id> --failed`
  reruns only the failed/cancelled legs and reuses already-succeeded ones — far cheaper than
  re-tagging for a transient runner hang (see apt-get retry above; a genuine infra hang can
  still require one cancel+rerun cycle even with the retry loop in place).
- **Fix-forward the same tag, don't bump the version:** if the run failed before the publish
  job ran, nothing was released — confirm with `gh release view vX.Y.Z` (404 = nothing
  published). It's then safe to commit the fix, then move the tag to the new commit instead
  of cutting `vX.Y.(Z+1)` for a build-only fix:
  ```bash
  git tag -d vX.Y.Z && git push origin :refs/tags/vX.Y.Z
  git tag -a vX.Y.Z -m "..." && git push origin main && git push origin vX.Y.Z
  ```
  Never move a tag that a `gh release view` confirms already has published assets.
- **Don't move the tag for a downstream-only fix.** If the Release build/publish itself
  succeeded and only a *store* publish step failed on something unrelated to the built
  binaries (e.g. a version file the store publisher checks but the Rust build never touches),
  moving/retagging the app release just to fix that one file wastes the entire multi-platform
  build matrix on a rebuild that changes nothing about the binaries. Use
  `publishing-platform-stores`'s checkout-`ref`/`tag` decoupling instead — dispatch the store's
  publish workflow with the original `tag` and a `ref` pointing at the fix.

## Output

Emit the complete YAML file. No truncation, no placeholders left unresolved — substitute every `<...>` with the user's answers.

The first line is the artifact marker, stamped with this skill's `metadata.version`:

```yaml
# create-release-workflow template release v1 @<version>
```

## Audit

Read-only: report each item as pass or fail with the line it rests on, and change nothing. The
target is `.github/workflows/release.yml`, or whichever workflow the `v*.*.*` tag triggers.

- [ ] Marker `release v<N> @<version>` on line 1. Missing is v0; behind this skill's version
      → recommend §Update.
- [ ] A tag push triggers it on `v*.*.*` (a stricter pattern such as `v[0-9]*.*.*` passes);
      `fail-fast: false`; `permissions: contents: write, actions: write`.
- [ ] `verify-versions` is guarded by `if: github.ref_type == 'tag'`, every build job `needs:`
      it, it has one `check` line per version-bearing manifest in the repo, and it checks the
      `CHANGELOG.md` heading (§Version Consistency Gate).
- [ ] The publish job `needs:` every build job.
- [ ] Every `apt-get` step has the timeout + retry loop (§Cross-Compilation).
- [ ] Windows legs present: a repo-root `.gitattributes` with `* text=auto eol=lf`, and the
      VirusTotal step guarded by `env.VT_API_KEY != ''`, with `environment:` when the key is an
      environment secret and the links spliced into `body:` (§VirusTotal Scan).
- [ ] Artifacts are named per §Release Artifacts, and `SHA256SUMS` is emitted.
- [ ] `dtolnay/rust-toolchain@stable` and `softprops/action-gh-release@v3`.

## Update

`release.yml` is a generated artifact, so `update` applies changes to it, never a regenerated
file.

1. Read the marker on line 1. No marker is v0 with an unknown baseline.
2. Read [CHANGELOG.md](CHANGELOG.md) from the marker's `@` version onward (the whole file if
   unknown) and collect the `### Artifacts` lines for `release`. MAJOR steps crossed follow
   `references/migrations/` first.
3. Unknown baseline: run §Audit, and each failing item is a change. Known baseline: each
   collected line is a change. Take the binary name, targets, and features from the file; don't
   re-ask what it already shows.
4. Show each change as a hunk the owner accepts or skips. The owner's own jobs, steps, and env
   survive.
5. Stamp line 1 `# create-release-workflow template release v1 @<version>`. Commit once with
   explicit paths, naming skipped hunks in the body.
