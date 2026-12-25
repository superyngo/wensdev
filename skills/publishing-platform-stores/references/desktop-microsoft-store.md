# Microsoft Store (MSIX)

**Basis:** production (confy, live since v0.18.0).

## Mechanism

Microsoft Store Developer CLI (`msstore`) driving the Partner Center **Submission API**. The
CLI creates a submission, uploads the package, and commits it in one call — no hand-rolled
REST calls needed.

Ship an **unsigned** `.msix`: the Store signs every submission with its own certificate, and replaces a signature that is
already there. No certificate has to be bought.

No `.msix` yet: [desktop-msix-package.md](desktop-msix-package.md) builds one, from Tauri or any other desktop executable.

## One-time setup (Partner Center)

1. Register a developer account at partner.microsoft.com/dashboard (individual, one-time fee).
2. Reserve the app name, create the app listing.
3. *Product management → Product identity* — copy `Package/Identity/Name`,
   `Package/Identity/Publisher`, `Package/Properties/PublisherDisplayName` into the GitHub **repository variables**
   `MSIX_IDENTITY_NAME`, `MSIX_PUBLISHER` and `MSIX_PUBLISHER_DISPLAY`, which the pack step puts into the manifest.
   Until they are set, a Store upload fails identity validation even though sideload testing works.
4. Register a Microsoft Entra ID application; in Partner Center *Account settings → User
   management → Microsoft Entra applications*, assign it the **Manager** role. Collect:
   - Tenant ID
   - Client (application) ID
   - Client secret
   - Seller ID (*Account settings → Developer settings*)
   - Store product ID (*App identity → "Store ID"*)
5. Create a GitHub **Environment** (e.g. `publish-gate`) with a required reviewer — see
   [publish-gate.md](publish-gate.md).
6. **Make the first submission by hand**, age ratings included: the Submission API refuses an app that has none. Take the
   `.msix` from the artifact of the first tagged release run, upload it in Partner Center, and reject the
   gate for that release. The workflow takes over from the next one.

## Required secrets

Store them as **repository** secrets. The publish job names no environment, so an environment secret arrives empty.

| Secret | Source |
|---|---|
| `MSIX_SUBMISSION_TENANT_ID` | Entra ID app registration |
| `MSIX_SUBMISSION_CLIENT_ID` | Entra ID app registration |
| `MSIX_SUBMISSION_CLIENT_SECRET` | Entra ID app registration |
| `MSIX_SUBMISSION_SELLER_ID` | Partner Center → Developer settings |
| `MSIX_SUBMISSION_APP_ID` | Partner Center → App identity → Store ID |

## Workflow

Runs on **`windows-latest`, not `ubuntu-latest`** — the `msstore` CLI's Linux credential store
needs `libsecret` + a D-Bus Secret Service daemon that headless Ubuntu runners don't have;
Windows DPAPI works headless with no extra setup.

