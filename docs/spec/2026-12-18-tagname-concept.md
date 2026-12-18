# Tag names: one vocabulary, dimensions as parallel prompts
Status: Approved (2026-12-18)
Summary: How to name tags (one name per concept, self-explaining, atomic, no dimension or relation in the name) and how dimensions guide tagging without entering a tag; D1–D14 approved by the owner on 2026-12-18; the `tagname-design` skill is built from them.

## Goal

A way to design the names of all tags in a personal vocabulary, for digital and physical
resources alike, that stays general enough for anyone's vocabulary. The resource carries only tags.
Dimensions (operating system, resource kind, …) are questions to ask while tagging, never part of a
tag. How tags are arranged into trees is left to the organizer (for example `taganize-design`);
this concept is about the names.

T39. Source: the owner's requests and answers of 2026-12-18 (the evaluation started in wenest
`incubator/faceted-tags/`). The owner's lesson from wenlinks: namespaced tags such as
`topic:sys/windows` cost more than they gave.

## Non-goals

- How tags form a hierarchy, views, queries, or storage (`taganize-design` and the app own those).
- The owner's actual dimensions and tag list. They evolve in wenlinks `docs/reference/taxonomy.md`
  under a later wenlinks plan.
- Migrating existing collections. The evidence below only reads them.
- An interface to `taganize-design`. The two skills stay independent and may be used together;
  each may only suggest the other.

## Terms

- **Tag**: a name attached to a resource. The only thing a resource carries.
- **Name**: the canonical spelling of a tag. **Alias**: another spelling that resolves to it.
- **Concept**: the one thing a name stands for.
- **Dimension**: a question asked while tagging ("what platform?", "what kind of thing?"), with
  example tags that answer it. Dimensions are parallel: none contains another, none appears in a tag.
- **Vocabulary**: the list of names, each with aliases, a description, the dimensions it answers,
  a status, and the date.
- **Atomic name**: names one concept (`windows`). **Multi-concept name**: names a combination
  (`windows-server`). (Not `taganize-design`'s "compound tag", which is a path `a/b/c`.)

## Evidence

Read on 2026-12-18 from the wenlinks Markdown snapshot (9,852 resources, 77 distinct tags, 602
distinct List segments, mostly Firefox and wenswiki folder names). Aggregates only.

| Finding | Count / example | Bears on |
|---|---|---|
| Spelling variants of one concept in folder names | 12 case or plural groups (`Windows`/`windows`, `Vmware`/`VMWare`, `App`/`apps`, `iOS`/`ios`); also `Win`/`Windows`, `Mac`/`MacOS` | D1, D7, D9 |
| One leaf name under two areas | `tools` in `topic:dev/tools` and `topic:software/tools` | D3 |
| Dimension carried in the tag | every wenlinks tag is namespaced (`src:`, `kind:`, `topic:`…); `windows` exists only as `topic:sys/windows` | D2 |
| Folder names joining several concepts | 147 segments with spaces or joiners (`筆記 團隊工作`, `薪資 勞動 職場`, `L2 Switching`) | D4 |
| State and workflow names as folders | `暫存`, `封存`, `99_done`, `99_已買`, `想去` | D10 |
| Ordering prefixes and copy artifacts | 79 segments with `00_`…`99_`; `Copy of …` | D11 |
| Language mix | 297 segments with CJK, 93 mixing CJK and Latin | D8 |

## Decisions

Owner, 2026-12-18: all fourteen approved as proposed, with the open choices settled as written in the last column. "Grade" is the rule grade the skill uses.

| # | Decision | Grade | Owner's choice |
|---|---|---|---|
| D1 | **One concept, one name.** Other spellings are aliases that resolve to the name, never second tags | MUST | — |
| D2 | **No dimension in a name.** `windows`, not `os:windows` or `os/windows`; a namespace prefix is a finding | MUST | — |
| D3 | **A name explains itself.** A homonym gets a qualified name for the rarer or newer sense (`go-lang`, `apple-fruit`), decided when the second sense first appears; a bare name stays the common sense | SHOULD | Only the rarer or newer sense is qualified |
| D4 | **Atomic by default.** Meaning comes from combining tags (`windows` + `server`); a multi-concept name only when the combination is a thing with its own identity (`windows-server` as a product) | SHOULD | — |
| D5 | **No relation in a name.** `windows` means "has to do with Windows"; about, runs on, installed on come from other tags on the same resource. Known limit: a tag set cannot pair facts (installed on A, wanted for B) | MUST | — |
| D6 | **Proper nouns keep their official spelling in the name's form** (brand, product, place), folded by D7 (`macos`, `proxmox-ve`) | SHOULD | — |
| D7 | **Form:** lowercase, words joined by `-`, ASCII letters and digits | SHOULD | ASCII names; the CJK label lives beside them (D8) |
| D8 | **Language:** English names, each with a display label in the owner's language (vocabulary data, never a second tag). A concept with no good English gets a descriptive English name and keeps the original in its label (`deed-tax` / `契稅`) | SHOULD | Both always: every name has an English name and a Chinese display label |
| D9 | **Number and abbreviations:** singular nouns (`app`, not `apps`); the full word is the name and the short one an alias (`kubernetes` ← `k8s`), unless the short form is the common name (`ai`, `dns`) | SHOULD | — |
| D10 | **State tags** (personal and time-bound: `installed`, `wishlist`, `archived`, `to-read`) are ordinary tags, written as adjectives or participles, and listed under a state dimension | SHOULD | — |
| D11 | **No ordering or provenance noise in names:** no `00_` prefixes, `Copy of`, dates, or folder roles; sort order belongs to the organizer | MUST | — |
| D12 | **Versions:** a version is its own tag only when it is a distinct thing to the owner (`windows-xp`); otherwise the base name | CONSIDER | — |
| D13 | **Dimensions are parallel prompts.** Each has a card: the question, applicable resource kinds (digital, physical), example tags. A tag may answer several; a resource need not answer every dimension. Dimensions feed a tagging checklist (people and LLM taggers) and a coverage check | MUST | — |
| D14 | **Vocabulary lifecycle:** a name is proposed, active, or deprecated; a deprecated name stays as an alias of its successor. A new dimension is added when tags cluster around a question none answers yet: it asks one question, its tags are comparable, it covers enough resources, and the owner would filter by it | SHOULD | Agents may propose a name or dimension; only the owner approves it |

## Skill shape (from the approved plan of 2026-12-18)

`skills/tagname-design/`, `guide audit`: `SKILL.md` router with doctrine and rule index;
references `naming.md` (`name.*`), `format.md` (`form.*`), `dimensions.md` (`dim.*`, a generic
starter set of dimensions including physical ones such as location and condition, as examples),
`vocabulary.md` (`vocab.*`), `audit.md`, `prior-art.md` (evidence: SKOS preferred and alternative
labels, faceted classification, folksonomy tag studies); `scripts/tagname.py audit` (stdlib)
flagging variants, dimension prefixes, alias collisions and homonym suspects. Related skills:
`taganize-design` as a suggestion only.

## Next steps

1. ~~Owner decides D1–D14~~ — approved 2026-12-18.
2. Plan and skill 1.0.0 (phase 2), then wrap-up (phase 3).
