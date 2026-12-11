# repo-guides 4.4.0 `work` profile: Windows field report (T30)
Status: Resolved (2026-12-11)

The owner ran `repo-guides init` with `--profile work --vcs git` through an agent CLI (agy) on a
company Windows machine and reported the result. This record keeps that report's findings and
what was reproduced on a second Windows host, so `survey.md` can cite a Windows verification.

## Host of the report

Windows 11 Enterprise 25H2 (build 26200), Windows PowerShell 5.1 (MachinePolicy RemoteSigned,
LocalMachine Unrestricted); git 2.56.1, uv 0.13.13 (with CPython 3.15 only), rg, fd; Microsoft
365 Apps (x86); classic Outlook COM and new Outlook side by side; Edge and Chrome. No `py`, node,
bun, deno, jq, LibreOffice, or Firefox. The agent ran inside a workspace sandbox; three read-only
survey items were run outside it.

## What worked

- `skeleton.py --profile work --vcs git` ran with the standard library only: 25 files, every
  template marker stamped `@4.4.0`, `AGENTS.md` pinning 10 core and 5 `work` MUST rules,
  `.gitignore` correct.
- Survey: the `WindowsApps` Store-alias warning prevented a Store prompt; the Office
  ClickToRun key, the Outlook ProgID check, `$PSVersionTable`, `Get-ExecutionPolicy -List`, and
  `uv python list --only-installed` all returned. Outside the sandbox, `Get-AppxPackage` and the
  browser bookmark-store listing worked; classic Outlook COM and new Outlook coexist.
- Skills: the agent already offered `xlsx`, `pdf`, `docx`, and `pptx`, so none was installed.

## Findings

| # | Finding | Reproduced | Resolution (repo-guides 4.5.0) |
|---|---|---|---|
| F1 | `uv run … python3 …` fails on Windows (uv's Windows Python has no `python3`); `--python 3.14` with `--no-python-downloads` fails when another minor is installed | Yes, second host (uv 0.13.13): `python3` exit 9009; `--python 3.11` with none installed exit 2; `uv run --no-python-downloads <file>.py` runs | procedures §Initialize and `skeleton.py` run the file directly; PEP 723 `requires-python >=3.9`. wensdev's own `check_structure.py` command changed the same way |
| F2 | Under OneDrive Known Folder Move, `MyDocuments` points into OneDrive while `%USERPROFILE%\Documents` can remain a separate local folder | Not reproduced (no KFM on the second host) | `work.base-local` checks the chosen path itself: under no sync root, no reparse point in it or a parent; survey Sync folders row |
| F3 | `Get-CimInstance Win32_OperatingSystem` is denied in the sandbox | No (no sandbox on the second host) | OS row reads `HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion`; `CurrentBuild` >= 22000 is Windows 11 (`ProductName` says Windows 10) |
| F4 | `winget` (a `WindowsApps` alias) is found by `Get-Command` but fails to run in the sandbox; `%APPDATA%\uv\uv.toml`, `Get-AppxPackage`, and browser profile folders are denied | No | Survey rule: a denied item is `denied (sandbox)`, unknown rather than absent, never retried by another route; outside the sandbox only on approval |
| F5 | After the skeleton, the `AGENTS.md` `## This repo` placeholder and `NOW.md` `Week of YYYY-MM-DD` need hand edits | Yes, by reading `skeleton.py` | `NOW.md` is stamped with this week's Monday; §Initialize checks for leftover placeholders |
| F6 | In the sandbox git cannot read the global `.gitconfig`, so the first commit lacks an identity | No | §Initialize: ask the owner; no identity set on the agent's guess |

The owner added one more item while reviewing this report: Windows PowerShell 5.1 file writes
corrupt non-ASCII text by default. It became the core SHOULD `conduct.write-encoding`.
