# Recommended skills

Read by procedures §Initialize Skills, at `init` only. Each row is offered
to the owner when the repo's profile matches and the survey passes its `Requires`; an installed
skill is recorded per `docs.skill-source`.

`Requires` tokens, checked against `docs/reference/workstation.md`: `os:windows`, `os:macos`,
`git`, `python`, `python:<pkg>`, `uv`, `node`, `bun`, `deno`, `rg`, `fd`, `jq`, `libreoffice`,
`office-com`, `outlook-classic`, `osascript`. A runtime token may carry a floor, e.g.
`python>=3.11`, `node>=18`. Space means all of; `|` means either side. `python:<pkg>` and
`libreoffice` are not surveyed yet: the agent checks them read-only when the owner picks the skill.

| Name | Profiles | Source (repo, path, pinned ref) | License | Requires | Why |
|---|---|---|---|---|---|
| `wens-dev-principles` | dev | superyngo/wensdev, `skills/wens-dev-principles`, `992422972151d39c2fc24c2d998bc97f9aed2f3b` | MIT (repo root `LICENSE`, copied beside it) | — | UI, CLI, debugging, performance, and multi-agent conventions (`dev.engineering`) |

Rows for a `work` profile, offered once that profile exists:

| Name | Profiles | Source (repo, path, pinned ref) | License | Requires | Why |
|---|---|---|---|---|---|
| `xlsx` | work | anthropics/skills, `skills/xlsx`, `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 | `python:openpyxl python:pandas` | Read and write spreadsheets; formula recalculation also needs LibreOffice |
| `pdf` | work | anthropics/skills, `skills/pdf`, `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 | `python:pypdf python:pdfplumber` | Read, fill, and merge PDFs |
| `docx` | work | anthropics/skills, `skills/docx`, `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 | `node python libreoffice` | Read and write Word documents; some steps also use pandoc and pdftoppm |
| `pptx` | work | anthropics/skills, `skills/pptx`, `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 | `node \| python:python-pptx` `libreoffice` | Read and write slide decks |

ops, nest: no rows yet.