```yaml
# publishing-platform-stores template publish-msstore v4 @<version>
name: Publish to Microsoft Store
on:
  workflow_dispatch:
    inputs:
      tag:
        description: "Release tag whose .msix to publish (e.g. v0.18.0)"
        required: true
      run_id:
        description: "Run ID of the Release workflow that built the .msix"
        required: true
      dry_run:
        description: "Check the package and the sign-in, submit nothing"
        type: boolean
        default: false

permissions:
  contents: read
  actions: read   # download-artifact reads another run

jobs:
  publish:
    runs-on: windows-latest
    steps:
      - uses: actions/download-artifact@v8
        with:
          name: <ARTIFACT_NAME>            # e.g. desktop-x86_64-pc-windows-msvc
          path: msix
          run-id: ${{ inputs.run_id }}
          github-token: ${{ secrets.GITHUB_TOKEN }}

      - name: Verify the package version matches the tag
        shell: pwsh
        env:
          TAG: ${{ inputs.tag }}
        run: |
          $ErrorActionPreference = 'Stop'
          if ($env:TAG -cnotmatch '^v(\d+\.\d+\.\d+)$') { throw "tag $env:TAG is not vX.Y.Z" }
          $expected = "$($Matches[1]).0"
          Add-Type -AssemblyName System.IO.Compression.FileSystem
          $zip = [IO.Compression.ZipFile]::OpenRead((Resolve-Path 'msix/<PACKAGE_NAME>.msix').Path)
          try {
            $reader = [IO.StreamReader]::new($zip.GetEntry('AppxManifest.xml').Open())
            $actual = ([xml]$reader.ReadToEnd()).Package.Identity.Version
          } finally { $zip.Dispose() }
          if ($actual -ne $expected) { throw "package version $actual does not match tag $env:TAG ($expected)" }
          "package version $actual matches tag $env:TAG"

      - uses: microsoft/microsoft-store-apppublisher@v1.4

      - name: Configure Microsoft Store Developer CLI
        shell: bash
        run: |
          msstore reconfigure \
            --tenantId ${{ secrets.MSIX_SUBMISSION_TENANT_ID }} \
            --sellerId ${{ secrets.MSIX_SUBMISSION_SELLER_ID }} \
            --clientId ${{ secrets.MSIX_SUBMISSION_CLIENT_ID }} \
            --clientSecret ${{ secrets.MSIX_SUBMISSION_CLIENT_SECRET }}

      - name: Read the app record (dry run)
        if: ${{ inputs.dry_run }}
        shell: bash
        run: msstore apps get ${{ secrets.MSIX_SUBMISSION_APP_ID }}

      - name: Submit and publish to the Store
        if: ${{ !inputs.dry_run }}
        shell: bash
        run: msstore publish msix/<PACKAGE_NAME>.msix -id ${{ secrets.MSIX_SUBMISSION_APP_ID }}
```

`-id` is always passed explicitly (the CLI's "only needed if not `msstore init`-ed" caveat
doesn't apply to a repo that never ran `msstore init` / has no local `msstore.json`).

## Sideload testing (before Store identity exists)

```powershell
New-SelfSignedCertificate -Type Custom -Subject "CN=00000000-0000-0000-0000-000000000000" `
  -KeyUsage DigitalSignature -FriendlyName my-app-dev -CertStoreLocation Cert:\CurrentUser\My `
  -TextExtension @("2.5.29.37={text}1.3.6.1.5.5.7.3.3", "2.5.29.19={text}")
# export it, import into LocalMachine\TrustedPeople, then:
signtool sign /fd SHA256 /a <package>.msix
Add-AppxPackage <package>.msix
```

An app that also ships a console binary (CLI, TUI, worker) in the same package, or a package without a visible app:
read [desktop-msix-cli-alias.md](desktop-msix-cli-alias.md) before writing the manifest. The obvious manifest gets the
whole package rejected.

## Gotchas

- **Never pass `--noCommit` to `msstore publish`.** The Store takes the uploaded package in only when the submission is
  committed. Without that the draft keeps the previous package, and submitting it by hand publishes the old version again.
- `windows-latest` runner required for the publish step (headless credential store).
- **The package version must be the tag's `x.y.z.0`.** The workflow stops on a difference: a wrong `run_id`, a pre-release
  tag, or the `0.0.0.0` package of a dry run of the release.
- `dry_run` submits nothing. Its `msstore apps get` step follows Microsoft's command reference and has not run in a
  real project yet.
- WebView2 runtime cannot be bundled in the MSIX — rely on the inbox/Edge-updated runtime on
  Windows 10/11; a machine without it shows a WebView2 error at launch.
- **The listing text is not part of this upload**, release notes included: the workflow sends only the package. Update the
  text in Partner Center for each release, or the Store shows the previous version's notes. A
  `listingData-<StoreId>.csv` exported into the repo is a record; changing it changes nothing in the Store.
- Review time after submission varies — CI automates the upload/submit, not the approval.

## Docs

- Microsoft Store Developer CLI: <https://github.com/microsoft/store-submission-cli>
- Submission API: <https://learn.microsoft.com/windows/uwp/monetize/create-and-manage-submissions-using-windows-store-services>
