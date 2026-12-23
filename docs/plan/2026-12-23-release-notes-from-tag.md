# Plan: Release text from an annotated tag (T47)

Status: Shipped (2026-12-23)
Summary: The publish job fetches the tag again before reading its notes, tags keep their `#`
headings, and a release checks the published page.

`create-release-workflow` 1.1.1 → 1.2.0, `git-workflow` 1.0.1 → 1.1.0.
Source: two lessons from one project's releases, plus one finding made while checking them (3).

## Facts checked 2026-12-23

- Local reproduction: after a fetch of `+<sha>:refs/tags/<tag>`, `%(contents)` prints the commit
  message; `git fetch --force origin refs/tags/<tag>:refs/tags/<tag>` brings the annotation back.
- `actions/checkout` `src/ref-helper.ts` `getRefSpec`: current v4, v5 and v6.0.1 return
  `+<commit>:<tag ref>`; v6.0.2 and v7 return `+<ref>:<ref>`. The fix was not carried back to v4/v5.
- (3) `git tag -a` with `-m` or `-F` drops every line that starts with `#` (default cleanup `strip`), so
  `### Added` headings vanish. `--cleanup=whitespace` keeps them (git 2.54.0).
  `git-workflow` R.5 step 3 drafts headings of that form and step 5 tags with `-m`.

## Changes

### create-release-workflow 1.2.0 (artifact `release` v1 → v2)

1. New `references/release-notes.md`: the publish job's step that fetches the tag again, checks
   `git cat-file -t` is `tag`, and passes the notes to `body:`. A lightweight tag gives a warning and
   the text `Release <tag>`, never the commit message. Random output delimiter, so notes holding a line
   `EOF` do not break it. Says checkout v6.0.2+ keeps the tag by itself, and that the fetch needs the
   credentials checkout stores (`persist-credentials` not false).
2. `SKILL.md` §Release Metadata: one line pointing there. §Diagnosing: a green run with wrong text, corrected with
   `gh release edit <tag> --notes-file <file>`, no tag move; the retag example keeps headings.
3. §Audit: one item. Marker `release v2`. `CHANGELOG.md` `### Artifacts` line, so `update` carries it.
4. `references/version-gate.md` stays: that job reads no tag message, and the notes step works with
   any checkout version.

### git-workflow 1.1.0

1. R.5 step 5: notes in a file, `git tag -a vX.Y.Z --cleanup=whitespace -F <file>`; step 8 uses the same file.
2. R.5 step 7, auto: wait for the run, then compare the page's text and files with the tag; correct
   the text with `gh release edit`. If the user does not want to wait, the report says "not checked".
3. Step 9: the report states the result of that check.

### Records

T47, plan, plan index, both skill changelogs, root changelog. In the source repo: `Absorbed` lines,
lesson 3 added, changelog; then the inbox line goes.

## Checks

- The new step's script run in a clone in the state checkout v4 leaves: annotated tag with headings, lightweight
  tag, notes with a line `EOF`.
- YAML of the snippet parses. `check_structure.py`. No private name in tracked files.
- Commands of `git-workflow` step 7 run read-only against an existing release.
- Not covered: a real release run. The source repo's next release is the first.

## Result

- The step ran in clones where the tag had been overwritten by its commit: notes with `###`, `#42` and a
  line `EOF` came out whole; a lightweight tag gave the warning and `Release <tag>`; a signature
  was dropped. The step reads `%(contents)`, because `%(contents:subject)` joins a multi-line first
  paragraph into one line.
- Snippet YAML parses; `check_structure.py` OK; the step 7 commands ran on an existing release.
- `gh release edit --notes-file` replaces the whole body, so both skills say to keep added text.
