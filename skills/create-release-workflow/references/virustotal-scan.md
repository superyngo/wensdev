# VirusTotal Scan (Windows artifacts)

Always emit this whenever the matrix includes a Windows target. Unsigned Rust `.exe`s trip
SmartScreen and AV heuristics; a public VirusTotal report linked from the release lets users
check a download before trusting it, and surfaces a false positive before users report it.

- **Where:** in the publish job, after artifacts are downloaded into the release directory and
  before `softprops/action-gh-release`. Scan only the Windows artifacts.
- **Secret:** `VT_API_KEY` (free VirusTotal account key). Guard the step with
  `if: env.VT_API_KEY != ''` so a fork or a repo without the key still releases. If the secret
  lives in a GitHub **environment** (e.g. `release`), the job MUST declare `environment:
  release` — environment secrets are invisible to jobs that don't, and the guard then skips
  the scan silently.
- **Rate:** `request_rate: 4` — the free public API allows 4 requests/minute.
- **Links into the body:** the action's `update_release_body` only works on `release` events,
  not on a tag-push workflow. Format the `analysis` output (`file=url,file=url`) into markdown
  yourself and splice it into `body:`.
- **Non-blocking:** upload only. Analysis finishes asynchronously on VirusTotal; never gate the
  release on detection counts.

```yaml
  release:                        # `needs:`, `if:` and `permissions:` as in permissions-and-pins.md
    environment: release          # only if VT_API_KEY is an environment secret
    env:
      VT_API_KEY: ${{ secrets.VT_API_KEY }}
    steps:
      # ... checkout, download artifacts into release_files/, SHA256SUMS ...
      - name: VirusTotal scan (Windows)
        id: virustotal
        if: env.VT_API_KEY != ''
        uses: crazy-max/ghaction-virustotal@<commit> # <version, v5 or later>
        with:
          vt_api_key: ${{ env.VT_API_KEY }}
          request_rate: 4
          files: |
            release_files/*-windows-*
      - name: Format VirusTotal links
        id: vt_links
        env:
          ANALYSIS: ${{ steps.virustotal.outputs.analysis }}
        run: |
          {
            echo "body<<EOF"
            if [ -n "$ANALYSIS" ]; then
              echo "## 🛡️ VirusTotal"
              echo
              echo "$ANALYSIS" | tr ',' '\n' | while read -r line; do
                [ -z "$line" ] && continue
                echo "- [$(basename "${line%%=*}")](${line#*=})"
              done
              echo
            fi
            echo "EOF"
          } >> "$GITHUB_OUTPUT"
      # Create Release: add `${{ steps.vt_links.outputs.body }}` to `body:`
```
