# A Console Binary inside an MSIX Package

**Basis:** production (confy, 2026-09-18, real Windows). For [desktop-microsoft-store.md](desktop-microsoft-store.md).

One `<Application>` node; the alias names its own `Executable`.

If the product has a console binary (CLI, TUI, headless worker) and the MSIX should expose it
on PATH, **do not give it a second `<Application>` node.** Declare the
`windows.appExecutionAlias` extension under the **GUI's** node and set the target on the
extension itself — `uap3:Extension` takes optional `Executable` and `EntryPoint` attributes
(plus `uap11:Subsystem="console"`):

Start from the manifest of [desktop-msix-package.md](desktop-msix-package.md), and declare two more namespaces on
`<Package>`; a missing one fails the package build:

```xml
  xmlns:uap3="http://schemas.microsoft.com/appx/manifest/uap/windows10/3"
  xmlns:desktop="http://schemas.microsoft.com/appx/manifest/desktop/windows10"
  IgnorableNamespaces="uap uap3 desktop rescap">
```

```xml
<Application Id="myapp" Executable="myapp-desktop.exe" EntryPoint="Windows.FullTrustApplication">
  <uap:VisualElements DisplayName="MyApp" … />
  <Extensions>
    <uap3:Extension Category="windows.appExecutionAlias"
                    Executable="mytool.exe" EntryPoint="Windows.FullTrustApplication">
      <uap3:AppExecutionAlias>
        <desktop:ExecutionAlias Alias="mytool.exe" />
      </uap3:AppExecutionAlias>
    </uap3:Extension>
  </Extensions>
</Application>
```

One visible Start-menu entry, `mytool` on PATH runs the console binary, no waiver, no second
icon set or DisplayName to localize. **Verified** (confy, 2026-09-18, real Windows):
`makeappx pack` accepts the attributes, `mytool --help` prints the console binary's usage, the
Start menu shows only the GUI, and the GUI's file associations still work.

Getting here cost four Store-blocking defects, and the trap is that each one's obvious fix is
wrong:

- **An alias launches its parent `<Application>` node's `Executable` unless the extension
  declares its own.** Nested under the GUI node with no `Executable` attribute, the `mytool`
  alias silently opened the **GUI** even though `mytool.exe` was bundled in the same package.
  The fix is the `Executable` attribute above — *not* a second `<Application>` node.
- **A second `<Application>` node is a dead end in both states.** Hidden
  (`AppListEntry="none"` — the only way to keep a node out of the Start menu) the Store
  rejects the **whole package**:
  `Package acceptance validation error: The package file <pkg>.msix specifies a headless app.`
  `You don't have permission to create a headless app. Please update AppListEntry="none" …`
  `and also ensure you have the waiver "HeadlessAppBypass" associated to this app.`
  The check is **per-`<Application>`**: a visible GUI node in the same package does **not**
  exempt a hidden sibling. Left visible, the node installs a tile most console binaries
  cannot serve — a CLI that requires a file argument gets no argv from Start-menu activation,
  so clicking it flashes a usage error and exits.
- **`Application/@Id` must match `([A-Za-z][A-Za-z0-9]*)(\.[A-Za-z][A-Za-z0-9]*)*`.** A hyphen
  fails the package build, not the submission: `MakeAppx C00CE169`. `my-app-cli` → `myappcli`.
- **A winget/scoop-installed copy of the same binary shadows the alias stub**, which is how a
  broken alias survives weeks of "it works for me":
  `%LOCALAPPDATA%\Microsoft\WinGet\Links` precedes `%LOCALAPPDATA%\Microsoft\WindowsApps` in
  the user PATH. Test the alias by the stub, never by PATH:

  ```powershell
  where.exe mytool                                                # expect exactly one hit
  & "$env:LOCALAPPDATA\Microsoft\WindowsApps\mytool.exe" --help    # bypasses PATH order
  ```

Still true regardless of shape: the release build must place the console binary in the package
root next to the GUI executable. Build both in one job and give both to `pack-msix.ps1 -Exe`.

## If you do end up needing `HeadlessAppBypass`

Only a package with **no** visible entry point (a pure CLI or service) genuinely needs it —
and Microsoft's own [packaging-a-CLI guide](https://learn.microsoft.com/windows/apps/dev-tools/winapp-cli/guides/packaging-cli)
prescribes `AppListEntry="none"` without mentioning the waiver, so the rejection is a
surprise. Request it **before** uploading the package: email `storeops@microsoft.com` with the
Store ID, `Identity/Name`, `Identity/Publisher`, publisher display name, the verbatim
validation error, and why the hidden node exists. Expect a reply of the form *"We have enabled
the HeadlessAppBypass waiver for the requested product."* If email goes unanswered, open a
**Business support** ticket
(<https://support.serviceshub.microsoft.com/supportforbusiness/create?sapId=bc9d4067-7218-61b9-1d2c-68ae591acf9d>)
under *Developer, Student and Startup Programs → Dev Center → Account Management* — the
Windows Developer Support form lacks that category and dead-ends. `partnerops@microsoft.com`
is the historically unanswered address.
