# repo-guides: offer missing shell tools at `init`
Status: Approved
Summary: On Windows, turn the survey's missing tools into winget commands the owner runs, then write `workstation.md` from the checked result.

T75. Source: the owner's request of 2026-12-29. Plan:
[2026-12-29-repo-guides-5.9.0.md](../plan/2026-12-29-repo-guides-5.9.0.md).

## Goal

At `init`, mainly on Windows, the owner can install the general tools agents use in one go, with extra
tools per profile, and `workstation.md` describes the host after that install.

## Findings

**The four `work` skills** (anthropics/skills at `c82f95b`). Path, pinned ref, and license are right, and
upstream has not changed them since. `Requires` was incomplete against each skill's own dependency list:

| Skill | Missing from the row |
|---|---|
| `xlsx` | markitdown |
| `docx` | npm `docx`; pandoc, its main way to read, was only a note |
| `pptx` | npm `pptxgenjs` and python-pptx are both needed, not either; Pillow, defusedxml, lxml; pdftoppm for page images |
| `pdf` | Nothing for its main path |

The skills' scripts were not run on Windows.

**The survey** looked for git, uv, node, rg, fd, and jq, not for yq or sed, and no step offered an
install, though spec 2026-12-10 decision 29 allowed one per tool with approval.

**winget** (manifests in microsoft/winget-pkgs, 2026-12-29). rg, jq, yq, and pandoc install without
administrator rights. uv, fd, and Poppler depend on the Visual C++ runtime, which needs them where it is
missing. Node LTS and LibreOffice install for the whole machine only. Git for Windows ships sed, awk, and
grep but leaves them off PATH by default.

**Python.** Installing uv alone does not let `skeleton.py` run: `--no-python-downloads` needs a Python that
is already there.

## Owner's decisions, 2026-12-29

1. The owner runs the winget command in their own terminal.
2. fzf is not listed.
3. Windows only for now; macOS later.

## Design

See ADR [0025](../adr/0025-init-offers-missing-tools.md) and `skills/repo-guides/references/tools.md`.

- A declined tool is recorded with its date, so a later offer does not ask again.
- A missing Python or npm package is listed for approval when its runtime is there; it does not drop the
  skill, since the stricter `Requires` would otherwise hide `docx` and `pptx` on most hosts.
- pdftoppm stays out of `Requires`: without it those skills lose only the check of pages as images.
