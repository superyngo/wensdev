# The Publish Gate

**Basis:** production (confy and wenget): triggers, guard, permissions and dispatch. The `start` helper was only tested
with a stand-in for `gh`. There is nothing to pin, because the template uses no action.

One workflow waits for the release run, asks for one approval, and starts every store workflow. Create the
environment `publish-gate` with a required reviewer first (repo Settings → Environments): an environment that does not
exist is created without a reviewer, and nothing asks for approval.

```yaml
# publishing-platform-stores template publish-gate v2 @<version>
name: Publish Gate
on:
  workflow_run:
    workflows: ["Release"]   # the `name:` of the release workflow, not its file name
    types: [completed]
  workflow_dispatch:         # approve again for a release that is already built
    inputs:
      tag:
        description: "Release tag to publish (e.g. v1.2.3)"
        required: true
      run_id:
        description: "Run ID of the Release workflow that built the artifacts"
        required: true

permissions:
  actions: write   # gh workflow run

jobs:
  publish:
    # a dry run of the release has event == workflow_dispatch and publishes nothing
    if: github.event_name == 'workflow_dispatch' || (github.event.workflow_run.conclusion == 'success' && github.event.workflow_run.event == 'push')
    runs-on: ubuntu-latest
    environment: publish-gate
    env:
      GH_TOKEN: ${{ github.token }}
      GH_REPO: ${{ github.repository }}
      TAG: ${{ github.event_name == 'workflow_dispatch' && inputs.tag || github.event.workflow_run.head_branch }}
      RUN_ID: ${{ github.event_name == 'workflow_dispatch' && inputs.run_id || github.event.workflow_run.id }}
    steps:
      - name: Start the store workflows
        run: |
          fail=0
          start() { gh workflow run "$1" --ref main -f tag="$TAG" -f run_id="$RUN_ID" || fail=1; }
          start publish-<store>.yml   # one line per store
          exit $fail
```

- For a tag push, `head_branch` holds the tag name.
- `workflow_run` and `gh workflow run` use the workflow files on the default branch, so the gate works only after it is
  merged there.
- One store that cannot start does not stop the others; the job still ends red.
- To repeat one store only, run its own workflow with the same `tag` and `run_id`. The gate is not needed for that.

## Choosing stores

When a release must not reach every store, split the job into one per store, each with its own
`environment: publish-gate-<store>` and one `start` line. All other lines stay the same. GitHub's review screen then shows
one checkbox per store for the same run, so it is still one visit. Each environment needs its own reviewer
list. Reasons: [ADR 0001](../docs/adr/0001-shared-publish-gate.md) and
[ADR 0002](../docs/adr/0002-selective-publish-gate.md).
