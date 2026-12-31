# Vocabulary

The vocabulary is the one list of names, aliases, labels and dimensions. Tag strings on resources
are checked against it.

## `vocab.entry` (SHOULD)

One JSON object per line (JSONL), so diffs stay line-sized and `scripts/tagname.py` can read it.
Two record types:

```json
{"type": "name", "name": "macos", "aliases": ["mac", "osx"], "label": "macOS", "description": "Apple's desktop operating system", "dimensions": ["platform", "subject"], "status": "active", "date": "2026-12-18"}
{"type": "name", "name": "osx-tips", "status": "deprecated", "successor": "macos", "date": "2026-12-18"}
{"type": "dimension", "id": "platform", "question": "What does it run on or fit?", "label": "平台", "applies-to": ["digital", "physical"], "examples": ["windows", "macos"]}
```

| Field | Required | Holds |
|---|---|---|
| `name` | yes | The canonical name ([format.md](format.md)) |
| `aliases` | no | Other spellings that resolve to `name` |
| `label` | yes when active | Display label in the owner's language (`form.label`) |
| `description` | yes when the name is short, ambiguous or qualified | What the concept is, and what it is not |
| `dimensions` | no | Card `id`s this name answers |
| `status` | yes | `proposed`, `active` or `deprecated` |
| `successor` | when deprecated | The active name it now resolves to |
| `date` | yes | When the entry last changed status |
| `proposed-by`, `reason` | when proposed | Who proposed it and why (`vocab.approval`) |

A name and an alias are one namespace: no string is both a name and an alias, or an alias of two
names. A deprecated name keeps its place in that namespace (it resolves through `successor`), so
it is not repeated in the successor's `aliases` and is not coined again for another concept.

## `vocab.lifecycle` (SHOULD)

| Status | Means | Taggers |
|---|---|---|
| `proposed` | Waiting for the owner | Not applied to resources yet |
| `active` | Approved | Applied |
| `deprecated` | Replaced | Resolves to `successor`; existing tags are rewritten to it |

Operations on the vocabulary, each one entry change plus the re-tagging it implies:

- **Coin:** add a `proposed` entry; on approval it becomes `active`.
- **Rename:** the new name becomes `active`; the old one becomes `deprecated` with `successor`, so
  it keeps working as an alias.
- **Merge:** the loser becomes `deprecated` with the winner as `successor`; its aliases move to the
  winner.
- **Split** (a homonym, [naming.md](naming.md) `name.self-explaining`): coin the qualified name,
  re-tag the members of the rarer sense, describe both.

### New dimensions

A new dimension is proposed when several names answer a question no card asks. Before proposing,
check that it:

- asks one question;
- has names comparable with each other (answers to the same question);
- would apply to a fair share of resources of the kinds it names;
- is a question the owner would filter by.

## `vocab.roots` (CONSIDER)

The vocabulary itself is flat: no entry points to a broader or narrower name. When an organizer
needs to know which names gather under a broad one, the owner may keep a **root map** beside the
vocabulary, in a separate JSONL file:

```json
{"root": "programming", "members": ["database", "devops", "python", "web-development"]}
{"root": "cloud", "members": ["aws", "devops", "google-cloud"]}
```

- A **root** is the most abstract name of a group, and an ordinary active name: it is attached to
  resources like any other. The root list is the set of `root` values; entries carry no root flag.
- Every root and member is an `active` name in the vocabulary.
- One line per root; a member appears once per root.
- Many to many: a member may sit under several roots (`devops` above).
- Two levels only: a member is never itself a root. Deeper structure is the organizer's.
- Not every name needs a root. Roots usually answer the `subject` dimension, but any name may be one.
- The map is a hint for the organizer, never part of a name. An organizer with path tags
  (`taganize-design`) can seed `/root/member` paths from it, and a name without a root suits a plain
  tag there; a store without tag hierarchy may
  attach the root next to the member.
- Changes follow `vocab.approval`: agents propose, the owner approves.

## `vocab.approval` (SHOULD)

Agents propose; the owner approves. An agent that needs a name not in the vocabulary:

1. Searches names, aliases and labels, folded ([format.md](format.md)), for the concept.
2. If nothing fits, adds a `proposed` entry with `proposed-by` and `reason`, and uses no new tag on
   resources until it is approved.
3. Reports its proposals to the owner in one list: name, label, dimensions, reason, and the
   resources waiting on it.

The same holds for dimensions. The owner may batch-approve, edit or reject; a rejected entry is
removed or kept as an alias of an existing name. A rename, merge or split an agent wants is
proposed the same way: it writes the changed entries with `status: proposed` (and `successor`
where it applies) and re-tags nothing until the owner approves.
