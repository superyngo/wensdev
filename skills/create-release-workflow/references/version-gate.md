# Version Consistency Gate

Add a `verify-versions` job that every build job `needs:`, running before any platform starts
building. Check every version-bearing file in the repo against the tag being released, and
fail fast — not discovered N minutes into a multi-platform build, or worse, only at a
store-publish step run hours/days later (see `publishing-platform-stores`'s checkout-`ref`/
`tag` decoupling, whose whole reason to exist is this exact failure mode reaching all the way
to store submission after a tag is already cut and a full matrix already built).

- **Skip on dry runs.** Guard with `if: github.ref_type == 'tag'` — `workflow_dispatch` dry
  runs execute on a branch, not a release tag, and have no tag-derived version to check
  against. GitHub skips every job that needs a skipped job, so each build job also carries
  `if: ${{ !failure() && !cancelled() }}`: it runs when the gate was skipped, and stays blocked
  when the gate failed.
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
      - uses: actions/checkout@<commit> # <version>
        with:
          persist-credentials: false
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
    if: ${{ !failure() && !cancelled() }}   # still build when a dry run skips the gate
    # ...
```
