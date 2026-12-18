# Audit

Two inputs can be audited: a **tag list** (what resources carry, or folder names to be turned into
tags) and a **vocabulary** ([vocabulary.md](vocabulary.md)). The audit is read-only and reports
findings by rule ID; fixing them is a separate, approved change.

## Run the script

```sh
uv run --no-python-downloads scripts/tagname.py audit <tags-file> [--vocab vocab.jsonl [--roots roots.jsonl]] [--json]
```

- `<tags-file>`: one tag per line, or JSONL with one resource per line, `{"id": …, "tags": [...]}`.
  A tag containing `/` is read as a path: each segment is checked as a name, and the path is used
  for the homonym check.
- `--vocab`: the vocabulary JSONL; adds the vocabulary checks.
- `--roots`: the root map ([vocabulary.md](vocabulary.md) `vocab.roots`); needs `--vocab`.
- Output: counts and tag names per finding, never resource IDs or titles. Exit 0 always (it
  reports; it does not gate). `selftest` exits 0 when every built-in case passes.

| Finding | Rule | How it is detected |
|---|---|---|
| Variant group | `name.one-concept` | Names equal after removing case and separators |
| Plural suspect | `name.one-concept` | Names equal only after also dropping a trailing `s` (`app`/`apps`, but also `new`/`news`) |
| Known alias in use | `name.one-concept` | With `--vocab`: a tag matching an alias or a deprecated name, case and separators ignored |
| Spelling differs | `form.ascii-kebab` | With `--vocab`: a tag matching a name only after ignoring case and separators |
| Proposed name in use | `vocab.approval` | With `--vocab`: a `proposed` name already on resources |
| Namespace prefix | `name.no-dimension` | `prefix:value`, or a first path segment that is a dimension `id` (with `--vocab`) |
| Noise | `name.no-noise` | Ordering prefix (`00_`, `1 `, `01-`), `copy of`, a date, a trailing `(n)` |
| Multi-concept suspect | `name.atomic` | Two or more space-separated words, or joiners (` & `, ` + `, ` and `, `,`, `、`) |
| Format | `form.ascii-kebab` | Upper case, non-ASCII, spaces, `_`, `.`, other punctuation |
| Homonym suspect | `name.self-explaining` | One leaf name (case ignored) under two or more different parents |
| Alias collision | `vocab.entry` | A string that is both a name and an alias, or an alias of two names |
| Missing label | `form.label` | Active entry without `label` |
| Deprecated without successor | `vocab.lifecycle` | `deprecated` entry with no active `successor` |
| Unknown tag | `vocab.approval` | A tag in use that is neither a name nor an alias |
| Root map name not active | `vocab.roots` | With `--roots`: a root or member that is not an `active` name |
| Member is also a root | `vocab.roots` | With `--roots`: a member that has its own root line (more than two levels) |
| Root map duplicates | `vocab.roots` | With `--roots`: a root on two lines, or a member twice under one root |
| Root without members | `vocab.roots` | With `--roots`: a root line with an empty `members` |

Suspects need judgment: report them as candidates, not violations.

## Review by hand

The script cannot see meaning. After it, check a sample of names against:

- `name.no-relation`: names like `runs-on-x`, `about-x`, `for-x`;
- `name.proper-noun`: official spellings folded correctly;
- `name.version`, `name.state`: versions and states used as the owner intends;
- `dim.card`, `dim.checklist`: every dimension has a full card, and the coverage of each dimension
  over a sample of resources;
- `vocab.roots`: each root is the most abstract name of its group, and members sit under every
  root they belong to.

## Report format

```
tagname-design audit — <input>, <date>
Tags: <n> distinct (<m> from paths), names checked: <k>
<rule-id> <finding>: <count>
  <example names, at most 10>
...
Hand review: <rule-id>: <finding or "none seen">
```
