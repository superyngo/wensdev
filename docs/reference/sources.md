# Sources

Outside sources whose content or method shaped a skill in this repo: skills, code, articles,
specifications. One row per source, added in the commit that adopts it.

- **Origin only.** Record the source itself, not the article or video that introduced it, unless
  that article is what the skill took from.
- **Adopted only.** No row for a source that was evaluated and not used, or for a general
  development tool that left no mark on a skill.
- **Use, not lessons.** `Used for` says what the source served. Experience and decisions go to
  [skill-notes.md](skill-notes.md) or an ADR.

| Relation | Means |
|---|---|
| Adapted | Text, code or structure was carried over and changed |
| Reference | Read for facts, patterns or vocabulary |
| Tool | A skill that was run on this repo's skills or documents |
| Followed | A format or specification the repo conforms to |

## Index

`Version` is the upstream commit or edition where it is known; `Date` is when it was read or used.
Licenses were checked 2026-12-26.

| Source | Type | Relation | Used for | Version | Date | License |
|---|---|---|---|---|---|---|
| [`waterblower/opencut`](https://github.com/waterblower/opencut/tree/b6739f30f0/.agents/skills/ui-design), `.agents/skills/ui-design` and `design/system/` | Skill, code | Reference | `ui-design`: ideas for the design-first workflow and the static design system. Text and code were adapted until 1.2.1 and rewritten independently in 1.3.0. Not a fork of `OpenCut-app/OpenCut` | `b6739f30f0` | 2026-11-03 | None found in the repo. The owner reports that the author publicly allows sharing and fair use in a YouTube video (2026-12-26; link not recorded, not checked) |
| [`anthropics/skills`](https://github.com/anthropics/skills/tree/main/skills/claude-api), `claude-api` (prompt audit) | Skill | Tool | Prompt audit of all skills (T48, T49) | Not recorded | 2026-12-23 | Apache-2.0 |
| [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs), `grill-with-docs` (runs `grilling` and `domain-modeling`) | Skill | Tool | Spec of the `repo-guides` work profile | Not recorded | 2026-12-10 | MIT |
| [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents), `writing-for-agents` | Skill | Tool | Writing and editing skills | Not recorded | From 2026-11-12 | MIT |
| [`herdrdev/herdr`](https://github.com/herdrdev/herdr) | Code | Reference | `tui-components`: patterns, listed in its `references/ecosystem.md` | Not recorded | 2026-10-12 | Apache-2.0 |
| [HyC Wiki, "UIUX – UI style terminology"](https://hyc.eshachem.com/program/uiux-ui%E6%A8%A3%E5%BC%8F%E5%B0%88%E6%9C%89%E5%90%8D%E8%A9%9E/) (404 on 2026-12-26) | Article | Reference | `tui-components`: vocabulary list in its `references/catalog.md` | Not recorded | 2026-10-12 | Unknown |
| [Agent Skills specification](https://agentskills.io/specification) | Specification | Followed | Layout and frontmatter of every skill | Not recorded | 2026-12-09 | Docs CC-BY-4.0, code Apache-2.0 |

## Kept elsewhere

Wen's own public repos behind each skill are in the README,
[Projects behind the skills](../../README.md#projects-behind-the-skills).

These lists stay with the skill that uses them, and are not repeated above:

- `taganize-design`: [prior-art.md](../../skills/taganize-design/references/prior-art.md)
- `tagname-design`: [prior-art.md](../../skills/tagname-design/references/prior-art.md)
- `tui-components`, crates: [ecosystem.md](../../skills/tui-components/references/ecosystem.md)
- `repo-guides`, skills it recommends: [skills.md](../../skills/repo-guides/references/skills.md)

Links that back a single fact, such as store or API documentation, stay beside that fact.
