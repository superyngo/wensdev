# Plan: tagname-design skill 1.0.0 (T39)

Status: Shipped (2026-12-18)
Summary: `tagname-design` 1.0.0 shipped with `guide` and `audit`: 18 rule IDs, six references
including an evidence reference, and a stdlib audit script whose run on the wenlinks tag and folder
names reproduces the spec's evidence; registered in README, CONTEXT and the plugin description.

Backlog row: T39. Source: [tag-name concept spec](../spec/2026-12-18-tagname-concept.md),
Approved with D1–D14. Owner decisions 2026-12-18:

- The name is `tagname-design`; capabilities `guide audit`.
- It stays independent of `taganize-design`: no interface; it names `taganize-design` only as a
  suggestion under Related skills. `taganize-design` gets no reverse pointer in this plan.
- A stdlib audit script and a `prior-art.md` evidence reference ship with it.
- Spec first (done); the owner's actual vocabulary is out of scope (a later wenlinks plan).

## Why

The concept is approved but lives in a repo-level spec. A skill makes it travel
([ADR 0001](../adr/0001-skills-carry-their-own-docs-payload.md)): an agent coining, reviewing or
auditing tag names reaches the same rules without this repo's history.

## Rule IDs

Fixed in task 1, each at its decision's grade.

| ID | Grade | From |
|---|---|---|
| `name.one-concept` | MUST | D1 |
| `name.no-dimension` | MUST | D2 |
| `name.self-explaining` | SHOULD | D3 (qualify only the rarer or newer sense) |
| `name.atomic` | SHOULD | D4 |
| `name.no-relation` | MUST | D5 |
| `name.proper-noun` | SHOULD | D6 |
| `name.no-noise` | MUST | D11 |
| `name.version` | CONSIDER | D12 |
| `name.state` | SHOULD | D10 |
| `form.ascii-kebab` | SHOULD | D7 |
| `form.label` | SHOULD | D8 (English name and owner-language label, always both) |
| `form.singular-full` | SHOULD | D9 |
| `dim.parallel` | MUST | D13 (prompts, never in a name; a tag may answer several) |
| `dim.card` | MUST | D13 (question, resource kinds, example tags) |
| `dim.checklist` | MUST | D13 (tagging checklist and coverage check) |
| `vocab.entry` | SHOULD | D14 (name, aliases, label, description, dimensions, status, date) |
| `vocab.lifecycle` | SHOULD | D14 (proposed, active, deprecated → alias; dimension growth test) |
| `vocab.approval` | SHOULD | D14 (agents propose; the owner approves) |

## Scope

In, in this order, one commit each:

1. **The skill** at `skills/tagname-design/`, version 1.0.0.
   - `SKILL.md` router: frontmatter (`allowed-tools: Read, Grep, Glob, Bash`, description draft
     below), `## Capabilities` (`guide`, `audit`), doctrine, the rule index above, how to use,
     Related skills (`taganize-design`, suggestion only).
   - `references/`, one home per fact, no collection-specific data:

     | File | Holds |
     |---|---|
     | `naming.md` | `name.*` with examples and counter-examples, including the known limit of D5 |
     | `format.md` | `form.*`: case, separator, ASCII, labels, singular, abbreviations |
     | `dimensions.md` | `dim.*`: dimension cards, checklist and coverage use, a generic starter set (digital and physical, e.g. kind, platform, location, condition, state) given as examples |
     | `vocabulary.md` | `vocab.*`: the entry format (JSONL, one entry per line, read by the script), lifecycle, coin / rename / merge / deprecate procedures, agent proposals |
     | `audit.md` | Audit of a tag list (run the script, read the report) and of a vocabulary; report format with rule IDs |
     | `prior-art.md` | Evidence reference (skill-anatomy §Evidence references): SKOS preferred and alternative labels, controlled-vocabulary standards, faceted classification, folksonomy tag studies; every claim linked to a primary source |

   - `scripts/tagname.py`, stdlib only, PEP 723 header, `uv run --no-python-downloads`:
     - `audit <tags-file> [--vocab vocab.jsonl]`: tags file is one tag per line, or JSONL
       `{"id": …, "tags": [...]}`. Reports, by rule ID: variant groups (case, separator, plural,
       known abbreviation) `name.one-concept`; namespace or dimension prefixes `name.no-dimension`;
       ordering prefixes, `Copy of`, dates `name.no-noise`; joiners and multi-word lists
       `name.atomic` (suspects); non-ASCII, upper case, spaces `form.ascii-kebab`; same leaf under
       different parents in path-shaped input `name.self-explaining` (suspects). With `--vocab`:
       alias equal to another name or claimed twice, missing label, deprecated entry without a
       successor, tag in use but not in the vocabulary. Aggregate counts and tag names only, no
       resource titles.
     - `selftest`: hand-written cases per check; exit 0 means pass.
   - `CHANGELOG.md` with `## [1.0.0] - <date>`.
2. **Registration.** Root `README.md` skill list, `CONTEXT.md` skills table,
   `.claude-plugin/plugin.json` description, root `CHANGELOG.md`.
3. **Close.** Spec and this plan `Status: Shipped (<date>)` with outcome summaries, both READMEs
   move them to Landed, T39 to Done. In wenest: `incubator/faceted-tags/` to the OS trash, its
   index line removed, a CHANGELOG line. Push only on the owner's word.

Out: the owner's dimensions and tags; changes to wenlinks, wenmarks or `taganize-design`;
committing the scratch export or its output; bookmark titles or URLs anywhere in the skill.

## Description draft

> Design model for naming tags: one name per concept with aliases, self-explaining names for
> homonyms, atomic names, format and labels, and dimensions as parallel tagging prompts that never
> enter a tag name. Use when coining, renaming, merging or reviewing tag names, building a tagging
> checklist or vocabulary, or auditing a tag list for synonyms, variants and collisions.

About 420 characters. Resident description budget goes from 4,376 to about 4,800.

## Checks

| Step | Check |
|---|---|
| 1 | `scripts/check_structure.py` OK: frontmatter, Capabilities table, changelog head 1.0.0, links stay inside the skill, evidence line dated |
| 1 | `tagname.py selftest` exits 0 |
| 1 | **Real artifact:** export the wenlinks snapshot's tags and List segments to the gitignored scratch folder and run `audit`; it must find the spec's evidence (the 12 case/plural groups, `Win`/`Windows` only if listed as an abbreviation, `tools` under two parents, namespace prefixes on every tag, the 79 ordering prefixes). Nothing from this step is committed |
| 1 | **Fresh-context dry run:** a subagent reading only the skill names three sample resources (one physical) and reviews a sample tag list, citing rule IDs correctly |
| 1 | A reviewer agent reviews the skill diff before commit |
| 2, 3 | `check_structure.py` OK; `git status` shows only others' work |

## Acceptance

- `tagname-design` 1.0.0 ships with `guide` and `audit`; `selftest` passes and the audit on the
  real export reproduces the spec's evidence.
- It is registered; the spec and this plan are Shipped; T39 is Done; the wenest incubator entry
  has graduated.
