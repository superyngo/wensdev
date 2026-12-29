# Plan: repo-guides 5.9.0, `init` offers missing shell tools (T75)
Status: In progress
Summary: Add the Tools phase, its tool list, and the Windows survey items; what is left is a run on a Windows host.

Spec: [2026-12-29-repo-guides-tool-offer.md](../spec/2026-12-29-repo-guides-tool-offer.md). Approved by the
owner 2026-12-29 for steps 1-5 and the list in step 6.

MINOR: no rule is added or changed. This plan edits this repo only.

## Files

| File | Change |
|---|---|
| `skills/repo-guides/references/tools.md` | New: the tool list with winget IDs, and how the offer runs |
| `skills/repo-guides/references/survey.md` | Windows only: yq, sed, gh, pandoc, pdftoppm, LibreOffice |
| `skills/repo-guides/references/procedures.md` | §Initialize Tools; `security.md` first in `work`; §Update follows a new survey with the offer |
| `skills/repo-guides/references/skills.md` | Complete `Requires`; new tokens; missing packages listed, not dropped |
| `skills/repo-guides/references/templates.md` | `workstation` v2 |
| `skills/repo-guides/SKILL.md`, `CHANGELOG.md` | 5.9.0 |
| ADR 0025, glossary, spec, backlog, `AGENTS.md`, `CONTEXT.md`, root `CHANGELOG.md` | Records and this repo's own version |

`skeleton.py`, `check_structure.py`, and the macOS survey do not change.

## Steps

1. Edit the skill → verify: `check_structure.py` passes; each winget ID exists upstream.
2. Write the records → verify: links and indexes resolve.
3. In a scratch `work` repo, fill `security.md`, then run `skeleton.py` → verify: the file is unchanged.
4. Another agent compares old and new `procedures.md` and `survey.md` rule by rule → verify: no rule lost.
5. One local commit, not pushed.
6. The owner runs §Windows checks → verify: each expected result holds, or the skill is corrected. Then
   ask about pushing.

## Changed after the review

The comparison in step 4 found one weakened rule, fixed: `security.md` is filled before the Skills phase
whether or not a tool was offered. It also closed gaps in the new text: an existing `security.md` is kept,
the `work` base path is settled first, the held survey is written to scratch before a restart, the PATH
line goes in the same command as each check, a sandbox denial is not read as missing, Python has its own
row, and sed is offered only when git is turned down.

## Windows checks

In a normal (not administrator) PowerShell window. Checks 1, 2, 5, and 6 only read. Check 3 installs jq and yq.

1. **Survey, before.** Expected: a row for each tool found, no error for the others.

   ```powershell
   Get-Command git,uv,node,rg,fd,jq,yq,sed,gh,pandoc,pdftoppm,soffice,winget -ErrorAction SilentlyContinue | Select-Object Name,Source
   ```

2. **sed in Git's folder.** Expected: `True` where Git for Windows is installed.

   ```powershell
   $git = (Get-Command git -ErrorAction SilentlyContinue).Source; $git
   if ($git) { Test-Path (Join-Path (Split-Path (Split-Path $git)) 'usr\bin\sed.exe') }
   ```

3. **Several IDs in one command.** Expected: both install, or winget says it is already installed. If jq
   and yq are both there, use two other missing IDs from `tools.md`. Note any administrator prompt.

   ```powershell
   winget install --source winget --exact jqlang.jq MikeFarah.yq
   ```

4. **PATH re-read, in the same window.** Expected: the first line may find nothing; after the second, both
   tools print a version, and yq's names `mikefarah`.

   ```powershell
   Get-Command jq,yq -ErrorAction SilentlyContinue | Select-Object Name,Source
   $env:Path += ';' + [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
   jq --version; yq --version
   ```

5. **LibreOffice's folder.** Expected: a version where it is installed, else nothing.

   ```powershell
   (Get-Item "$env:ProgramFiles\LibreOffice\program\soffice.exe" -ErrorAction SilentlyContinue).VersionInfo.ProductVersion
   ```

6. **From the agent.** Ask the agent on that host to run the PATH line and `jq --version` in one command. Expected: a
   version, without restarting the agent.
