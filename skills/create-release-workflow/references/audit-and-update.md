# Audit and Update

## Audit

Read-only: report each item as pass or fail with the line it rests on, and change nothing. The
target is `.github/workflows/release.yml`, or whichever workflow the `v*.*.*` tag triggers.

- [ ] Marker `release v<N> @<version>` on line 1. Missing is v0; behind this skill's version
      → recommend §Update.
- [ ] A tag push triggers it on `v*.*.*` (a stricter pattern such as `v[0-9]*.*.*` passes);
      `fail-fast: false`; the workflow has `contents: read` and only the publish job
      `contents: write`; no job has `actions: write`.
- [ ] `verify-versions` is guarded by `if: github.ref_type == 'tag'`, every build job `needs:`
      it and has `if: ${{ !failure() && !cancelled() }}` (without that, a dry run builds nothing), it has one `check` line per version-bearing manifest in the repo, and it checks the
      `CHANGELOG.md` heading ([version-gate.md](version-gate.md)).
- [ ] The publish job `needs:` every build job and a job that runs the tests, and runs on a tag only
      (`if: github.ref_type == 'tag'`, or an equal condition); `workflow_dispatch` on a branch gives a dry run.
      An owner's manual publish that takes the tag as an input passes only when every job, tests included, checks out
      the commit of that tag, and publishing is off unless ticked. Otherwise it publishes the branch it was started
      from under the typed version.
- [ ] CI is alive: `gh workflow list --all` shows no disabled workflow that should run.
- [ ] gnu legs name their runner image, not `ubuntu-latest`, and the release body states the glibc they need.
- [ ] Every `apt-get` step has the timeout + retry loop ([build-legs.md](build-legs.md)).
- [ ] Windows legs present: a repo-root `.gitattributes` with `* text=auto eol=lf`, and the
      VirusTotal step guarded by `env.VT_API_KEY != ''`, with `environment:` when the key is an
      environment secret and the links spliced into `body:` ([virustotal-scan.md](virustotal-scan.md)).
- [ ] The publish job fetches the tag again before it reads the tag's message, or its
      `actions/checkout` is v6.0.2 or later, or that checkout sets `ref:` to the tag with
      `fetch-depth: 0` ([release-notes.md](release-notes.md)).
- [ ] Artifacts are named as `SKILL.md` §Requirements says, and `SHA256SUMS` is emitted.
- [ ] Every `uses:` and the `cross` install are pinned to a commit with the version in a comment;
      `softprops/action-gh-release` is v3 or later ([permissions-and-pins.md](permissions-and-pins.md)).
- [ ] Build and test checkouts set `persist-credentials: false`; no `run:` contains `${{ inputs.` or a tag
      name expression.

## Update

`release.yml` is a generated artifact, so `update` applies changes to it, never a regenerated
file.

1. Read the marker on line 1. No marker is v0 with an unknown baseline.
2. Read [CHANGELOG.md](../CHANGELOG.md) from the marker's `@` version onward (the whole file if
   unknown) and collect the `### Artifacts` lines for `release`. MAJOR steps crossed follow
   `migrations/` first.
3. Unknown baseline: run §Audit, and each failing item is a change. Known baseline: each
   collected line is a change. Take the binary name, targets, and features from the file; don't
   re-ask what it already shows.
4. Show each change as a hunk the owner accepts or skips. The owner's own jobs, steps, and env
   survive.
5. Stamp line 1 `# create-release-workflow template release v5 @<version>`. Commit once with
   explicit paths, naming skipped hunks in the body.
