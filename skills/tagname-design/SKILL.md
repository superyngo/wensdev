---
name: tagname-design
description: "Design model for naming tags: one name per concept with aliases, self-explaining names for homonyms, atomic names, format and labels, and dimensions as parallel tagging prompts that never enter a tag name. Use when coining, renaming, merging or reviewing tag names, building a tagging checklist or vocabulary, or auditing a tag list for synonyms, variants and collisions."
allowed-tools: Read, Grep, Glob, Bash
metadata:
  version: "1.1.0"
  capabilities: "guide audit"
---

# tagname-design

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `guide` | Coining, renaming, merging or reviewing tag names; designing dimensions or a vocabulary | §Doctrine, §Rules, [references/](references/) |
| `audit` | `/tagname-design audit`: check a tag list, or a vocabulary, with `scripts/tagname.py audit` | [references/audit.md](references/audit.md) |

## Doctrine

- **Only tags.** A resource, digital or physical, carries tags and nothing else. A tag is a bare
  name: `windows`, never `os:windows`.
- **Dimensions are parallel prompts.** A dimension is a question asked while tagging ("what kind
  of thing?", "what platform?"). Dimensions sit side by side, contain nothing, and never appear in
  a tag. One tag may answer several of them.
- **One concept, one name.** Every other spelling is an alias that resolves to the name.
- **A name explains itself.** When a second sense of a name appears, the rarer or newer sense gets
  the qualified name; the common sense keeps the bare one.
- **Atomic by default.** Meaning comes from combining tags on a resource. Relations (about, runs on,
  installed on) stay out of names.
- **The vocabulary is the source of truth.** Each name has aliases, a label in the owner's
  language, a description where needed, the dimensions it answers, a status and a date. Agents propose; the
  owner approves.

How tags are arranged into trees, views and queries is the organizer's business, not this skill's.
The vocabulary stays flat; an optional root map beside it tells the organizer which names gather
under the most abstract ones (`vocab.roots`).

## Rules

Grades: MUST (without it, it is not this model), SHOULD (deviate only with a recorded reason),
CONSIDER (optional; when used, do it this way). Audit reports cite these IDs.

| ID | Grade | Rule | Reference |
|---|---|---|---|
| `name.one-concept` | MUST | One concept has one name; other spellings are aliases, never second tags | [naming](references/naming.md) |
| `name.no-dimension` | MUST | A name carries no dimension or namespace (`windows`, not `os:windows` or `os/windows`) | [naming](references/naming.md) |
| `name.self-explaining` | SHOULD | A homonym's rarer or newer sense gets a qualified name (`go-lang`); the common sense stays bare | [naming](references/naming.md) |
| `name.atomic` | SHOULD | Names are atomic; a multi-concept name only when the combination has its own identity | [naming](references/naming.md) |
| `name.no-relation` | MUST | A name states a concept, never a relation (`windows`, not `runs-on-windows`) | [naming](references/naming.md) |
| `name.proper-noun` | SHOULD | Brands, products and places keep their official spelling, folded by `form.ascii-kebab` | [naming](references/naming.md) |
| `name.no-noise` | MUST | No ordering prefixes, `Copy of`, dates, or folder roles in a name | [naming](references/naming.md) |
| `name.version` | CONSIDER | A version is its own name only when it is a distinct thing to the owner | [naming](references/naming.md) |
| `name.state` | SHOULD | Personal, time-bound states are ordinary tags in adjective or participle form | [naming](references/naming.md) |
| `form.ascii-kebab` | SHOULD | Lowercase ASCII letters and digits, words joined by `-` | [format](references/format.md) |
| `form.label` | SHOULD | Names are English; every name also has a display label in the owner's language, which is vocabulary data, never a tag | [format](references/format.md) |
| `form.singular-full` | SHOULD | Singular nouns; the full word is the name and the short form an alias, unless the short form is the common name | [format](references/format.md) |
| `dim.parallel` | MUST | Dimensions are parallel questions; they never enter a name, and one tag may answer several | [dimensions](references/dimensions.md) |
| `dim.card` | MUST | Each dimension has a card: its question, the resource kinds it applies to, example tags | [dimensions](references/dimensions.md) |
| `dim.checklist` | MUST | Dimensions drive a tagging checklist and a coverage check; a resource need not answer every one | [dimensions](references/dimensions.md) |
| `vocab.entry` | SHOULD | A vocabulary entry holds name, aliases, label, description, dimensions, status, date | [vocabulary](references/vocabulary.md) |
| `vocab.lifecycle` | SHOULD | Names are proposed, active or deprecated; a deprecated name becomes an alias of its successor | [vocabulary](references/vocabulary.md) |
| `vocab.approval` | SHOULD | Agents propose names and dimensions; only the owner approves them | [vocabulary](references/vocabulary.md) |
| `vocab.roots` | CONSIDER | A root map beside the flat vocabulary lists root names and their members: active names, many to many, two levels, a hint for the organizer | [vocabulary](references/vocabulary.md) |

## How to use

- **Naming one tag:** check the vocabulary for the concept and its aliases first; then apply
  [naming](references/naming.md) and [format](references/format.md). A new name is a proposal
  ([vocabulary](references/vocabulary.md) §Proposals).
- **Tagging a resource:** walk the dimension cards as a checklist
  ([dimensions](references/dimensions.md)) and pick existing names.
- **Designing a vocabulary or dimensions:** read all references; [prior-art](references/prior-art.md)
  holds the evidence behind the rules.
- **Auditing:** follow [audit](references/audit.md). The script is standard library only:
  `uv run --no-python-downloads scripts/tagname.py audit <tags-file> [--vocab vocab.jsonl [--roots roots.jsonl]]`;
  `selftest` checks the script itself.

Out of scope: tag hierarchy, views, queries and storage; any particular owner's vocabulary.

## Related skills

- `taganize-design` (suggestion): an organizer that arranges tags into trees and views. The two
  skills are independent and can be used together; a root map (`vocab.roots`) can seed its paths.
