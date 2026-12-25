# Microsoft Edge Add-ons

**Basis:** official documentation; not run in production by the authoring project.

## Mechanism

Edge Add-ons **Update REST API** (`api.addons.microsoftedge.microsoft.com`), enabled per
extension via Partner Center's "Publish API" page. Endpoints: upload package
(`POST /v1/products/{productID}/submissions/draft/package`), check upload status, publish
submission, check publish status. **No endpoint creates a new product or edits listing
metadata** — first publish and metadata edits are Partner Center UI only.

Authentication is by API key (v1.1): headers `Authorization: ApiKey $ApiKey` and
`X-ClientID: $ClientID`. The older `client_secret` and access-token flow (v1) ended in January 2025; a
workflow that still uses it no longer works.

## GitHub Action

`wdzeng/edge-addon` (community-maintained, no first-party Microsoft action exists). Inputs:
`product-id`, `zip-path`, `api-key`, `client-id`.

## One-time setup

1. Partner Center → *Publish API* page → enable the new experience → create API credentials →
   yields Client ID + API Key (v1.1).
2. Note the product's `productID` (128-bit GUID, shown in Partner Center overview / package
   URL).

## Required secrets

| Secret | Source |
|---|---|
| `EDGE_PRODUCT_ID` | Partner Center, extension overview |
| `EDGE_CLIENT_ID` | Partner Center → Publish API credentials |
| `EDGE_API_KEY` | Partner Center → Publish API credentials |

## Workflow

```yaml
# publishing-platform-stores template publish-edge v3 @<version>
permissions:
  contents: read
  actions: read   # download-artifact reads another run

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/download-artifact@v8
        with:
          name: <EXTENSION_ZIP>
          path: build
          run-id: ${{ inputs.run_id }}
          github-token: ${{ github.token }}   # without it, run-id is ignored

      - uses: wdzeng/edge-addon@v2
        with:
          product-id: ${{ secrets.EDGE_PRODUCT_ID }}
          zip-path: build/extension.zip
          api-key: ${{ secrets.EDGE_API_KEY }}
          client-id: ${{ secrets.EDGE_CLIENT_ID }}
```

## Gotchas

- An API key expires 72 days after it is created. Put the renewal in a calendar or a scheduled
  reminder; a release after a quiet quarter otherwise fails on an expired key.
- No API for editing store listing metadata — description/screenshots stay Partner Center only.
- First publish of a brand-new extension must be done manually; the REST API only updates an
  existing submission.

## Docs

- Update REST API: <https://learn.microsoft.com/microsoft-edge/extensions/update/api/using-addons-api>
- Announcement of API keys, their 72 days and the end of v1: <https://blogs.windows.com/msedgedev/2024/09/30/enhanced-security-for-extensions-with-new-publish-api>
- Partner Center: <https://partner.microsoft.com/dashboard/microsoftedge/public/login>
