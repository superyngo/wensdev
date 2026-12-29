# Tool offer

Read by procedures §Initialize Tools, on a Windows host whose survey found a listed tool missing. macOS
has no offer yet: a missing tool keeps its fallback.

Checked: package IDs, scopes, and dependencies against the manifests in microsoft/winget-pkgs
(2026-12-29). Run on one Windows 10 host the same day, over SSH with administrator rights: jq and yq in one
command, sed in Git's folder, and the PATH re-read below. Not tried: the other IDs, and a normal window.

## Tools

`Admin` says whether the install may open an administrator prompt. `if VC++` means only where the
Microsoft Visual C++ runtime is missing, which winget then installs first.

| Tool | Profiles | winget ID | Admin | For | Without it |
|---|---|---|---|---|---|
| git | all | `Git.Git` | may | History, `VCS: git`; brings sed, awk, and grep | `VCS: none` |
| uv | all | `astral-sh.uv` | if VC++ | Runs this skill's scripts and Python packages | Any Python 3 the survey found |
| python | all | none: `uv python install` | no | Runs `skeleton.py` through uv | The skeleton is laid down by hand |
| node | all | `OpenJS.NodeJS.LTS` | yes | JavaScript tools, npm packages | bun or deno where found; in `work`, `docx` and `pptx` are not offered |
| rg | all | `BurntSushi.ripgrep.MSVC` | no | Text search | `Select-String` |
| fd | all | `sharkdp.fd` | if VC++ | File search | `Get-ChildItem` |
| jq | all | `jqlang.jq` | no | JSON | `ConvertFrom-Json` |
| yq | all | `MikeFarah.yq` | no | YAML and TOML | Read the file as text |
| sed | all, only without Git for Windows | `mbuilov.sed` | no | Stream edits | `-replace` |
| gh | dev | `GitHub.cli` | may | GitHub issues, pull requests, releases | `git` and the website |
| pandoc | work | `JohnMacFarlane.Pandoc` | no | `docx` skill: reads Word documents | `docx` is not offered |
| pdftoppm | work | `oschwartz10612.Poppler` (a third-party build) | if VC++ | `docx`, `pptx` skills: page images | No visual check |
| LibreOffice | work | `TheDocumentFoundation.LibreOffice` | yes | `docx`, `pptx` skills; recalculation in `xlsx` | `docx` and `pptx` are not offered; `xlsx` does not recalculate |

ops, nest: no rows of their own yet.

**sed with Git for Windows.** Git keeps sed, awk, and grep in its `usr\bin`, off PATH by default. Record
that path and call them by it. Do not propose Git's option that puts them on PATH: it hides Windows'
own `find` and `sort`.

**Python.** `skeleton.py` runs through uv only with a Python already installed. `uv python install` needs
uv but not winget, so it is offered without winget too, as a line of its own. When uv was just installed,
it runs in a new terminal.

## Offer

1. List the missing tools whose Profiles match, with the columns Admin, For, and Without it. Leave out a
   tool the workstation section marks `declined`, unless the owner asks. With git missing too, offer sed
   only if git is turned down. In `work`, compare each with `security.md` first
   (`work.approved-software`): a tool it forbids is shown as not allowed and never put in a command; one
   it does not mention is the owner's to settle before picking it.
2. The owner picks item by item. An item left unanswered is not installed; only an explicit no is
   recorded as `declined`.
3. Give the owner the commands with only the picked IDs, for their own terminal. The agent never runs
   them: winget may be denied in a sandbox, and the administrator prompt and license terms are the
   owner's to accept. Add no flag that accepts them. Items whose Admin is not `no` go in a second command:

   ```powershell
   winget install --source winget --exact BurntSushi.ripgrep.MSVC jqlang.jq MikeFarah.yq
   # may ask for administrator rights
   winget install --source winget --exact Git.Git astral-sh.uv sharkdp.fd OpenJS.NodeJS.LTS
   ```

   If winget refuses several IDs, give one command per ID.
4. When the owner reports back, repeat the survey's check for each picked tool, and check sed in Git's
   folder if git was installed. The agent's process still has the old PATH, so put this line in the same
   command as each check, and as each later command that needs a new tool, until the agent is restarted:

   ```powershell
   $env:Path += ';' + [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
   ```

   A tool still not found: write the held survey, the picks, and the declines to
   `docs/tmp/<agent>-scratch/`, state the path, ask the owner to restart the agent, then check once more.
   After that it is recorded as missing, with what winget reported. A check the sandbox denies is recorded
   as `denied (sandbox)`, not as missing.

Record the result, not the pick: found tools with version and path, the others with their fallback, and
`declined YYYY-MM-DD` for what the owner turned down.

Where winget is absent or a policy blocks it, offer no winget item and record the fallbacks. A winget the
survey recorded as `denied (sandbox)` counts as available, since the owner runs it outside the sandbox.
