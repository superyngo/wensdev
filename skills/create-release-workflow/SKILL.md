---
name: create-release-workflow
description: Use when generating a GitHub Actions release workflow (.github/workflows/release.yml) for a Rust project with multi-platform binary builds (Linux/Windows/macOS, gnu/musl, x86/arm) triggered by v*.*.* tags
allowed-tools: Read, Write, Edit, Bash, Grep, Glob, AskUserQuestion
argument-hint: "[init|audit|update]"
metadata:
  version: "1.4.0"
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

Read items 1-3 from `Cargo.toml` and item 5 from `.cargo/config.toml` where they show them. Ask
the user for the target platforms, and for whatever the files leave open:

1. **Binary name** — `<BINARY_NAME>` (Windows uses `<BINARY_NAME>.exe`)
2. **Cargo workspace?** — yes/no
3. **Build features** — e.g. `--features tls`, or none
4. **Target platforms** (the user picks from the list below)
5. **Custom RUSTFLAGS per target** — e.g. armv7 needs `-C linker=arm-linux-gnueabihf-gcc`

### Target Platform Menu

**Linux, musl (`ubuntu-latest`) — the portable download, suggest it first:**
- `x86_64-unknown-linux-musl`, `i686-unknown-linux-musl`
- `armv7-unknown-linux-musleabihf`, `aarch64-unknown-linux-musl`

**Linux, gnu (`ubuntu-22.04`, a named image, never `ubuntu-latest`) — runs only on systems with that
image's glibc or newer:**
- `x86_64-unknown-linux-gnu`, `i686-unknown-linux-gnu`
- `armv7-unknown-linux-gnueabihf`, `aarch64-unknown-linux-gnu`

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
| musl (i686, armv7, aarch64) | `cross`, installed at a fixed commit ([permissions-and-pins.md](references/permissions-and-pins.md)) |
| ARM GNU | install `gcc-arm-linux-gnueabihf`, configure `~/.cargo/config.toml` linker |
| Other Linux | native `cargo build` |

Any step that shells out to `apt-get install` (ARM GNU linker, musl-tools, etc.) MUST be
wrapped in a bounded timeout + retry loop, not a bare `sudo apt-get update && sudo apt-get
install -y <pkg>`. GitHub-hosted Ubuntu runners occasionally hold a background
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
- **Body:** annotated tag message as preamble + `generate_release_notes: true`. The publish job
  MUST fetch the tag again before reading the message, or the page can show the commit message;
  emit the step in [references/release-notes.md](references/release-notes.md)
- `draft: false`, `prerelease: false`
- With gnu builds, the body names the musl file as the one for any Linux and states the glibc version the
  gnu files need
- Windows legs present → the release body carries a **VirusTotal** section (see below)

## VirusTotal Scan (Windows artifacts)

Windows legs present → always emit a VirusTotal scan of the Windows artifacts in the publish
job, non-blocking, gated on `env.VT_API_KEY != ''` (`environment:` too, when the key is an
environment secret), with its links spliced into the release `body:`. See
[references/virustotal-scan.md](references/virustotal-scan.md) for the exact step placement
and YAML.

## Workflow Requirements

- `fail-fast: false` — platforms independent
- Publish job MUST `needs: [test, <every build job>]` — failed tests or a single failed leg block the release; never let publish run against a partial artifact set
- Every build job MUST `needs: verify-versions` — see Version Consistency Gate below
- `permissions: contents: read` for the workflow; `contents: write` in the publish job only
- A `test` job runs the same commands as CI
- Every action, and `cross`, MUST be pinned to a commit looked up at generation time, with its version in a
  comment; the toolchain comes from `rustup`, not from an action
- gnu legs name their runner image and check the glibc version they need
- The reasons, the lookup commands and the YAML for these five:
  [references/permissions-and-pins.md](references/permissions-and-pins.md)
- Release action: `softprops/action-gh-release`, v3 or later
- Ask user about extras: winget workflow_dispatch, `cargo-deny`, Dependabot for the pins, etc. (tests and
  the VirusTotal scan are not extras)

## Version Consistency Gate

