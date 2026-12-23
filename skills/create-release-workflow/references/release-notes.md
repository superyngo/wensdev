# Release Notes from the Tag

The publish job puts the annotated tag's message at the top of the release `body:`. Reading it
straight after checkout can give the wrong text without any error.

- **Why:** on a tag push, `actions/checkout` before v6.0.2 (every v4 and v5 included) with no `ref:`
  input fetches `+<commit sha>:refs/tags/<tag>`. The local tag then points at the commit, and
  `%(contents)` prints the commit message. The output is not empty, so a fallback for an
  empty message never runs, and `fetch-depth: 0` does not help.
- **Fix:** fetch the tag again before reading it. This works with any checkout version. v6.0.2 and
  later keep the tag themselves, and so does an older version whose step sets `ref:` to the tag (such
  as `ref: ${{ github.ref }}`) with `fetch-depth: 0`; the step stays harmless there.
- **Lightweight tag:** it has no notes. The step warns and writes `Release <tag>`, never the commit
  message.
- **Credentials:** in a private repo the fetch uses the token checkout stores, so don't set
  `persist-credentials: false` on this job's checkout.
- **Where:** in the publish job, after `actions/checkout` and before `softprops/action-gh-release`.

```yaml
      - name: Read release notes from the tag
        id: notes
        env:
          TAG: ${{ github.ref_name }}   # a manual run with a tag input: use that input
        run: |
          git fetch --force origin "refs/tags/$TAG:refs/tags/$TAG"
          if [ "$(git cat-file -t "refs/tags/$TAG")" = tag ]; then
            # %(contents) includes a signature; drop it
            git for-each-ref --format='%(contents)' "refs/tags/$TAG" \
              | sed '/^-----BEGIN .*SIGNATURE-----$/,$d' > "$RUNNER_TEMP/notes.md"
          else
            echo "::warning::$TAG is not an annotated tag, so the release has no notes"
            echo "Release $TAG" > "$RUNNER_TEMP/notes.md"
          fi
          # random delimiter: notes may contain a line such as EOF
          delim="notes_$(openssl rand -hex 16)"
          {
            echo "body<<$delim"
            cat "$RUNNER_TEMP/notes.md"
            echo "$delim"
          } >> "$GITHUB_OUTPUT"
      # Create Release: start `body:` with `${{ steps.notes.outputs.body }}`
```

The tag must hold the full notes in the first place: `git tag -a` drops every line that starts with
`#`, headings included, unless it gets `--cleanup=whitespace`.
