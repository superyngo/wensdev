# Release mode

Run the checks of `SKILL.md` first.

## R.1 Branch and sync

Uncommitted changes (`git status --porcelain` non-empty) → ask whether to commit them now (R.3); a release
needs a clean tree. Then bring the branch up to date **before** any merge:

```bash
git fetch origin
BRANCH=$(git branch --show-current)
git log --oneline HEAD..origin/main         # commits this release would miss
```

**Sync a branch** that exists on the remote (`git rev-parse --verify -q origin/$BRANCH`; without it there is nothing to
sync). Behind or diverged: show `git log --oneline HEAD..origin/$BRANCH` and
`git diff HEAD...origin/$BRANCH --stat`, then ask: **Rebase**
(`git pull --rebase=merges origin $BRANCH`, recommended) / **Merge** / **Cancel**. A plain `--rebase` drops local merge
commits, and R.6 can then no longer delete the merged branch.

**On `main`:** sync it. **On another branch:** warn and ask, because a release off `main` may miss CI, target the wrong
ref, or lack the commits listed above.

- **Continue on this branch**: sync it as above; the release stays on `$BRANCH`.
- **Switch to main**: update `main`, then merge.
  ```bash
  FEAT_BRANCH=$BRANCH                      # for the cleanup in R.6
  git checkout main && git merge --ff-only origin/main && git merge --no-ff "$FEAT_BRANCH"
  BRANCH=main
  ```
  If `--ff-only` refuses, local `main` has commits of its own: sync it as above, then merge.
- **Cancel**.

On any conflict: stop and show it. If `main` is protected, a direct push is refused: bring the changes in through a
pull request first, including the release commit of R.5, and tag the commit that is then on `main`.

## R.2 Quality gates

With the commands of the project type table in `SKILL.md`: **format → lint → type check → test**.
All must pass. Auto-fixes are committed in R.3. If a check fails and cannot auto-fix, ask whether to continue.

## R.3 Commit

Follow §Commit of `SKILL.md`.

## R.4 Release or not

```bash
LAST_TAG=$(git describe --tags --abbrev=0 2>/dev/null || echo "")
[ -n "$LAST_TAG" ] && git log $LAST_TAG..HEAD --pretty=format:"%s" \
                   || git log --pretty=format:"%s" --max-count=20
```

Suggested semver bump from Conventional Commits: `BREAKING CHANGE` / `!:` → **major**;
`feat:` → **minor**; everything else → **patch**.

Show last version + change summary + suggested version, then ask:
`[1] suggested version  [2] custom version  [3] push only`. `[3]` → push, then R.6.

## R.5 Cut the release

1. **Normalize** — accept `v1.2.3` or `1.2.3`; use the `v` prefix internally.
2. **Bump every version-bearing file** (no `v` prefix) — Rust `Cargo.toml`, Node
   `package.json`, Python `pyproject.toml`. A workspace whose crates use
   `version.workspace = true` needs only the root, but a bundled web frontend or editor
   extension has its own manifest. Update the lockfile too (`cargo update --workspace`, `npm install
   --package-lock-only`), since the next build would otherwise rewrite it after the commit. If a file cannot be
   updated, stop: `create-release-workflow`'s `verify-versions` job fails the build on one missed file.
3. **CHANGELOG.md** — convert `## [Unreleased]` into a dated section, leaving an empty
   `## [Unreleased]` behind. Move the existing `[Unreleased]` body under the new heading
   verbatim; draft entries from commits (template below) only when `[Unreleased]` is empty:
   ```markdown
   ## [vX.Y.Z] - YYYY-MM-DD
   ### Added / Changed / Fixed / Docs
   - from feat: / refactor:,chore: / fix: / docs: commits
   ```
4. **README.md** — update the version badge or references if present.
5. **Commit, then tag** — two separate steps. Write the notes to a file outside the repo first
   (`Release vX.Y.Z`, a blank line, then the version's CHANGELOG entries); steps 7 and 8 use the same file:
   ```bash
   git add -- <the files of steps 2-4, lockfile included>
   git commit -m "chore: release vX.Y.Z"
   ```
   Only after that command has succeeded, start the second one. It reads the commit ID once and checks and
   tags that same ID:
   ```bash
   REL=$(git rev-parse HEAD)
   git status --porcelain               # must print nothing
   git log -1 --format=%s "$REL"        # must be the release commit
   git show "$REL:Cargo.toml"           # must hold X.Y.Z; the same for every file of step 2 and the lockfile
   git tag -a vX.Y.Z --cleanup=whitespace -F <notes-file> "$REL"
   ```
   Read the version from the commit, not from the working tree. A tag placed while the commit was still
   running once landed on the parent commit, and the published binaries reported the old version.
   Without `--cleanup=whitespace`, git drops every line that starts with `#`, so headings such
   as `### Added` vanish from the tag.
6. **Push**: `git push origin $BRANCH && git push origin vX.Y.Z`. Not `--tags`: it pushes every local tag, and
   each `v*` tag starts a release.
7. **Auto-release detection**: does a workflow create the GitHub Release when a `v*` tag is pushed?
   `rg -l 'tags:|gh-release|gh release create' .github/workflows/`, then read the matches. A tag workflow that only
   tests or deploys does not count.
   - **auto** — GitHub Actions creates the Release; give the Actions link
     `https://github.com/<owner>/<repo>/actions` and skip step 8. Wait for the run, then read
     the published page, because a green run does not show that the page is right:
     ```bash
     gh run list --branch vX.Y.Z --limit 5   # id of the release run
     gh run watch <run-id> --exit-status
     gh release view vX.Y.Z --json body,assets --jq '.body, .assets[].name'
     ```
     The body must contain the notes from `<notes-file>` (text the workflow adds is fine), and
     every expected file must be listed. Wrong text → `gh release edit vX.Y.Z --notes-file
     <notes-file>`, which replaces the whole body, so first add to the file any text the workflow
     added; the tag does not move. If the run fails, use the `debug` part of
     `create-release-workflow` before retagging. If the user does not want to wait, report
     the page as not checked.
   - **manual** — continue.
8. **Create the Release manually**, with `gh`:
   ```bash
   gh release create vX.Y.Z --title "Release vX.Y.Z" --notes-file <notes-file>
   ```
   Fallback: `https://github.com/<owner>/<repo>/releases/new?tag=vX.Y.Z`
9. **Report** updated files, tag, push status, the Release / Actions link, and whether the
   published page was checked and matched.
10. **Offer the scratch sweep** when the repo has `docs/tmp/`: `repo-guides`, procedures §Sweep tmp. It
    reports a classification and waits for approval; it removes nothing unasked.

## R.6 Clean up the feature branch

If `FEAT_BRANCH` was set in R.1 and the release succeeded, ask before removing the merged
local branch:

```bash
git branch -d "$FEAT_BRANCH"   # -d is safe; refuses if unmerged
```

Use `-d` only, never `-D`. If git refuses, report and leave the branch.
