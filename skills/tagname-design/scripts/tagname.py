#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""tagname-design audit: check tag names (and optionally a vocabulary) against the naming rules.

Standard library only. Reports findings by rule ID with counts and tag names, never resource IDs.

Commands:
  audit <tags-file> [--vocab vocab.jsonl [--roots roots.jsonl]] [--json]
      <tags-file>: one tag per line, or JSONL {"id": ..., "tags": [...]}. A tag with `/` is a path
      (`\\/` escapes a slash inside a segment); each segment is checked as a name.
      --roots: the root map, JSONL {"root": name, "members": [names]}; needs --vocab.
  selftest
      Run the built-in cases; exit 0 when all pass.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date

KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PREFIX = re.compile(r"^([A-Za-z][\w-]*):(.+)$")
NOISE = [
    ("ordering prefix", re.compile(r"^\d+[_ ]|^\d{2}[-.](?=\D)")),
    ("copy artifact", re.compile(r"\bcopy of\b", re.I)),
    ("date", re.compile(r"(?<!\d)(?:\d{4}[-/.]\d{1,2}[-/.]\d{1,2}|(?:19|20)\d{6})(?!\d)")),
    ("numbered duplicate", re.compile(r"\(\d+\)\s*$")),
]
JOINERS = re.compile(r"\s(?:&|\+|and)\s|[,、，／]")
MAX_EXAMPLES = 10


def split_path(tag: str) -> list[str]:
    """Split on unescaped `/`, unescaping `\\/` and `\\\\`."""
    segs, cur, i = [], [], 0
    while i < len(tag):
        c = tag[i]
        if c == "\\" and i + 1 < len(tag) and tag[i + 1] in "/\\":
            cur.append(tag[i + 1])
            i += 2
            continue
        if c == "/":
            segs.append("".join(cur).strip())
            cur = []
        else:
            cur.append(c)
        i += 1
    segs.append("".join(cur).strip())
    return [s for s in segs if s]


def fold(name: str) -> str:
    """Detection key (not the canonical fold of format.md): case and separators removed."""
    k = unicodedata.normalize("NFKC", name).casefold()
    return re.sub(r"[\s_\-.]+", "", k)


def unplural(key: str) -> str:
    """Strip a trailing plural `s`; groups found only this way are suspects."""
    return key[:-1] if len(key) > 3 and key.endswith("s") and not key.endswith("ss") else key


def read_tags(lines: list[str]) -> list[str]:
    tags: list[str] = []
    for no, line in enumerate(lines, 1):
        line = line.strip()
        if not line:
            continue
        if line.startswith("{"):
            try:
                got = json.loads(line).get("tags", [])
            except (json.JSONDecodeError, AttributeError) as e:
                raise SystemExit(f"tags file line {no}: not a JSON object ({e})")
            got = [got] if isinstance(got, str) else got
            tags.extend(t for t in got if isinstance(t, str))
        else:
            tags.append(line)
    return tags


def read_vocab(lines: list[str]) -> tuple[dict, dict]:
    names, dims = {}, {}
    for no, line in enumerate(lines, 1):
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
            if rec.get("type") == "dimension":
                dims[rec["id"].casefold()] = rec
            else:
                names[rec["name"]] = rec
        except (json.JSONDecodeError, AttributeError, KeyError) as e:
            raise SystemExit(f"vocabulary line {no}: needs a JSON object with `name` or `id` ({e})")
    return names, dims


def read_roots(lines: list[str]) -> list[tuple[str, list[str]]]:
    roots = []
    for no, line in enumerate(lines, 1):
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
            roots.append((rec["root"], list(rec.get("members", []))))
        except (json.JSONDecodeError, TypeError, KeyError) as e:
            raise SystemExit(f"root map line {no}: needs a JSON object with `root` and `members` ({e})")
    return roots


