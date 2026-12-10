# Survey commands

Read by procedures §Survey, at `init` and `update` only. Every command is read-only; run them one
at a time, never as one generated script, and record the results in the `workstation` template
([templates.md](templates.md)). Each item serves a `Requires` token in [skills.md](skills.md) or
a script's need; add an item only when a skill or script needs it.

Verified: the macOS column on macOS 26 (2026-12-10), except the rows marked "unverified". The
Windows column is unverified until a run on a Windows host.

## Windows (PowerShell, unverified)

| Item | Command | Records |
|---|---|---|
| OS, shell | `Get-CimInstance Win32_OperatingSystem \| Select Caption,Version`; `$PSVersionTable.PSVersion`; `Get-ExecutionPolicy -List` | OS and version, PowerShell version, execution policy per scope |
| VCS, runtimes | `Get-Command git,python,py,uv,node,bun,deno,winget -ErrorAction SilentlyContinue`, then `--version` for each one found; `py -0p`; `uv python list --only-installed` | Each tool's path and version. A `python` under `WindowsApps` is the Store alias: absent |
| Package sources | `Get-Command winget,scoop,choco -ErrorAction SilentlyContinue`; `pip config list`; `npm config get registry`; `uv` settings from `%APPDATA%\uv\uv.toml` if present | Which sources exist and which registry or proxy they use. No network call |
| Script hosts | `Get-Command cscript -ErrorAction SilentlyContinue` | Present or not; never used for automation |
| Shell tools | `Get-Command rg,fd,jq -ErrorAction SilentlyContinue`, then `--version` | Each found; else the fallback: `Select-String`, `Get-ChildItem`, `ConvertFrom-Json` |
| Office | `Get-ItemProperty HKLM:\SOFTWARE\Microsoft\Office\ClickToRun\Configuration`; the `Uninstall` keys under `HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall` whose `DisplayName` matches Office | Product, version, channel, bitness |
| Mail client | `[Type]::GetTypeFromProgID('Outlook.Application')` (registers nothing, starts nothing); `Get-AppxPackage Microsoft.OutlookForWindows` | Classic COM registered; new Outlook installed |
| Browsers | `Get-ChildItem "$env:LOCALAPPDATA\Microsoft\Edge\User Data\*\Bookmarks" -ErrorAction SilentlyContinue \| ForEach-Object { $_.Directory.Name }`; the same for `...\Google\Chrome\User Data\*\Bookmarks` and Firefox `$env:APPDATA\Mozilla\Firefox\Profiles\*\places.sqlite` | Profile directory ids with a bookmark store; never display names |
| Sync folders | `$env:OneDrive`, `$env:OneDriveCommercial`; `[Environment]::GetFolderPath('MyDocuments')` | Sync roots as variables; whether Documents resolves inside one |

Never: `Win32_Product`, `-ExecutionPolicy Bypass`, `-EncodedCommand`, WSH scripts, a network
call, an install, starting an Office app, reading file or mail content.

## macOS (zsh)

| Item | Command | Records |
|---|---|---|
| OS, shell | `sw_vers`; `dscl . -read /Users/$(id -un) UserShell` (`$SHELL` may be empty in an agent's shell) | OS version, login shell |
| VCS, runtimes | `xcode-select -p` first: without the developer tools, `/usr/bin/git` and `/usr/bin/python3` open an install prompt, so they are not run and count as absent. Then `/usr/bin/which git python3 uv node bun deno` and `--version` for each found; `uv python list --only-installed` | Each tool's path and version |
| Package sources | `/usr/bin/which brew`; `pip3 config list` only when `xcode-select -p` succeeded or `pip3` is not `/usr/bin/pip3` (that stub opens the same prompt); `npm config get registry` | Which sources exist and which registry or proxy they use. No network call |
| Script hosts | `/usr/bin/which osascript` | Present (JXA, for Office automation) |
| Shell tools | `/usr/bin/which rg fd jq`, then `--version` (`/usr/bin/which`, not `command -v` or the zsh builtin: an agent shell may define these as functions) | Each found; else the fallback: `grep`, `find`, `plutil` |
| Office | For each app present in `/Applications` (`test -d`): `defaults read "/Applications/<App>.app/Contents/Info" CFBundleShortVersionString` (unverified: no Office on the verifying host) | Version per app; LibreOffice if present |
| Mail client | Outlook version as for Office; new vs legacy Outlook (unverified: the setting's key is not yet known) | Outlook version; client kind when known |
| Browsers | `ls -d` on `~/Library/Application Support/Google/Chrome/*/Bookmarks` and `.../Microsoft Edge/*/Bookmarks`; Firefox `.../Firefox/Profiles/*/places.sqlite`; Safari `~/Library/Safari/Bookmarks.plist` exists (reading it needs Full Disk Access: record that, never prompt) | Profile directory ids with a bookmark store |
| Sync folders | `ls ~/Library/CloudStorage/`; `test -d "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents"` (iCloud Desktop & Documents) | Sync roots as `$HOME` paths; whether `~/Documents` is synced |

Never: a network call, an install, a command that opens a GUI prompt, starting an Office app,
reading file or mail content.
