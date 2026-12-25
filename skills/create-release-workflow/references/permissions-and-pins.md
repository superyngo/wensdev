# Permissions, Pins and Tests

A release workflow holds the right to publish under the project's name. Three habits keep a mistake or a
changed dependency from using it: read-only jobs, pinned tools, and tests that publishing waits for.

## Permissions

- The workflow has `permissions: contents: read`. Only the publish job has `contents: write`.
- No job needs `actions: write`: uploading and downloading artifacts within one run works without it.
- Checkouts in build and test jobs set `persist-credentials: false`. The publish job's checkout does not,
  because it fetches the tag again ([release-notes.md](release-notes.md)).
- A value from outside (a tag name, a manual input) reaches a script through `env:`, never as `${{ }}`
  inside `run:`. A tag typed by hand is checked against `^v[0-9]+\.[0-9]+\.[0-9]+[A-Za-z0-9.-]*$`.

## Pins

A tag such as `@v7` can be moved to other code; a commit cannot. So every action is written as
`owner/name@<commit> # <version>`. Look both up when the workflow is generated, and never take a commit
from memory:

```bash
gh release view --repo actions/checkout --json tagName --jq .tagName      # e.g. vX.Y.Z
gh api repos/actions/checkout/commits/vX.Y.Z --jq .sha
```

- **Rust:** the runners have `rustup`, so the toolchain needs no action:
  `rustup toolchain install stable --profile minimal --target <target> && rustup default stable`.
  A `rust-toolchain.toml` in the repo wins; then add the target to that toolchain.
- **`cross`:** its last release is from 2023, so it is installed from its repository at one commit:
  `cargo install cross --git https://github.com/cross-rs/cross --rev <commit> --locked`.
- Nothing updates a pin by itself. Offer a `.github/dependabot.yml` for `github-actions` (monthly); it
  updates the commit and the version comment. The `cross` commit stays manual.

## Tests

Publishing needs a `test` job that runs what CI runs. Without it nothing on the release path runs the
tests, and a CI workflow that someone switched off goes unnoticed.

## glibc

A gnu binary needs at least the glibc of the machine that built it, or close to it. `ubuntu-latest` moves to
a new image by itself, and the oldest supported system moves with it. A binary built on `ubuntu-24.04` or
later failed on Debian 12 with `GLIBC_2.39 not found`.

- **musl** is the portable Linux download: it has no glibc to match. The release text names it first.
- **gnu** legs name their image, `ubuntu-22.04` (glibc 2.35: Ubuntu 22.04, Debian 12 and later). GitHub
  removes an image some time after a newer one arrives; moving to the next one raises the floor, so the
  release notes say so.
- The step below fails the build when the binary asks for more than the release text promises.

## Skeleton

```yaml
permissions:
  contents: read

env:
  GLIBC_FLOOR: "2.35"   # what the release text promises for the gnu builds

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@<commit> # <version>
        with:
          persist-credentials: false
      - run: rustup toolchain install stable --profile minimal && rustup default stable
      - run: cargo test --workspace --locked   # the same commands as CI

  build:
    needs: verify-versions
    if: ${{ !failure() && !cancelled() }}
    # runs-on, strategy.matrix as usual; gnu legs use ubuntu-22.04
    steps:
      # ... checkout with persist-credentials: false, build ...
      - name: Check the glibc floor
        if: contains(matrix.target, '-linux-gnu')
        env:
          BINARY: target/${{ matrix.target }}/release/<BINARY_NAME>
        run: |
          need="$(readelf --version-info "$BINARY" | grep -o 'GLIBC_[0-9.]*' | sort -Vu | tail -1)"
          echo "needs $need"
          [ "$(printf '%s\n' "${need#GLIBC_}" "$GLIBC_FLOOR" | sort -V | tail -1)" = "$GLIBC_FLOOR" ] \
            || { echo "::error::needs $need, the release promises $GLIBC_FLOOR"; exit 1; }

  release:
    needs: [test, build]   # and every other build job
    if: github.ref_type == 'tag'   # a dry run builds and stops here
    runs-on: ubuntu-latest
    permissions:
      contents: write
```
