# Plan: how to build an MSIX package from a Tauri app (T60)

Status: Shipped (2026-12-25)
Summary: Adds one reference to `publishing-platform-stores` with a manifest, a pack script and the build step, taken
from confy, and corrects three statements about the Microsoft Store that the same review found.

## Finding

The Microsoft Store reference starts from a finished `.msix`, and Tauri itself only makes EXE and MSI installers
([Tauri docs](https://v2.tauri.app/distribute/microsoft-store/)). A reader has no way to get from one to the other.

confy has the missing part in production: `AppxManifest.xml`, `pack-msix.ps1` and a step in `release.yml`. Checked
2026-12-25: its v1.4.1 run packed version 1.4.1.0, and the Store publish run that followed succeeded.

## What confy's history adds

| # | Lesson | Evidence in confy |
|---|---|---|
| L1 | `Properties/DisplayName` must equal the name reserved in Partner Center, or the submission is rejected | `9e75de8` |
| L2 | A plain `cargo build` needs `--features custom-protocol`, or the app tries to load the dev server | comment in `release.yml` |
| L3 | The version is `x.y.z.0` from the tag. A run on a branch has no tag and packs `0.0.0.0`, which `makeappx` accepts | dry run of 2026-12-24 |
| L4 | Never pass `--noCommit` to `msstore publish`: the Store takes the package in only on commit, and the draft keeps the old one | `1b923d6` |
| L5 | `Resource Language` entries set the languages that Partner Center shows for the package | `8bda4e8` |

## Statements to correct

| # | `desktop-microsoft-store.md` now | Evidence | Correction |
|---|---|---|---|
| F1 | A package signed with another certificate is rejected | Microsoft: the Store [replaces any existing signature](https://learn.microsoft.com/windows/apps/publish/publish-your-app/msix/app-package-requirements) | No signature is needed; drop the rejection claim |
| F2 | With `listingData-<StoreId>.csv` in the repo, the release notes are "a source file, not a portal action" | No confy workflow or script reads the CSV; its `MSIX_STORE.md` says the text is edited in Partner Center | Say that CI does not send it (wording: decision 2) |
| F3 | The alias example uses `uap3:` and `desktop:` without declaring them | Read | List the two namespaces it needs |

## Approach

`makeappx` with confy's script, not Microsoft's newer `winapp` CLI. `winapp` has a
[Tauri guide](https://learn.microsoft.com/windows/apps/dev-tools/winapp-cli/guides/tauri) and writes the manifest and
icons itself, but none of our projects has shipped with it. The reference names it in one line as the alternative.

Changes to confy's version, so that it fits other projects:

- The script takes one or more executables and keeps their file names. An app with a console binary passes two; confy's
  separate `-CliExe` goes.
- The base manifest has no alias and no file types. Each is an addition: the alias in its own reference, file types as
  a short example.
- Values are escaped for XML, so that a publisher name with `&` works.

## Files

| File | Change |
|---|---|
| `publishing-platform-stores/references/desktop-msix-package.md` | New: manifest, `pack-msix.ps1` (artifact `pack-msix` v1), icons from `cargo tauri icon`, the build step, L1–L3 and L5 |
| `publishing-platform-stores/references/desktop-microsoft-store.md` | Link to it; F1, F2, L4. The `publish-msstore` template does not change |
| `publishing-platform-stores/references/desktop-msix-cli-alias.md` | F3 |
| `publishing-platform-stores/references/audit-and-update.md` | Audit and update also cover `pack-msix.ps1` |
| `create-release-workflow/references/build-legs.md` | One line that names the new reference |
| `rust-crossplatform-app/references/packaging-release.md` | The same |

Versions: `publishing-platform-stores` 1.5.0, `create-release-workflow` 1.5.2, `rust-crossplatform-app` 1.2.2. One commit.

Not included: ARM64 and `.msixbundle` (confy ships x64 only), and any change to confy.

## Checks

1. `check_structure.py`; the manifests are well-formed XML; `actionlint` on the build step.
2. A real run on a GitHub `windows-latest` runner (decision 1), with the script and manifests extracted from the
   reference, not retyped:
   - build a new Tauri app from the official template and pack it; publisher name with `&` and a non-ASCII display name
   - pack again with a console binary and the alias
   - sign with a test certificate and install; the app starts, and the alias runs the console binary
   - remove one namespace on purpose: `makeappx` fails and the script reports it
3. A fresh agent gets "publish my Tauri app to the Microsoft Store" and must reach the package step without
   guessing a value.

Not covered: a Store submission of a package made from the new template, and what the app window shows. A Pending
verification row stays open until a project submits one.

## Decisions for the owner

1. **Where the Windows test runs.** Recommended: a temporary branch of this public repo with a workflow that runs on
   push; the branch is deleted afterwards. Approval of this plan then includes that push and that deletion. The other
   way is the owner's own Windows machine, with commands from the agent.
2. **How the release notes reach the Store (F2).** confy's docs disagree: `development.md` has the CSV updated for each
   release, `MSIX_STORE.md` calls it an archive that nothing reads. Default without an answer: the skill says that CI
   does not send the text and that it is entered in Partner Center.

Answered 2026-12-25: 1. on the owner's Windows machine, over SSH, instead of a branch. 2. The default.

The machine (Windows 10 Home) has no Rust and no Windows SDK. The packing tools come from Microsoft's portable SDK
package, and the app to pack is confy's released v1.4.1 executable instead of a new Tauri app. The build step itself is
therefore checked only by confy's own runs.

## Tasks

- [x] **T60**: write the reference, make the corrections, run the checks, commit.

## Result

- On Windows 10, with the script and manifests taken from the reference: packing works with and without a console binary;
  a missing namespace or a missing executable stops it. The signed packages installed, the app process started in the
  desktop session, the update from the first to the second package worked, and the alias ran the console binary without
  opening the app. Test package and certificate were removed. The app's window was not looked at.
- A fresh agent worked through a whole request on paper and found gaps, now corrected: the feature flag did not exist in
  a new Tauri project (reproduced), the paths assumed a Cargo workspace, the console binary's build was not mentioned, the
  first submission has to be made by hand, and a pre-release tag got a real version number.
- What it found in the older `publish-msstore` template is T61.
