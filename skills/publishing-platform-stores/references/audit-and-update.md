# Audit and Update

## Audit

Read-only: report each item as pass or fail with the file and line it rests on, and change
nothing. The targets are `publish-gate.yml`, every `publish-*.yml`, `pack-msix.ps1`, and the release workflow.

- [ ] `publish-gate.yml`, each `publish-*.yml` and `pack-msix.ps1` have their marker on line 1. Missing is v0;
      behind this skill's version → recommend §Update.
- [ ] No store is published from the build workflow itself, except in a project with one store and no approval.
- [ ] `publish-gate.yml` runs on the release workflow's `workflow_run: completed`, guarded by
      `conclusion == 'success' && event == 'push'`, and also has `workflow_dispatch` (`tag`,
      `run_id`) and `actions: write` ([publish-gate.md](publish-gate.md)).
- [ ] One approval: a single `publish-gate` environment, or one `publish-gate-<store>`
      environment per store job when publishing is selective (ADR 0002). Each has a
      required reviewer: `gh api repos/<owner>/<repo>/environments`.
- [ ] The gate dispatches every `publish-*.yml` in the repo, and nothing it dispatches is
      missing.
- [ ] Artifact stores take `workflow_dispatch` `tag` + `run_id` and download with
      `run-id: inputs.run_id` **and** `github-token`; without the token the action looks in its own
      run and finds nothing. A package that carries the app's version (Microsoft Store) is checked against `tag`
      before upload. Source-building stores take `tag` + optional `ref`, check out
      `ref: ${{ inputs.ref || inputs.tag }}`, and check a manifest version that follows the app's
      against `tag` before upload, failing loud. winget reads the public release and needs only `tag`.
- [ ] Every action is pinned to a commit with its version in a comment; secrets are named `<STORE>_<FIELD>`; a
      hard-to-reverse submit has a `dry_run` input.
- [ ] No `VSCE_PAT` and no `npx vsce`: the PAT stops on 2027-01-27 (VS Marketplace reference, §Moving
      from tokens).
- [ ] Each store's file matches its reference's §Workflow and §Gotchas (runner OS, auth flow).
- [ ] The project's release-status map lists every store that has a publish workflow.

## Update

The publish workflows and `pack-msix.ps1` are generated artifacts, so `update` applies changes to them, never
regenerated files.

1. Read the marker on line 1 of `publish-gate.yml`, each `publish-*.yml` and `pack-msix.ps1`. No marker is v0
   with an unknown baseline.
2. Read [CHANGELOG.md](../CHANGELOG.md) from the oldest `@` version onward (the whole file if
   unknown) and collect the `### Artifacts` lines for each file present. MAJOR steps crossed
   follow `migrations/` first.
3. Unknown baseline: run §Audit for that file, and each failing item is a change. Known
   baseline: each collected line is a change. A store added to the skill since is listed for
   the owner, not written.
4. Show each change as a hunk the owner accepts or skips. The owner's own steps, inputs, and
   env survive.
5. Restamp each reviewed marker `v<N> @<version>`. Commit once with explicit paths, naming
   skipped hunks in the body.