def audit(tags: list[str], vocab: tuple[dict, dict] | None = None,
          roots: list[tuple[str, list[str]]] | None = None) -> dict:
    """Return {rule_id: {finding: [examples...]}} plus counts."""
    f: dict[str, dict[str, set]] = defaultdict(lambda: defaultdict(set))
    names: set[str] = set()
    parents: dict[str, set] = defaultdict(set)
    vnames, vdims = vocab if vocab else ({}, {})
    from_paths = 0

    for raw in set(tags):
        tag = raw.strip()
        m = PREFIX.match(tag)
        if m and "/" not in m.group(1):
            f["name.no-dimension"]["namespace prefix"].add(m.group(1) + ":")
            tag = m.group(2)
        segs = split_path(tag)
        if len(segs) > 1:
            from_paths += 1
            if vdims and segs[0].casefold() in vdims:
                f["name.no-dimension"]["dimension as first segment"].add(segs[0])
            for parent, child in zip(segs, segs[1:]):
                parents[fold(child)].add((child, parent))
        names.update(segs)

    groups: dict[str, set] = defaultdict(set)
    for n in names:
        groups[fold(n)].add(n)
        for label, rx in NOISE:
            if rx.search(n):
                f["name.no-noise"][label].add(n)
        if JOINERS.search(n) or len(n.split()) >= 2:
            f["name.atomic"]["multi-concept suspect"].add(n)
        if not KEBAB.match(n):
            f["form.ascii-kebab"]["not lowercase ascii kebab"].add(n)
    plural: dict[str, set] = defaultdict(set)
    for key, g in groups.items():
        if len(g) > 1:
            f["name.one-concept"]["variant group"].add(" | ".join(sorted(g)))
        plural[unplural(key)].update(g)
    for key, g in plural.items():
        if len({fold(n) for n in g}) > 1:
            f["name.one-concept"]["plural suspect"].add(" | ".join(sorted(g)))
    for key, pairs in parents.items():
        ps = {p for _, p in pairs}
        if len({fold(p) for p in ps}) > 1:
            child = sorted({c for c, _ in pairs})[0]
            f["name.self-explaining"]["homonym suspect"].add(f"{child} <- {', '.join(sorted(ps))}")

    if vocab:
        alias_of: dict[str, set] = defaultdict(set)
        for n, rec in vnames.items():
            for a in rec.get("aliases", []):
                alias_of[a].add(n)
            st = rec.get("status")
            if st == "active" and not rec.get("label"):
                f["form.label"]["missing label"].add(n)
            if st == "deprecated":
                succ = vnames.get(rec.get("successor", ""))
                if not succ or succ.get("status") != "active":
                    f["vocab.lifecycle"]["deprecated without active successor"].add(n)
                alias_of[n].add(rec.get("successor", "?"))
        for a, owners in alias_of.items():
            if len(owners) > 1:
                f["vocab.entry"]["alias of several names"].add(f"{a} -> {', '.join(sorted(owners))}")
            if a in vnames and vnames[a].get("status") != "deprecated":
                f["vocab.entry"]["string is both name and alias"].add(a)
        by_name = {fold(n): n for n in vnames}
        by_alias = {fold(a): a for a in alias_of if a not in vnames}
        for n in names:
            k = fold(n)
            if k in by_name:
                rec = vnames[by_name[k]]
                if rec.get("status") == "deprecated":
                    f["name.one-concept"]["alias or deprecated name in use"].add(n)
                elif rec.get("status") == "proposed":
                    f["vocab.approval"]["proposed name in use"].add(n)
                if n != by_name[k]:
                    f["form.ascii-kebab"]["spelling differs from vocabulary name"].add(f"{n} -> {by_name[k]}")
            elif k in by_alias:
                f["name.one-concept"]["alias or deprecated name in use"].add(n)
            else:
                f["vocab.approval"]["tag not in vocabulary"].add(n)

    if vocab and roots is not None:
        seen: set[str] = set()
        root_names = {r for r, _ in roots}
        for r, members in roots:
            if r in seen:
                f["vocab.roots"]["root listed twice"].add(r)
            seen.add(r)
            if not members:
                f["vocab.roots"]["root without members"].add(r)
            for m in {m for m in members if members.count(m) > 1}:
                f["vocab.roots"]["member listed twice under one root"].add(f"{r}: {m}")
            for n in [r, *members]:
                if vnames.get(n, {}).get("status") != "active":
                    f["vocab.roots"]["not an active name"].add(n)
            for m in members:
                if m in root_names:
                    f["vocab.roots"]["member is also a root"].add(f"{r}: {m}")

    return {
        "tags": len(set(tags)),
        "names": len(names),
        "from_paths": from_paths,
        "findings": {r: {k: sorted(v) for k, v in d.items()} for r, d in sorted(f.items())},
    }


def render(rep: dict, src: str) -> str:
    out = [f"tagname-design audit — {src}, {date.today().isoformat()}",
           f"Tags: {rep['tags']} distinct ({rep['from_paths']} from paths), names checked: {rep['names']}"]
    for rule, d in rep["findings"].items():
        for finding, ex in d.items():
            out.append(f"{rule} {finding}: {len(ex)}")
            out.append("  " + "; ".join(ex[:MAX_EXAMPLES]) + (" …" if len(ex) > MAX_EXAMPLES else ""))
    out.append("Hand review: name.no-relation, name.proper-noun, name.version, name.state, dim.card, dim.checklist, vocab.roots")
    return "\n".join(out)


