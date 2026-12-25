# Build Legs

What each platform's build job needs beyond a plain `cargo build --release --target <target>`.

## Optimization

- **Linux, macOS:** the release profile of `Cargo.toml`.
- **Windows:** override it through the environment, to avoid antivirus false positives: `opt-level=3`, `lto="thin"`,
  `strip=false`, `codegen-units=16`, `panic="unwind"`, `RUSTFLAGS="-C target-feature=+crt-static"`.

## Cross-compilation

| Target group | Tool |
|---|---|
| musl (i686, armv7, aarch64) | `cross`, installed at a fixed commit ([permissions-and-pins.md](permissions-and-pins.md)) |
| ARM GNU | install `gcc-arm-linux-gnueabihf`, configure the linker in `~/.cargo/config.toml` |
| Other Linux | native `cargo build` |

## `apt-get`

Every step that runs `apt-get install` MUST have a time limit and a retry loop. GitHub's Ubuntu runners sometimes hold
the package lock in the background; a bare `apt-get` then waits 10 minutes or more without an error, and the
job never ends, which `fail-fast: false` does not help.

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

## Strip

| Target | Command |
|--------|---------|
| x86 Linux (gnu/musl) | `strip` |
| armv7 gnueabihf | `arm-linux-gnueabihf-strip` (skip if missing) |
| aarch64-linux-gnu | `aarch64-linux-gnu-strip` |
| aarch64-musl | skip (cross handles it) |
| Windows / macOS | no strip |

## Line endings

A Windows checkout rewrites LF to CRLF by default. CI on Linux never sees it; on the Windows leg, anything that
matches text by line fails: build scripts, code generation, test fixtures. The repo-root `.gitattributes` with
`* text=auto eol=lf` prevents it. A check that fails only on Windows: look at this file first.

## Bundled frontend (Tauri, wasm, embedded web UI)

When a build job also builds a web frontend, the frontend's type check and tests run on every platform of the matrix,
so one frontend error breaks all of them, even when the separate web CI on Linux was green. Before tagging a release
that touches the frontend, run locally the same commands the release build runs, e.g. `tsc --noEmit && npm test`.

## Windows package for the Microsoft Store

An `.msix` is packed in the Windows job, after the build. The manifest, the script and the step are in the
`publishing-platform-stores` skill, `references/desktop-msix-package.md`.
