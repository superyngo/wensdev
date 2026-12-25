---
name: create-release-workflow
description: Use when generating a GitHub Actions release workflow (.github/workflows/release.yml) for a Rust project with multi-platform binary builds (Linux/Windows/macOS, gnu/musl, x86/arm) triggered by v*.*.* tags, or when auditing, updating or debugging one
allowed-tools: Read, Write, Edit, Bash, Grep, Glob, AskUserQuestion
argument-hint: "[init|audit|update|debug]"
metadata:
  version: "1.5.2"
  capabilities: "init audit update debug"
---

# Create Release Workflow (Rust)

For Rust projects that ship a binary. A project that already has a release workflow gets an audit or an update, not
a fresh file.

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `init` | A Rust project needs a tag-triggered multi-platform release workflow | The sections below |
| `audit` | `/create-release-workflow audit`, or "check my release workflow" | [audit-and-update.md](references/audit-and-update.md) §Audit |
| `update` | `/create-release-workflow update` in a repo whose `release.yml` this skill generated | [audit-and-update.md](references/audit-and-update.md) §Update |
| `debug` | A release run failed, or its page shows the wrong text | [diagnosing.md](references/diagnosing.md) |

For `debug`, open its file and skip the rest of this one.

## Required inputs

Read items 1-3 from `Cargo.toml` and item 5 from `.cargo/config.toml` where they show them. Ask
the user for the target platforms, and for whatever the files leave open:

1. **Binary name**: `<BINARY_NAME>` (Windows uses `<BINARY_NAME>.exe`)
2. **Cargo workspace?**
3. **Build features**, e.g. `--features tls`, or none
4. **Target platforms**, from the list below
5. **Custom RUSTFLAGS per target**, e.g. armv7 needs `-C linker=arm-linux-gnueabihf-gcc`

Also offer the extras: `cargo-deny`, winget (its own workflow, `publishing-platform-stores`), Dependabot for the pins.

## Target Platform Menu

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

## Requirements

The jobs are `verify-versions`, `test`, the build jobs, and one publish job.

| Requirement | Detail |
|---|---|
| Triggers: a pushed `v*.*.*` tag, and `workflow_dispatch`; started on a branch it is a dry run, which builds and publishes nothing | the publish job has `if: github.ref_type == 'tag'` |
| `verify-versions` runs on tags only and compares every version-bearing file and the `CHANGELOG.md` heading with the tag; every build job needs it | [version-gate.md](references/version-gate.md) |
| `test` runs the same commands as CI; the publish job needs `test` and every build job, so one failure publishes nothing | [permissions-and-pins.md](references/permissions-and-pins.md) |
| `contents: read` for the workflow, `contents: write` in the publish job only | same |
| Every action, and `cross`, pinned to a commit looked up now, with the version in a comment; the toolchain from `rustup` | same |
| gnu legs name their runner image and check the glibc they need | same |
| Build matrix with `fail-fast: false`; flags, cross-compilation, `apt-get`, strip and line endings per platform | [build-legs.md](references/build-legs.md) |
| The publish job fetches the tag again before it reads the notes | [release-notes.md](references/release-notes.md) |
| Windows legs: a VirusTotal scan in the publish job, never blocking, with its links in the body | [virustotal-scan.md](references/virustotal-scan.md) |

**Artifacts:** `<BINARY_NAME>-<platform>.tar.gz` for Linux and macOS, `<BINARY_NAME>-windows-<arch>.exe` for Windows
(no archive), and always `SHA256SUMS`.

**Release:** `softprops/action-gh-release`, v3 or later, with the tag's notes first in the body,
`generate_release_notes: true`, `draft: false`, `prerelease: false`. With gnu builds, the body names the musl file as
the one for any Linux and states the glibc version the gnu files need.

## Output

Write `.github/workflows/release.yml` with every `<...>` replaced by its real value. The first line is the
artifact marker, stamped with this skill's `metadata.version`:

```yaml
# create-release-workflow template release v5 @<version>
```

Windows legs: also write a repo-root `.gitattributes` with `* text=auto eol=lf`, or confirm it exists.
Run `actionlint` on the workflow when it is available. Once the file is on the default
branch, a dry run (`gh workflow run release.yml`, without a tag as `--ref`) builds every leg and publishes nothing;
offer it before the first tag.