def selftest() -> int:
    vocab = read_vocab([
        json.dumps({"type": "dimension", "id": "Kind", "question": "q"}),
        json.dumps({"name": "macos", "aliases": ["mac", "osx"], "label": "macOS", "status": "active"}),
        json.dumps({"name": "ios", "aliases": ["mac"], "status": "active"}),
        json.dumps({"name": "windows", "aliases": ["win"], "label": "Windows", "status": "active"}),
        json.dumps({"name": "draft-one", "label": "d", "status": "proposed"}),
        json.dumps({"name": "old", "status": "deprecated", "successor": "gone"}),
    ])
    rep = audit([
        "Windows", "windows", "Win", "apps", "app", "news", "new", "area:garden/tools", "kitchen/Tools",
        "00_temp", "7-zip", "Copy of notes", "archive 2019-01-01", "notes & teams", "recipes travel",
        "c++", "kind/book", "mac", "unknown-one", "draft-one", "HTML\\/CSS", "kubernetes",
    ], vocab, read_roots([
        json.dumps({"root": "macos", "members": ["windows", "windows", "draft-one"]}),
        json.dumps({"root": "windows", "members": []}),
        json.dumps({"root": "macos", "members": ["ios"]}),
    ]))
    F = defaultdict(lambda: defaultdict(list), {k: defaultdict(list, v) for k, v in rep["findings"].items()})
    oc = F["name.one-concept"]
    cases = [
        ("variant case", "Windows | windows" in oc["variant group"]),
        ("plural suspect", "app | apps" in oc["plural suspect"]),
        ("plural not a variant", not any("news" in g for g in oc["variant group"])),
        ("prefix", "area:" in F["name.no-dimension"]["namespace prefix"]),
        ("dimension segment, any case", "kind" in F["name.no-dimension"]["dimension as first segment"]),
        ("homonym, any case", any(x.lower().startswith("tools <- ") for x in F["name.self-explaining"]["homonym suspect"])),
        ("ordering", "00_temp" in F["name.no-noise"]["ordering prefix"]),
        ("ordering not a name", "7-zip" not in F["name.no-noise"]["ordering prefix"]),
        ("copy", "Copy of notes" in F["name.no-noise"]["copy artifact"]),
        ("date", "archive 2019-01-01" in F["name.no-noise"]["date"]),
        ("joiner", "notes & teams" in F["name.atomic"]["multi-concept suspect"]),
        ("two words", "recipes travel" in F["name.atomic"]["multi-concept suspect"]),
        ("c++ is one concept", "c++" not in F["name.atomic"]["multi-concept suspect"]),
        ("format", "Windows" in F["form.ascii-kebab"]["not lowercase ascii kebab"]),
        ("kebab ok", "kubernetes" not in F["form.ascii-kebab"]["not lowercase ascii kebab"]),
        ("escaped slash", "HTML/CSS" in F["form.ascii-kebab"]["not lowercase ascii kebab"]),
        ("alias in use", "mac" in oc["alias or deprecated name in use"]),
        ("folded alias in use", "Win" in oc["alias or deprecated name in use"]),
        ("folded name", "Windows -> windows" in F["form.ascii-kebab"]["spelling differs from vocabulary name"]),
        ("folded name is known", "Windows" not in F["vocab.approval"]["tag not in vocabulary"]),
        ("proposed in use", "draft-one" in F["vocab.approval"]["proposed name in use"]),
        ("alias collision", any(x.startswith("mac -> ") for x in F["vocab.entry"]["alias of several names"])),
        ("missing label", "ios" in F["form.label"]["missing label"]),
        ("bad successor", "old" in F["vocab.lifecycle"]["deprecated without active successor"]),
        ("unknown", "unknown-one" in F["vocab.approval"]["tag not in vocabulary"]),
        ("root twice", "macos" in F["vocab.roots"]["root listed twice"]),
        ("root empty", "windows" in F["vocab.roots"]["root without members"]),
        ("member twice", "macos: windows" in F["vocab.roots"]["member listed twice under one root"]),
        ("member is root", "macos: windows" in F["vocab.roots"]["member is also a root"]),
        ("root member not active", "draft-one" in F["vocab.roots"]["not an active name"]),
        ("active root member ok", "ios" not in F["vocab.roots"]["not an active name"]),
    ]
    bad = [n for n, ok in cases if not ok]
    print(f"selftest: {len(cases) - len(bad)}/{len(cases)} passed" + (f"; failed: {', '.join(bad)}" if bad else ""))
    return 1 if bad else 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "selftest":
        return selftest()
    if argv[0] == "audit" and len(argv) >= 2:
        src = argv[1]
        with open(src, encoding="utf-8") as fh:
            tags = read_tags(fh.readlines())
        vocab = None
        if "--vocab" in argv:
            if argv.index("--vocab") + 1 >= len(argv):
                print("--vocab needs a file", file=sys.stderr)
                return 2
            with open(argv[argv.index("--vocab") + 1], encoding="utf-8") as fh:
                vocab = read_vocab(fh.readlines())
        roots = None
        if "--roots" in argv:
            i = argv.index("--roots") + 1
            if i >= len(argv) or vocab is None:
                print("--roots needs a file and --vocab", file=sys.stderr)
                return 2
            with open(argv[i], encoding="utf-8") as fh:
                roots = read_roots(fh.readlines())
        rep = audit(tags, vocab, roots)
        print(json.dumps(rep, ensure_ascii=False, indent=1) if "--json" in argv else render(rep, src))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
