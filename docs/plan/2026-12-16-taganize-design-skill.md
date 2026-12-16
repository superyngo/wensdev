# Plan: taganize-design skill 1.0.0 (T36)

Status: Shipped (2026-12-16)
Summary: `taganize-design` 1.0.0 shipped with `guide` and `audit`: 31 rule IDs, references for the
design and the agent interface, and a stdlib reference core that checks the design and audits a
JSONL export, reproducing the spec's PoC numbers; three skills point to it.

Backlog row: T36. Source: [tag-pool concept spec](../spec/2026-12-16-tag-pool-concept.md),
Approved with D1–D12. Owner decisions 2026-12-16:

- The name is `taganize-design`.
- Scope is the design model plus the agent layer, written as the interface an implementation
  offers to agents. A protocol for agents tagging inside third-party tools is out of scope.
- Capabilities are `guide audit`.
- A data-free reference script ships with the skill.
- `ui-design`, `tui-components` and `wens-dev-principles` each get a pointer to the new skill.

## Why

The concept is approved and checked against 9,863 real bookmarks, but it lives in a repo-level
spec. A skill makes it travel ([ADR 0001](../adr/0001-skills-carry-their-own-docs-payload.md)).
An agent that builds or reviews a tag-based organizer then reaches the same model, rules and
checks, without this repo's history.

## Scope

In, in this order, one commit each:

1. **The skill** at `skills/taganize-design/`, version 1.0.0.
   - `SKILL.md` is a router.
     - Frontmatter: `name`, `description` (≤550 chars, draft below), `allowed-tools: Read, Grep,
       Glob, Bash` (Bash runs the script), `metadata.version: "1.0.0"` and
       `metadata.capabilities: "guide audit"`.
     - Body: `## Capabilities` table, a short doctrine (one pool, path tags, derived views), the
       rule index, and pointers to the references.
   - **Rule IDs.** Each spec decision becomes a stable rule ID with a grade (MUST / SHOULD /
     CONSIDER), so audits can cite it. For example, `tag.ancestors-implied` (D1, MUST) and
     `tag.facet-root-unique` (D4, SHOULD). All IDs are fixed in task 1 and listed in the
     `SKILL.md` rule index.
   - `references/`, one home per fact, ported from the spec with every data-specific number
     dropped:

     | File | Holds |
     |---|---|
     | `model.md` | Terms, the pool, path tags, delimiter escaping, the trie, direct and subtree members, the untagged inbox, tag descriptions and aliases |
     | `views.md` | Tree view (leaf-only placement, distinct roll-up counts), flat view, filtered tree, pivot, facets, saved query, crosstab, timeline, health |
     | `query.md` | Query terms (include, exclude, OR, rooted `a/b`, fragment `*/x/y`), case folding with an optional case-sensitive switch, disambiguation by exclusion |
     | `operations.md` | Move, copy, delete-source option, rename, reparent with same-name merge, merge, delete resource, empty tags and their optional clean-up, and the invariant each one keeps |
     | `performance.md` | Node IDs, interned segments, member bitmaps, subtree caches, hashing; the cost of each operation; the measured scale in aggregate (about 10k and 100k resources) |
     | `agent-layer.md` | What an implementation exposes to agents: list children with counts, query to IDs, one tag operation per call, health read; path strings as the exchange format; tag descriptions as the taxonomy |
     | `audit.md` | The audit procedure for an implementation (rule by rule) and for a tag export (run the script, read the health report), and the report format with rule IDs |

   - `scripts/taganize.py` is a stdlib-only reference core with a PEP 723 header, run with
     `uv run --no-python-downloads`. It is a cleaned port of the proof of concept and contains no
     data.
     - `selftest`: generates a synthetic pool, then checks queries and every operation against a
       brute-force reference. Exit code 0 means pass.
     - `audit <file.jsonl>`: reads one resource per line, `{"id": …, "tags": ["a/b/c", …]}`, with
       `\/` escaping a delimiter inside a segment. It prints an aggregate health report (counts,
       rule findings with IDs) and never prints resource titles.
   - `CHANGELOG.md` with `## [1.0.0] - <date>`.
   - Registration:
     - Root `README.md` skill list and `CONTEXT.md` skills table get a row.
     - `.claude-plugin/plugin.json` description names the skill.
     - Root `CHANGELOG.md` entry.
2. **Pointers from three skills**, each a PATCH bump with its own skill `CHANGELOG.md` line
   ([ADR 0009](../adr/0009-skills-carry-a-version-and-capabilities.md)):
   - `ui-design` 1.1.0 → 1.1.1: one line where tree or tag views come up, pointing to
     `taganize-design` for the data model behind them.
   - `tui-components` 1.4.0 → 1.4.1: one line at the toggle tree spec or the catalog.
   - `wens-dev-principles` 2.0.2 → 2.0.3: one line in its reference list.
   - Root `CHANGELOG.md` entry.
3. **Close.**
   - The spec gets `Status: Shipped (<date>)` and its Summary is rewritten to the outcome.
   - This plan gets the same treatment; it moves to Landed in `docs/plan/README.md`, and
     `docs/spec/README.md` moves the spec to Landed.
   - T36 moves to Done.
   - Push only on the owner's word.

Out: a protocol for agents tagging inside third-party tools (Karakeep and the like); any app
code; committing the proof-of-concept script, its data or its output (D10); bookmark titles,
URLs or list names anywhere in the skill.

## Description draft

> Design model for organizers that keep every resource in one pool, classified only by
> hierarchical path tags (`a/b/c`): implied ancestors, tree and flat views, keyword filters with
> exclusion, pivot/facet/health views, move/copy/rename semantics, bitmap and subtree-cache
> performance, and the interface agents use. Use when designing or reviewing a bookmark, note,
> file or media organizer that replaces folders with tags, or auditing an existing tag set.

About 450 characters. Resident description budget goes from 3,875 to about 4,325.

## Checks

| Step | Check |
|---|---|
| 1 | `uv run --no-python-downloads scripts/check_structure.py` → OK: frontmatter, Capabilities table matches metadata, changelog head 1.0.0, links resolve |
| 1 | `selftest` exits 0, with 0 mismatches over queries and every operation against brute force |
| 1 | **Real artifact:** convert the wenlinks snapshot to JSONL inside the gitignored scratch folder and run `audit` on it. The aggregate counts must match the spec's PoC table (resources, nodes, segments, rule-4 violations, identical-member groups). Nothing from this step is committed |
| 1 | **Privacy:** the PoC name-match script, run over `skills/taganize-design/`, finds no bookmark title, URL or list name beyond generic words |
| 1 | **Fresh-context dry run:** a subagent that reads only the skill answers probe tasks (design a note organizer; audit a sample tag export; classify a resource tagged both `a` and `a/b`). It must apply the rule IDs correctly |
| 1 | A reviewer agent reviews the skill diff before commit |
| 2 | `check_structure.py` OK; each of the three skill changelogs heads its new PATCH version |
| 3 | `check_structure.py` OK; `git status` clean after the close commit |

## Acceptance

- `taganize-design` 1.0.0 ships with `guide` and `audit`, a reference core whose `selftest`
  passes, and an `audit` run on the real bookmark export that reproduces the spec's PoC numbers.
- The three pointer skills name it.
- The spec and this plan are Shipped, and T36 is Done.
