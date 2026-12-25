# Building the MSIX Package

**Basis:** production (confy, a Tauri app in the Microsoft Store) for the manifest and the build step. The build command
and the script are general forms of confy's. Tested on 2026-12-25: the feature flag and `--target-dir` on a new Tauri
project, on macOS; the script on Windows 10, where its packages were signed with a test certificate, installed, started and
updated. No package made by it has been submitted to the Store yet.

Tauri makes EXE and MSI installers, not MSIX. The package is made after the build, from the plain executable, with
`makeappx` of the Windows SDK. GitHub's `windows-latest` runner has the SDK. Everything here except §Build applies to any
desktop executable.

Microsoft's `winapp` CLI is an alternative that also writes the manifest and icons
([Tauri guide](https://learn.microsoft.com/windows/apps/dev-tools/winapp-cli/guides/tauri)). It is not tested here.

## Files

```
<tauri crate>/
  icons/                 Square44x44Logo.png, Square150x150Logo.png, StoreLogo.png
  msix/AppxManifest.xml
  msix/pack-msix.ps1
```

`cargo tauri icon <source.png>` writes the three icons with all others.

## Manifest

Replace `myapp`, the display names, the description and the languages. Leave the `__NAMES__`: the script fills them in.

```xml
<?xml version="1.0" encoding="utf-8"?>
<Package
  xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
  xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
  xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
  IgnorableNamespaces="uap rescap">

  <Identity Name="__IDENTITY_NAME__" Publisher="__PUBLISHER__" Version="__VERSION__" ProcessorArchitecture="x64" />

  <Properties>
    <DisplayName>My App</DisplayName>
    <PublisherDisplayName>__PUBLISHER_DISPLAY__</PublisherDisplayName>
    <Logo>Assets\StoreLogo.png</Logo>
  </Properties>

  <Dependencies>
    <TargetDeviceFamily Name="Windows.Desktop" MinVersion="10.0.17763.0" MaxVersionTested="10.0.22621.0" />
  </Dependencies>

  <Resources>
    <Resource Language="en-us" />
  </Resources>

  <Applications>
    <Application Id="myapp" Executable="myapp.exe" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements DisplayName="My App" Description="What the app does" BackgroundColor="transparent"
        Square150x150Logo="Assets\Square150x150Logo.png" Square44x44Logo="Assets\Square44x44Logo.png" />
    </Application>
  </Applications>

  <Capabilities>
    <rescap:Capability Name="runFullTrust" />
  </Capabilities>
</Package>
```

- **`Properties/DisplayName` MUST equal the name reserved in Partner Center**, or the submission is rejected. The name
  under `VisualElements` is the one in the Start menu and may be shorter.
- **`Application/@Id`** takes letters and digits, no hyphen; `Executable` is the exact file name.
- **`Resource Language`**: one line for each language of the app. Partner Center shows them as the package's languages.
- **A console binary in the same package:** [desktop-msix-cli-alias.md](desktop-msix-cli-alias.md).
- **"Open with" for file types:** add this inside `<Application>`, after `VisualElements`. The app gets the file path as
  its first argument.
  ```xml
  <Extensions>
    <uap:Extension Category="windows.fileTypeAssociation">
      <uap:FileTypeAssociation Name="documents">
        <uap:SupportedFileTypes>
          <uap:FileType>.toml</uap:FileType>
        </uap:SupportedFileTypes>
      </uap:FileTypeAssociation>
    </uap:Extension>
  </Extensions>
  ```

## Script

Set `@<version>` to this skill's `metadata.version`, and the two defaults for name and publisher display to the project's own. They serve test builds until the Store
identity exists.

```powershell
# publishing-platform-stores template pack-msix v1 @<version>
# Pack built executables into an unsigned .msix (Windows SDK needed).
#   pack-msix.ps1 -Exe target\release\myapp.exe -Version 1.2.3.0 -Out myapp.msix
#Requires -Version 7
param(
    [Parameter(Mandatory)][string[]]$Exe,
    [Parameter(Mandatory)][string]$Version,
    [Parameter(Mandatory)][string]$Out,
    [string]$IdentityName = $(if ($env:MSIX_IDENTITY_NAME) { $env:MSIX_IDENTITY_NAME } else { "me.myapp" }),
    [string]$Publisher = $(if ($env:MSIX_PUBLISHER) { $env:MSIX_PUBLISHER } else { "CN=00000000-0000-0000-0000-000000000000" }),
    [string]$PublisherDisplay = $(if ($env:MSIX_PUBLISHER_DISPLAY) { $env:MSIX_PUBLISHER_DISPLAY } else { "me" })
)
$ErrorActionPreference = "Stop"

$makeappx = Get-ChildItem "${env:ProgramFiles(x86)}\Windows Kits\10\bin\*\x64\makeappx.exe" -ErrorAction SilentlyContinue |
    Sort-Object FullName -Descending | Select-Object -First 1
if (-not $makeappx) { throw "makeappx.exe not found - is the Windows SDK installed?" }

$staging = Join-Path ([IO.Path]::GetTempPath()) "msix-$([guid]::NewGuid())"
New-Item -ItemType Directory -Path "$staging\Assets" | Out-Null
Copy-Item $Exe $staging
foreach ($logo in "Square44x44Logo.png", "Square150x150Logo.png", "StoreLogo.png") {
    Copy-Item "$PSScriptRoot\..\icons\$logo" "$staging\Assets"
}

$manifest = Get-Content "$PSScriptRoot\AppxManifest.xml" -Raw
foreach ($field in @{
        __VERSION__           = $Version
        __IDENTITY_NAME__     = $IdentityName
        __PUBLISHER__         = $Publisher
        __PUBLISHER_DISPLAY__ = $PublisherDisplay
    }.GetEnumerator()) {
    $manifest = $manifest.Replace($field.Key, [Security.SecurityElement]::Escape($field.Value))
}
Set-Content "$staging\AppxManifest.xml" $manifest -Encoding utf8

& $makeappx.FullName pack /d $staging /p $Out /o
if ($LASTEXITCODE -ne 0) { throw "makeappx failed ($LASTEXITCODE)" }
Write-Host "packed $Out (identity $IdentityName, version $Version, unsigned)"
```

A machine without the SDK: `makeappx.exe` and `signtool.exe` are also in the NuGet package
`Microsoft.Windows.SDK.BuildTools`, a zip file with the same `bin\<version>\x64` layout.

`makeappx` fails on a wrong manifest, such as a missing namespace or an `Executable` that is not in the package.

The script copies only the executables. Files from `bundle.resources` or `externalBin` in the Tauri config are not inside
the executable: copy them into `$staging` too, at the path where the app looks for them.

## Build

In the Windows x64 job of the release workflow; in a matrix, give both steps an `if:` for that target. Build the web
frontend first, with the command in `beforeBuildCommand` of the Tauri config: a plain `cargo build` does not run it.

```yaml
      - name: Build the app
        shell: bash
        env:
          RUSTFLAGS: "-C target-feature=+crt-static"   # plus the other Windows overrides of the release workflow, if any
        run: |
          cargo build --release --target x86_64-pc-windows-msvc --target-dir target \
            --manifest-path <TAURI_CRATE_DIR>/Cargo.toml --features tauri/custom-protocol

      - name: Pack .msix
        shell: pwsh
        env:
          MSIX_IDENTITY_NAME: ${{ vars.MSIX_IDENTITY_NAME }}
          MSIX_PUBLISHER: ${{ vars.MSIX_PUBLISHER }}
          MSIX_PUBLISHER_DISPLAY: ${{ vars.MSIX_PUBLISHER_DISPLAY }}
        run: |
          $version = if ($env:GITHUB_REF_NAME -match '^v(\d+\.\d+\.\d+)$') { "$($Matches[1]).0" } else { "0.0.0.0" }
          <TAURI_CRATE_DIR>/msix/pack-msix.ps1 `
            -Exe target/x86_64-pc-windows-msvc/release/<APP>.exe `
            -Version $version -Out <PACKAGE_NAME>.msix
```

Upload the `.msix` with the job's artifact. Its artifact name and file name are `<ARTIFACT_NAME>` and `<PACKAGE_NAME>` in
[desktop-microsoft-store.md](desktop-microsoft-store.md) §Workflow.

- **`--features tauri/custom-protocol` is required.** Without it the app tries to load the dev server and shows
  "localhost refused to connect". `cargo tauri build` turns it on by itself.
- **`--target-dir target`** puts the result in the same place with and without a Cargo workspace.
- **`+crt-static`** keeps the app from needing the Visual C++ runtime, which the package does not bring along.
- **A console binary too:** build its crate in the same step, with the same target and `--target-dir`, and pass both:
  `-Exe <path>/myapp.exe, <path>/mytool.exe`.
- **A branch or a pre-release tag packs version `0.0.0.0`.** It tests the packing; never submit it, and reject the gate
  for a pre-release tag.
- **The fourth part of the version stays 0**: the Store reserves it. Microsoft also asks for a first part above 0, but
  confy was published as `0.30.1.0`.
- **The package is unsigned**, so users cannot install it from a GitHub Release. If the publish job downloads every
  artifact, leave the `.msix` out of the release files.
