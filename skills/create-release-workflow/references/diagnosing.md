# Diagnosing a Failed Release Run

The publish job needs every other job, so a failed leg publishes nothing, and most failures can be fixed under
the same tag.

- **Triage per-leg:** `gh run view <run-id>` lists every matrix leg's status;
  `gh run view <run-id> --job <job-id> --log-failed` (once the job has completed) pulls just
  the failing step's log. Don't guess from the summary — read the actual error.
- **Retry only what broke:** `gh run cancel <run-id>` then `gh run rerun <run-id> --failed`
  reruns only the failed/cancelled legs and reuses already-succeeded ones — far cheaper than
  re-tagging for a transient runner hang (it can happen even with the
  `apt-get` retry loop of [build-legs.md](build-legs.md)).
- **Fix-forward the same tag, don't bump the version:** if the run failed before the publish
  job ran, nothing was released — confirm with `gh release view vX.Y.Z` (404 = nothing
  published). Then commit the fix, and in a separate step move the tag to that commit:
  ```bash
  git tag -l --format='%(contents)' vX.Y.Z > <notes-file>    # before the old tag goes
  FIX=$(git rev-parse HEAD)
  git status --porcelain              # must print nothing
  git log -1 --format=%s "$FIX"       # must be the fix
  git tag -d vX.Y.Z && git push origin :refs/tags/vX.Y.Z
  git tag -a vX.Y.Z --cleanup=whitespace -F <notes-file> "$FIX"
  git push origin main && git push origin vX.Y.Z
  ```
  Keep `<notes-file>` outside the repo. Tag the ID, never whatever `HEAD` is by then: a tag made while the
  commit still runs lands on its parent. Without `--cleanup=whitespace`, git drops every line that starts with `#`,
  headings included.
  Never move a tag that a `gh release view` confirms already has published assets.
- **Green run, wrong text on the Release page:** the publish job read the commit message
  instead of the tag's ([release-notes.md](release-notes.md)). Correct the
  page with `gh release edit vX.Y.Z --notes-file <notes-file>` (it replaces the whole body, so keep
  the text the workflow added) and fix the workflow for the next release; the tag does not move.
- **Only a store step failed:** the release itself is out, so the tag stays. Fix the file, then dispatch the store
  workflow with the original `tag` and a `ref` that holds the fix (`publishing-platform-stores`). Moving the
  tag would rebuild every platform for binaries that do not change.