Add a `verify-versions` job, guarded by `if: github.ref_type == 'tag'`, that every build job
`needs:`. It MUST check every version-bearing file in the repo (not just the root
`Cargo.toml` — a workspace member, a bundled frontend, an editor extension can each carry its
own version field) plus the `CHANGELOG.md` heading, against the tag. See
[references/version-gate.md](references/version-gate.md) for the job and its script.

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
  git tag -a vX.Y.Z --cleanup=whitespace -F <notes-file>
  git push origin main && git push origin vX.Y.Z
  ```
  Save the old tag's message to `<notes-file>` before deleting the tag
  (`git tag -l --format='%(contents)' vX.Y.Z`). Without `--cleanup=whitespace`, git drops
  every line that starts with `#`, headings included.
  Never move a tag that a `gh release view` confirms already has published assets.
- **Green run, wrong text on the Release page:** the publish job read the commit message
  instead of the tag's ([references/release-notes.md](references/release-notes.md)). Correct the
  page with `gh release edit vX.Y.Z --notes-file <notes-file>` (it replaces the whole body, so keep
  the text the workflow added) and fix the workflow for the next release; the tag does not move.
- **Don't move the tag for a downstream-only fix.** If the Release build/publish itself
  succeeded and only a *store* publish step failed on something unrelated to the built
  binaries (e.g. a version file the store publisher checks but the Rust build never touches),
  moving/retagging the app release just to fix that one file wastes the entire multi-platform
  build matrix on a rebuild that changes nothing about the binaries. Use
  `publishing-platform-stores`'s checkout-`ref`/`tag` decoupling instead — dispatch the store's
  publish workflow with the original `tag` and a `ref` pointing at the fix.

## Output

Write the workflow to `.github/workflows/release.yml` with every `<...>` replaced by its real value.

The first line is the artifact marker, stamped with this skill's `metadata.version`:

```yaml
# create-release-workflow template release v4 @<version>
```

## Audit

Read-only: report each item as pass or fail with the line it rests on, and change nothing. The
target is `.github/workflows/release.yml`, or whichever workflow the `v*.*.*` tag triggers.

- [ ] Marker `release v<N> @<version>` on line 1. Missing is v0; behind this skill's version
      → recommend §Update.
- [ ] A tag push triggers it on `v*.*.*` (a stricter pattern such as `v[0-9]*.*.*` passes);
      `fail-fast: false`; the workflow has `contents: read` and only the publish job
      `contents: write`; no job has `actions: write`.
- [ ] `verify-versions` is guarded by `if: github.ref_type == 'tag'`, every build job `needs:`
      it, it has one `check` line per version-bearing manifest in the repo, and it checks the
      `CHANGELOG.md` heading (§Version Consistency Gate).
- [ ] The publish job `needs:` every build job and a job that runs the tests.
- [ ] CI is alive: `gh workflow list --all` shows no disabled workflow that should run.
- [ ] gnu legs name their runner image, not `ubuntu-latest`, and the release body states the glibc they need.
- [ ] Every `apt-get` step has the timeout + retry loop (§Cross-Compilation).
- [ ] Windows legs present: a repo-root `.gitattributes` with `* text=auto eol=lf`, and the
      VirusTotal step guarded by `env.VT_API_KEY != ''`, with `environment:` when the key is an
      environment secret and the links spliced into `body:` (§VirusTotal Scan).
- [ ] The publish job fetches the tag again before it reads the tag's message, or its
      `actions/checkout` is v6.0.2 or later, or that checkout sets `ref:` to the tag with
      `fetch-depth: 0` (references/release-notes.md).
- [ ] Artifacts are named per §Release Artifacts, and `SHA256SUMS` is emitted.
- [ ] Every `uses:` and the `cross` install are pinned to a commit with the version in a comment;
      `softprops/action-gh-release` is v3 or later.
- [ ] Build and test checkouts set `persist-credentials: false`; no `run:` contains `${{ inputs.` or a tag
      name expression.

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
5. Stamp line 1 `# create-release-workflow template release v4 @<version>`. Commit once with
   explicit paths, naming skipped hunks in the body.
