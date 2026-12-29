# Recommended skills

Read by procedures §Initialize Skills, at `init` only. Each row is offered
to the owner when the repo's profile matches and the survey passes its `Requires`; an installed
skill is recorded per `docs.skill-source`.

`Requires` tokens, checked against the host's survey (`docs.workstation`): `os:windows`, `os:macos`,
`git`, `python`, `python:<pkg>`, `uv`, `node`, `npm:<pkg>`, `bun`, `deno`, `rg`, `fd`, `jq`, `pandoc`,
`pdftoppm`, `libreoffice`, `office-com`, `outlook-classic`, `osascript`. A runtime token may carry a floor, e.g.
`python>=3.11`, `node>=18`. Space means all of; `|` means either side. `python:<pkg>` and
`npm:<pkg>` are not surveyed, nor are `pandoc`, `pdftoppm`, and `libreoffice` on macOS: the agent
checks them read-only when the owner picks the skill. A missing package does not drop the row when its
runtime (`python`, one uv manages included, or `node`) is there: list it, and it is installed only on the owner's approval,
as the skill is.

| Name | Profiles | Source (repo, path, pinned ref) | License | Requires | Why |
|---|---|---|---|---|---|
| `wens-dev-principles` | dev | superyngo/wensdev, `skills/wens-dev-principles`, `644e5af0f8626a76cd7fa70d412d0a090cbb22cb` | MIT (repo root `LICENSE`, copied beside it) | — | UI, CLI, debugging, performance, multi-agent, and sync conventions (`dev.engineering`) |

Rows for the `work` profile:

| Name | Profiles | Source (repo, path, pinned ref) | License | Requires | Why |
|---|---|---|---|---|---|
| `xlsx` | work | anthropics/skills, `skills/xlsx`, `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 | `python:openpyxl python:pandas python:markitdown` | Read and write spreadsheets; formula recalculation also needs LibreOffice |
| `pdf` | work | anthropics/skills, `skills/pdf`, `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 | `python:pypdf python:pdfplumber` | Read, fill, and merge PDFs |
| `docx` | work | anthropics/skills, `skills/docx`, `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 | `node npm:docx python pandoc libreoffice` | Read and write Word documents; checking pages as images also needs pdftoppm |
| `pptx` | work | anthropics/skills, `skills/pptx`, `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 | `node npm:pptxgenjs python:python-pptx python:Pillow python:defusedxml python:lxml libreoffice` | Read and write slide decks; checking slides as images also needs pdftoppm |

ops, nest: no rows yet.
