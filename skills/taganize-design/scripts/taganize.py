#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""taganize-design reference core: one pool of resources classified only by tags: plain
tags (`repo`) and path tags (`/lang/rust`), which alone have a place in the tree.

An executable check of the design in references/, not code to ship: `selftest` shows the rules
hold together, and its hand-written cases and `Pool.verify` are a yardstick for any
implementation. Standard library only. Member sets are Python ints used as bitmaps (bit i =
resource i); a real implementation would use roaring bitmaps.

Commands:
  selftest [--n N] [--seed S]
      Builds a synthetic pool (homonyms, case variants, escaped delimiters, plain tags, untagged resources),
      checks every query against a brute-force scan and every operation against a full
      recomputation, in both case modes. Exit 0 = pass, 1 = fail.
  audit FILE.jsonl [--case-sensitive] [--min-members N] [--max-depth N] [--examples N] [--json]
      Reads one resource per line: {"id": "...", "tags": ["/a/b/c", "repo", ...], "key": "..."}.
      `key` is optional (a normalized URL or content hash, for duplicate identities). A leading
      `/` makes a path tag. Inside a tag, `\\/` is a literal slash and `\\\\` a literal backslash.
      An export from 3.x needs a `/` before every tag first (references/migrations/v3-to-v4.md). Prints the
      health report with rule IDs (references/audit.md). Examples are tags or resource
      IDs; keys, titles and URLs never appear. Exit 0 = report written, 2 = unreadable file
      or malformed line.

Run: uv run --no-python-downloads scripts/taganize.py selftest
"""

import argparse
import copy
import json
import os
import random
import statistics
import sys
import tempfile
import time
import unicodedata
from collections import Counter, defaultdict

UNTAGGED = "(untagged)"  # reserved node: holds exactly the resources with no other tag
UNPLACED = "(unplaced)"  # reserved query term: resources without a path tag
RESERVED = (UNTAGGED, UNPLACED)
SEP = "/"
PLAIN = ""  # first element of a plain tag's tuple: ("", "repo"); a path tag is ("lang", "rust").
#             No segment is ever empty, so the two kinds cannot collide (path.kind).

# ---------------------------------------------------------------- path strings


def split_esc(s, sep):
    """Split on unescaped `sep`; escapes stay in the parts."""
    parts, cur, i = [], [], 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s):
            cur.append(s[i : i + 2])
            i += 2
            continue
        if s[i] == sep:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(s[i])
        i += 1
    parts.append("".join(cur))
    return parts


def unescape(s):
    out, i = [], 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s):
            i += 1
        out.append(s[i])
        i += 1
    return "".join(out)


def parse_path(s):
    """A tag as import reads it: '/a/I\\/O' -> ('a', 'I/O'), empty segments dropped; 'repo' ->
    ('', 'repo'). Without a leading `/` it is one plain name, whatever slashes it holds."""
    if s.startswith(SEP):
        return tuple(unescape(p) for p in split_esc(s, SEP) if p)
    return (PLAIN, unescape(s)) if s else ()


def slash_problem(s):
    """Why `a/b` without a leading `/` is refused, with both offers (path.kind), or None."""
    parts = split_esc(s, SEP)
    if s.startswith(SEP) or len(parts) == 1:
        return None
    return f"{s!r} is neither kind: write {SEP + SEP.join(p for p in parts if p)} for a path tag, or " \
           f"{(chr(92) + SEP).join(parts)} for one name with a slash"


def normalize_segment(s):
    """path.valid normalizations: Unicode NFC, whitespace trimmed at both edges."""
    return unicodedata.normalize("NFC", s).strip()


def segment_problem(s):
    """What makes a normalized segment invalid (path.valid), or None."""
    if not s:
        return "empty segment"
    if any(unicodedata.category(c) in ("Cc", "Zl", "Zp") for c in s):
        return "control character or line break"
    if s[0] in "-+":
        return f"starts with {s[0]!r}, a query operator"
    if s == "*":
        return "is the fragment wildcard '*'"
    return None


def clean_path(path):
    """Entry check (path.valid): normalize every segment, refuse with the position named."""
    plain = path[:1] == (PLAIN,)
    out = []
    for k, s in enumerate(path[1:] if plain else path, 1):
        s = normalize_segment(s)
        why = segment_problem(s)
        if why:
            raise ValueError(f"segment {k}: {why}")
        out.append(s)
    if not out:
        raise ValueError("empty tag")
    if out[0] in RESERVED:
        raise ValueError(f"{out[0]} is a reserved name")
    if plain and len(out) > 1:
        raise ValueError("a plain tag is one name")
    return tuple([PLAIN] * plain + out)


def parse_tag(s):
    """A tag typed by a person or agent: unlike parse_path, an empty segment (`/a//b`) is
    refused, not dropped, and so is `a/b` without a leading `/`."""
    s = s.lstrip()
    if slash_problem(s):
        raise ValueError(slash_problem(s))
    if s.startswith(SEP):
        parts = tuple(unescape(p) for p in split_esc(s, SEP)[1:])
        if not parts[0]:  # `//repo`: the empty segment would read as the PLAIN marker
            raise ValueError("segment 1: empty segment")
        return clean_path(parts)
    return clean_path((PLAIN, unescape(s)))


def parse_name(s):
    """The new name of a rename: one name, so an unescaped `/` is refused (op.rename-keyword)."""
    if len(split_esc(s, SEP)) > 1:
        raise ValueError(f"{s!r} is a path, not one name")
    return clean_path((PLAIN, unescape(s)))[1]


def _join(path, esc):
    if path == (UNTAGGED,):
        return UNTAGGED
    return esc(path[1]) if path[:1] == (PLAIN,) and path[1:] else SEP * (path != (PLAIN,)) + SEP.join(map(esc, path))


def format_path(path):
    """Inverse of parse_path: the exchange format for people and agents."""
    return _join(path, lambda s: s.replace("\\", "\\\\").replace(SEP, "\\" + SEP))


def format_term(path):
    """A tag as one query term: a path tag as a rooted term, a plain name as a keyword. Also escapes
    `|`, `,` and a leading `-`, `+`, `*`, `(`; quotes spaces."""
    t = _join(path, lambda s: s.replace("\\", "\\\\").replace(SEP, "\\" + SEP).replace("|", "\\|")
              .replace(",", "\\,"))
    if t[:1] in "-+*(" and path != (UNTAGGED,):
        t = "\\" + t
    return f'"{t}"' if any(c.isspace() for c in t) else t


def tokens(q):
    """Terms separated by whitespace or unescaped commas; double quotes group a term containing
    spaces."""
    out, cur, quoted, seen, i = [], [], False, False, 0
    while i < len(q):
        ch = q[i]
        if ch == "\\" and i + 1 < len(q):
            cur.append(q[i : i + 2])
            i += 2
            continue
        if ch == '"':
            quoted, seen = not quoted, True
        elif (ch.isspace() or ch == ",") and not quoted:
            if cur or seen:
                out.append("".join(cur))
            cur, seen = [], False
        else:
            cur.append(ch)
        i += 1
    if cur or seen:
        out.append("".join(cur))
    return out


def strip_ancestors(paths):
    """Drop tags that are strict prefixes of another tag on the same resource (path.ancestors-implied)."""
    s = set(paths)
    return sorted(p for p in s if not any(len(q) > len(p) and q[: len(p)] == p for q in s))


# ---------------------------------------------------------------- bitmaps


def bm_from(indices, n):
    ba = bytearray((n >> 3) + 1)
    for i in indices:
        ba[i >> 3] |= 1 << (i & 7)
    return int.from_bytes(ba, "little")


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x ^= low


# ---------------------------------------------------------------- pool


class Pool:
    """Tag trie of node IDs. Node 0 is the root; path tags hang below it. Plain tags are nodes below
    the reserved PLAIN node, beside the tree and never part of it. Per node: parent, segment (as written), children
    keyed by exact segment, a direct member bitmap and a cached subtree bitmap. Per folded
    keyword: the nodes carrying it and the union of their subtree bitmaps."""

    def __init__(self, res_paths, case_sensitive=False):
        self.fold = (lambda s: s) if case_sensitive else str.casefold
        self.n = len(res_paths)
        self.parent, self.seg, self.children, self.direct, self.sub = [-1], [""], [{}], [0], [0]
        self.by_key = defaultdict(set)
        self.res_nodes = [set() for _ in range(self.n)]
        idx = defaultdict(list)
        for i, paths in enumerate(res_paths):
            for p in paths or [(UNTAGGED,)]:
                nd = self._ensure(p)
                idx[nd].append(i)
                self.res_nodes[i].add(nd)
        for nd, ix in idx.items():
            self.direct[nd] = bm_from(ix, self.n)
        self.alive = (1 << self.n) - 1
        self.trash = {}  # deleted resource -> the nodes it had (op.delete-source)
        self.fwd = {}  # merged node -> the node that absorbed it, so restore can follow merges
        self.copied_from = {}  # Copy (new resource) -> source resource (op.fork)
        self.steps = []  # undo steps (op.undo): (state before, state after)
        self.rebuild()

    # structure -------------------------------------------------------------
    def _ensure(self, path):
        nd = 0
        for s in path:
            c = self.children[nd].get(s)
            if c is None:
                c = len(self.parent)
                self.parent.append(nd)
                self.seg.append(s)
                self.children.append({})
                self.direct.append(0)
                self.sub.append(0)
                if not self._reserved(c):
                    self.by_key[self.fold(s)].add(c)
                self.children[nd][s] = c
            nd = c
        return nd

    def _reserved(self, nd):
        """The untagged node (reached only by the exact `(untagged)` term) and the holder of the
        plain tags: neither is a tag."""
        return self.parent[nd] == 0 and self.seg[nd] in (UNTAGGED, PLAIN)

    def is_plain(self, nd):
        p = self.parent[nd]
        return p > 0 and self.parent[p] == 0 and self.seg[p] == PLAIN

    def is_place(self, nd):
        """The root, or a node of the tree: a folder tag."""
        return nd == 0 or nd > 0 and not self._reserved(nd) and not self.is_plain(nd)

    def path(self, nd):
        out = []
        while nd > 0:
            out.append(self.seg[nd])
            nd = self.parent[nd]
        return tuple(reversed(out))

    def find(self, path):
        """Exact node for a path, or None. Operations address nodes exactly."""
        nd = 0
        for s in path:
            nd = self.children[nd].get(s)
            if nd is None:
                return None
        return nd

    def find_all(self, path):
        """Every node whose path matches under the current case mode (queries)."""
        nodes = [0]
        for s in path:
            k = self.fold(s)
            nodes = [c for nd in nodes for c in self.children[nd].values()
                     if self.fold(self.seg[c]) == k and (nd or self.seg[c] != UNTAGGED)]
            if not nodes:
                break
        return nodes if path else []

    def live_nodes(self):
        """Pre-order; reversed, children come before parents."""
        stack, out = [0], []
        while stack:
            nd = stack.pop()
            out.append(nd)
            stack.extend(self.children[nd].values())
        return out

    def rebuild(self):
        order = self.live_nodes()
        for nd in reversed(order):
            b = self.direct[nd]
            for c in self.children[nd].values():
                b |= self.sub[c]
            self.sub[nd] = b
        self.by_key = defaultdict(set)
        for nd in order[1:]:
            if not self._reserved(nd):
                self.by_key[self.fold(self.seg[nd])].add(nd)
        self.kw = {k: self._kw_or(k) for k in self.by_key}

    def _kw_or(self, k):
        b = 0
        for nd in self.by_key.get(k, ()):
            b |= self.sub[nd]
        return b

    def _refresh_up(self, nd):
        """Recompute subtree bitmaps along the ancestor chain only, then the touched keywords."""
        touched = set()
        while nd >= 0:
            b = self.direct[nd]
            for c in self.children[nd].values():
                b |= self.sub[c]
            self.sub[nd] = b
            if nd and not self._reserved(nd):
                touched.add(self.fold(self.seg[nd]))
            nd = self.parent[nd]
        for k in touched:
            self.kw[k] = self._kw_or(k)

    # queries ---------------------------------------------------------------
    def term(self, t):
        alts = split_esc(t, "|")
        if len(alts) > 1:
            b = 0
            for a in alts:
                b |= self.term(a)
            return b
        if t == UNTAGGED:
            nd = self.find((UNTAGGED,))
            return self.sub[nd] if nd is not None else 0
        if t == UNPLACED:
            b = 0
            for nd in self.children[0].values():
                b |= 0 if self._reserved(nd) else self.sub[nd]
            return self.alive & ~b
        if t.startswith("*" + SEP):  # fragment: */x/y anywhere in a path tag
            frag = tuple(self.fold(s) for s in parse_path(t[1:]))
            b = 0
            for nd in self.by_key.get(frag[-1], ()) if frag else ():
                if not self.is_plain(nd) and tuple(self.fold(s) for s in self.path(nd)[-len(frag) :]) == frag:
                    b |= self.sub[nd]
            return b
        if slash_problem(t):
            raise ValueError(slash_problem(t))
        if t.startswith(SEP):  # rooted: /a/b and everything below it
            b = 0
            for nd in self.find_all(parse_path(t)):
                b |= self.sub[nd]
            return b
        return self.kw.get(self.fold(unescape(t)), 0)  # keyword: a plain tag, or anywhere in a path

    def query(self, q):
        """Terms are ANDed; `-t` excludes; `a|b` ORs inside a term; `+t` is an explicit include."""
        b = self.alive
        for t in tokens(q):
            if t.startswith("-"):
                b &= ~self.term(t[1:])
            else:
                b &= self.term(t[1:] if t.startswith("+") else t)
        return b

    def keyword_tiers(self):
        """view.keyword-tiers: 0 for a keyword that is a plain tag, else its shallowest segment
        position (1 = first segment), over every tag, empty tags included."""
        return {k: min(0 if self.is_plain(nd) else len(self.path(nd)) for nd in nds)
                for k, nds in self.by_key.items() if nds}

    def both_kinds(self):
        """Keywords that are a plain tag and also a folder tag: marked in level 0, listed by health."""
        return {k for k, nds in self.by_key.items()
                if any(map(self.is_plain, nds)) and not all(map(self.is_plain, nds))}

    def keyword_tags(self, name):
        """What op.rename-keyword shows first: every tag it would change, and how many resources."""
        k = self.fold(name)
        return sorted(format_path(self.path(nd)) for nd in self.by_key.get(k, ())), self.kw.get(k, 0).bit_count()

    def keyword_levels(self, q):
        """view.keyword-related: keyword -> (level, count in the result of q). Levels: include and
        exclude (the keyword terms of q), related (on one path tag with an include keyword, for a
        resource in the result), normal (in the result), dim (count 0)."""
        inc, exc = set(), set()
        for tok in tokens(q):
            neg, body = tok.startswith("-"), tok[1:] if tok[:1] in "-+" else tok
            for a in split_esc(body, "|"):
                if a not in RESERVED and len(split_esc(a, SEP)) == 1:
                    (exc if neg else inc).add(self.fold(unescape(a)))
        res, rel = self.query(q), set()
        for s in inc:
            for nd in self.by_key.get(s, ()):
                if not self.sub[nd] & res or self.is_plain(nd):
                    continue  # a plain tag has no path to share
                a = self.parent[nd]
                while a > 0:  # ancestors share every path through nd
                    rel.add(self.fold(self.seg[a]))
                    a = self.parent[a]
                stack = [nd]
                while stack:  # descendants share a path when a result resource sits at or below
                    d = stack.pop()
                    if self.sub[d] & res:
                        rel.add(self.fold(self.seg[d]))
                        stack.extend(self.children[d].values())
        out = {}
        for k, nds in self.by_key.items():
            if not nds:
                continue
            n = (self.kw[k] & res).bit_count()
            lvl = ("include" if k in inc else "exclude" if k in exc else "dim" if not n
                   else "related" if k in rel else "normal")
            out[k] = (lvl, n)
        return out

    # undo (op.undo) and selections (op.mixed-selection) ----------------------
    STATE = ("n", "parent", "seg", "children", "direct", "sub", "by_key", "kw", "res_nodes", "alive",
             "trash", "fwd", "copied_from")

    def _state(self):
        return copy.deepcopy({k: getattr(self, k) for k in self.STATE})

    def _load(self, st):
        for k, v in copy.deepcopy(st).items():
            setattr(self, k, v)

    def do(self, fn, *args):
        """One gesture = one undo step. A refusal leaves no half edit: the state before is put
        back and the error re-raised. The core snapshots the whole pool; an implementation
        snapshots what the operation touches (resource tag sets, nodes, descriptions)."""
        before = self._state()
        try:
            out = fn(*args)
        except Exception:
            self._load(before)
            raise
        self.steps.append((before, self._state()))
        return out

    def undo(self):
        """Undo the newest step. Refused when the pool changed since that step outside the undo
        history (another client, an agent): undoing would overwrite the newer change. The core
        compares the whole pool; an implementation may compare only what the step touched."""
        if not self.steps:
            raise ValueError("nothing to undo")
        before, after = self.steps[-1]
        if self._state() != after:
            raise ValueError("the pool changed since this step; undo refused")
        self.steps.pop()
        self._load(before)

    def node_view(self, nd, subtree=False):
        """What the list shows at a place (view.child-rows): child node rows first, by name,
        then members. At the root there is no place filter, so the members are the whole pool. Child rows are not members and are not counted as members."""
        rows = sorted((c for c in self.children[nd].values() if not self._reserved(c)),
                      key=lambda c: (self.fold(self.seg[c]), self.seg[c]))
        return rows, sorted(bits(self.listed(nd, subtree)))

    def batch(self, op, nodes, resources, at, dst=None, subtree=False):
        """A mixed selection made in the node view of `at` (op.mixed-selection): nodes take the
        node meaning of `op`, resources the resource meaning, as one undo step.

        op: "move" (node: move folder; resource: move from `at`), "link" (node: Link folder,
        op.node-link; resource: add the tag of `dst`), "remove" (node: delete tag; resource:
        remove its tag at `at`). In subtree mode a resource acts on every tag inside `at`.
        Every selected item is resolved against the state before the batch. A resource tag
        inside a selected node's subtree is left to the node operation and reported in
        `skipped`. A node selected inside another selected node, or any other refusal, refuses
        the whole batch."""
        if op not in ("move", "link", "remove") or (op != "remove") == (dst is None):
            raise ValueError("bad batch")
        inbox = self.path(at) == (UNTAGGED,) and op != "remove"
        if not (self.is_place(at) or inbox) or dst is not None and not self.is_place(dst):
            raise ValueError("not a place in the tree")
        if at == 0 and resources and op != "link":
            raise ValueError("no place selected: nothing to move from or remove at")
        if any(a != b and self._inside(a, b) for a in nodes for b in nodes):
            raise ValueError("a selected node is inside another selected node")

        def run():
            under = lambda x: any(self._inside(x, n) for n in nodes)
            plan, skipped = [], []
            for i in resources:
                src = self.tags_within(i, at) if subtree or at == 0 else [at] * (at in self.res_nodes[i])
                if not src:
                    raise KeyError(f"resource {i} is not listed at {format_path(self.path(at))}")
                keep = [x for x in src if not under(x)]
                (plan.append((i, keep)) if keep else skipped.append(i))
            for i, src in plan:
                if op == "link":
                    self.add_tag(i, self.path(dst))
                    continue
                if op == "move":
                    self.add_tag(i, self.path(dst))
                for x in src:
                    if x != dst and x in self.res_nodes[i]:
                        self._unlink(i, x)
                if not self.res_nodes[i]:
                    self._link(i, self._ensure((UNTAGGED,)))
            for n in nodes:
                if op == "move":
                    self.reparent(n, dst)
                elif op == "link":
                    self.link_folder(n, dst)
                else:
                    self.delete_tag(n)
            return skipped

        return self.do(run)

    def _inside(self, x, nd):
        """True when node x is nd or below it."""
        while x > 0 and x != nd:
            x = self.parent[x]
        return x == nd

    # operations ------------------------------------------------------------
    def _link(self, i, nd):
        self.direct[nd] |= 1 << i
        self.res_nodes[i].add(nd)
        self._refresh_up(nd)

    def _unlink(self, i, nd):
        self.direct[nd] &= ~(1 << i)
        self.res_nodes[i].discard(nd)
        self._refresh_up(nd)

    def add_tag(self, i, path):
        """Link: add a tag, keep the others. Leaves the untagged class if the resource was there.
        The tag is normalized and checked first (path.valid)."""
        path = clean_path(path)
        un = self.find((UNTAGGED,))
        if un is not None and un in self.res_nodes[i]:
            self._unlink(i, un)
        self._link(i, self._ensure(path))

    def _carried(self, i, path):
        """Operations resolve the exact spelling; a miss names the case variants that exist."""
        nd = self.find(path)
        if nd is None or nd not in self.res_nodes[i]:
            near = [format_path(self.path(x)) for x in self.find_all(path) if x in self.res_nodes[i]]
            raise KeyError(format_path(path) + (f" (did you mean: {', '.join(near)})" if near else ""))
        return nd

    def remove_tag(self, i, path):
        """Remove one tag. The last tag removed drops the resource into the untagged class."""
        nd = self._carried(i, path)
        self._unlink(i, nd)
        if not self.res_nodes[i]:
            self._link(i, self._ensure((UNTAGGED,)))

    def move(self, i, src, dst):
        """Move: replace the source node's tag with another. Moving out of the untagged class is
        a Link, since tagging already takes the resource out of it. Both ends are places: a plain tag
        has none (op.convert)."""
        self._carried(i, src)
        dst = clean_path(dst)
        if PLAIN in (src[0], dst[0]):
            raise ValueError("a move goes from one place to another; a plain tag has none")
        if src == dst:
            return
        self.add_tag(i, dst)
        if src != (UNTAGGED,):
            self.remove_tag(i, src)

    def copy(self, i, dst):
        """Copy: a new resource carrying only the destination tag. The caller copies the content
        and offers this only for assigned IDs (op.fork). Returns the new index."""
        dst = clean_path(dst)
        if not self.alive >> i & 1:
            raise ValueError("cannot copy a deleted resource")
        j = self.n
        self.n += 1
        self.res_nodes.append(set())
        self.copied_from[j] = i
        self.alive |= 1 << j
        self._link(j, self._ensure(dst))
        return j

    # subtree mode (view.subtree-mode) ---------------------------------------
    def listed(self, nd, subtree=False):
        """Who the list shows at a place: direct members by default (view.leaf-placement), or
        every subtree member, once each, in subtree mode. The root is no place, so it filters
        nothing in either mode (view.primary)."""
        if nd == 0:
            return self.alive
        return self.sub[nd] if subtree else self.direct[nd]

    def tags_within(self, i, nd):
        """The resource's nodes inside nd's subtree: what a subtree-mode edit at nd acts on, and
        the count its preview shows."""
        out = []
        for x in self.res_nodes[i]:
            y = x
            while y > 0 and y != nd:
                y = self.parent[y]
            if y == nd:
                out.append(x)
        return out

    def move_listed(self, i, nd, dst):
        """Subtree-mode move at nd: every tag the resource has inside nd's subtree is replaced by
        dst; its other tags stay. Returns how many tags were removed (dst itself is kept)."""
        if nd <= 0 or self.is_plain(nd) or clean_path(dst)[0] == PLAIN:
            raise ValueError("a move goes from one place to another")
        src = self.tags_within(i, nd)
        if not src:
            raise KeyError(format_path(self.path(nd)))
        self.add_tag(i, dst)  # leaves the untagged class too
        tgt, gone = self.find(clean_path(dst)), 0
        for x in src:
            if x != tgt and x in self.res_nodes[i]:
                self._unlink(i, x)
                gone += 1
        return gone

    def remove_listed(self, i, nd):
        """Subtree-mode remove at nd: drop every tag the resource has inside nd's subtree; the
        last tag removed sends it to the untagged class. Returns how many tags were removed."""
        if nd <= 0 or not self.is_place(nd):
            raise ValueError("not a place in the tree")
        src = self.tags_within(i, nd)
        if not src:
            raise KeyError(format_path(self.path(nd)))
        for x in src:
            self._unlink(i, x)
        if not self.res_nodes[i]:
            self._link(i, self._ensure((UNTAGGED,)))
        return len(src)

    def delete_resource(self, i):
        """Delete source: the resource leaves the pool for the trash, remembering its nodes."""
        self.trash[i] = set(self.res_nodes[i])
        for nd in list(self.res_nodes[i]):
            self._unlink(i, nd)
        self.alive &= ~(1 << i)

    def restore(self, i):
        """Restore from the trash: reattach the nodes that still exist, following merges. Nodes
        deleted since are dropped; a resource left with none goes to the untagged class."""
        keep = set()
        for nd in self.trash.pop(i):
            while nd in self.fwd:
                nd = self.fwd[nd]
            if self.parent[nd] != -2 and not self._reserved(nd):
                keep.add(nd)
        self.alive |= 1 << i
        for nd in keep or {self._ensure((UNTAGGED,))}:
            self._link(i, nd)

    def delete_tag(self, nd):
        """Delete tag: drop a node and its subtree. Members lose those tags and keep the rest; a
        member left with none goes to the untagged class. No resource leaves the pool."""
        if nd <= 0 or self._reserved(nd):
            raise ValueError("cannot delete the root or the untagged class")
        members, gone, stack = self.sub[nd], [], [nd]
        while stack:
            x = stack.pop()
            gone.append(x)
            stack.extend(self.children[x].values())
        p = self.parent[nd]
        del self.children[p][self.seg[nd]]
        for x in gone:
            for i in bits(self.direct[x]):
                self.res_nodes[i].discard(x)
            self.direct[x] = self.sub[x] = 0
            self.by_key[self.fold(self.seg[x])].discard(x)
            self.parent[x] = -2
        self._refresh_up(p)
        for k in {self.fold(self.seg[x]) for x in gone}:
            self.kw[k] = self._kw_or(k)
        for i in bits(members):
            if not self.res_nodes[i]:
                self._link(i, self._ensure((UNTAGGED,)))

    def link_folder(self, nd, new_parent):
        """Link folder: every member of the subtree gains the tag at the same relative path under
        `new_parent`; empty nodes come along (descriptions too, which this core does not model);
        exact-name collisions merge. Returns the node at the target."""
        x = new_parent
        while x > 0:
            if x == nd:
                raise ValueError("cannot link a node into itself or its subtree")
            x = self.parent[x]
        if nd <= 0 or not self.is_place(nd) or not self.is_place(new_parent):
            raise ValueError("only a folder tag is linked, and only into the tree")
        if new_parent == 0 and self.seg[nd] in RESERVED:
            raise ValueError(f"{self.seg[nd]} is a reserved name")
        base, cut = self.path(new_parent), len(self.path(nd)) - 1
        plan, stack = [], [nd]
        while stack:  # snapshot first, so the walk never meets nodes the link creates
            x = stack.pop()
            plan.append((self.path(x)[cut:], self.direct[x]))
            stack.extend(self.children[x].values())
        for rel, members in plan:
            tgt = self._ensure(base + rel)
            for i in bits(members & ~self.direct[tgt]):
                self._link(i, tgt)
        return self.find(base + plan[0][0])

    def rename(self, nd, new):
        """Rename a node's segment. Members follow because they refer to the node ID. A sibling
        already named `new` (exactly) absorbs it. The new name is checked first (path.valid)."""
        new = normalize_segment(new)
        if nd <= 0 or self._reserved(nd) or new in RESERVED or segment_problem(new):
            raise ValueError("cannot rename this node")
        p = self.parent[nd]
        if new in self.children[p]:
            return self.merge(nd, self.children[p][new]) if self.children[p][new] != nd else nd
        old = self.seg[nd]
        del self.children[p][old]
        self.children[p][new] = nd
        self.seg[nd] = new
        self.by_key[self.fold(old)].discard(nd)
        self.by_key[self.fold(new)].add(nd)
        for k in {self.fold(old), self.fold(new)}:
            self.kw[k] = self._kw_or(k)
        return nd

    def rename_keyword(self, name, new):
        """Rename every folder tag called `name` and the plain tag, whatever filter is on
        (op.rename-keyword). The result equals replacing that name in every tag, in any order."""
        new = normalize_segment(new)
        nodes = sorted(self.by_key.get(self.fold(name), ()))
        if not nodes:
            raise KeyError(name)
        if new in RESERVED or segment_problem(new):
            raise ValueError("cannot rename to this name")
        for nd in nodes:
            if self.parent[nd] != -2:  # an earlier merge may have absorbed it
                self.rename(nd, new)

    def convert(self, nd, dst=None):
        """op.convert: a plain tag becomes the path tag `dst` on every resource that has it; a
        childless folder tag (no `dst`) becomes the plain tag of its name. An existing target
        merges. Returns the target node."""
        if nd <= 0 or self._reserved(nd):
            raise ValueError("not a tag")
        if self.is_plain(nd) == (dst is None):
            raise ValueError("a plain tag converts to a path, a folder tag to its own name")
        if self.children[nd]:
            raise ValueError("a folder tag with children has no plain form")
        dst = clean_path(dst or (PLAIN, self.seg[nd]))
        if (dst[0] == PLAIN) == self.is_plain(nd):
            raise ValueError("the target is of the same kind")
        return self._fold_into(nd, self._ensure(dst))

    def reparent(self, nd, new_parent):
        """Move a folder. A same-named child of the target absorbs it (merge)."""
        x = new_parent
        while x > 0:
            if x == nd:
                raise ValueError("cannot move a node under itself")
            x = self.parent[x]
        if nd <= 0 or not self.is_place(nd) or not self.is_place(new_parent):
            raise ValueError("only a folder tag moves, and only inside the tree")
        if new_parent == 0 and self.seg[nd] in RESERVED:
            raise ValueError(f"{self.seg[nd]} is a reserved name")
        s = self.seg[nd]
        if s in self.children[new_parent]:
            tgt = self.children[new_parent][s]
            return nd if tgt == nd else self.merge(nd, tgt)
        old = self.parent[nd]
        del self.children[old][s]
        self.children[new_parent][s] = nd
        self.parent[nd] = new_parent
        self._refresh_up(old)
        self._refresh_up(new_parent)
        return nd

    def merge(self, a, b):
        """Fold node `a` into node `b`: members, then children (recursively merging names)."""
        x = b
        while x > 0:
            if x == a:
                raise ValueError("cannot merge a node into itself or its descendant")
            x = self.parent[x]
        if a <= 0 or b <= 0 or self._reserved(a) or self._reserved(b):
            raise ValueError("cannot merge the root or the untagged class")
        if self.is_plain(a) != self.is_plain(b):
            raise ValueError("a plain tag and a folder tag do not merge; convert first")
        return self._fold_into(a, b)

    def _fold_into(self, a, b):
        p = self.parent[a]
        del self.children[p][self.seg[a]]  # unlink first: a child moving up must not find `a` again
        self._refresh_up(p)
        self._merge_detached(a, b)
        return b

    def _attach(self, c, parent):
        """Link an unlinked subtree `c` under `parent`, merging into a same-named child."""
        s = self.seg[c]
        if s in self.children[parent]:
            self._merge_detached(c, self.children[parent][s])
        else:
            self.children[parent][s] = c
            self.parent[c] = parent
            self._refresh_up(parent)

    def _merge_detached(self, a, b):
        self.by_key[self.fold(self.seg[a])].discard(a)
        self.parent[a] = -2
        self.fwd[a] = b
        for i in bits(self.direct[a]):
            self.res_nodes[i].discard(a)
            self.res_nodes[i].add(b)
        self.direct[b] |= self.direct[a]
        self.direct[a] = 0
        for c in list(self.children[a].values()):
            del self.children[a][self.seg[c]]
            self._attach(c, b)
        self.sub[a] = 0
        self._refresh_up(b)
        k = self.fold(self.seg[a])
        self.kw[k] = self._kw_or(k)

    def cleanup_empty(self):
        """Clean up empty tags: drop nodes with no member anywhere below. Returns the count."""
        removed = 0
        for nd in reversed(self.live_nodes()[1:]):
            if self.sub[nd] == 0 and not self.children[nd] and not self._reserved(nd):
                del self.children[self.parent[nd]][self.seg[nd]]
                self.by_key[self.fold(self.seg[nd])].discard(nd)
                self.parent[nd] = -2
                removed += 1
        return removed

    def verify(self):
        """Recompute every set from res_nodes and compare with the incremental state."""
        direct = defaultdict(int)
        un = self.find((UNTAGGED,))
        for i, nodes in enumerate(self.res_nodes):
            if self.alive >> i & 1:
                assert nodes, f"live resource {i} has no node"
                assert un not in nodes or len(nodes) == 1, f"resource {i} is untagged and tagged"
                for nd in nodes:
                    assert self.parent[nd] != -2, f"resource {i} on a detached node"
                    direct[nd] |= 1 << i
            else:
                assert not nodes, f"deleted resource {i} still tagged"
        for i in self.trash:
            assert not self.alive >> i & 1, f"resource {i} is live and in the trash"
        live = self.live_nodes()
        sub = {}
        for nd in reversed(live):
            assert self.direct[nd] == direct.get(nd, 0), ("direct", self.path(nd))
            b = self.direct[nd]
            for c in self.children[nd].values():
                b |= sub[c]
            sub[nd] = b
            assert self.sub[nd] == b, ("sub", self.path(nd))
        assert not direct.get(self.find((PLAIN,))), "a resource on the holder of the plain tags"
        kws = defaultdict(int)
        for nd in live[1:]:
            assert not (self.is_plain(nd) and self.children[nd]), "a plain tag with children"
            if not self._reserved(nd):
                kws[self.fold(self.seg[nd])] |= sub[nd]
        for k in set(kws) | set(self.kw):
            assert self.kw.get(k, 0) == kws.get(k, 0), ("keyword", k)
        return True


# ---------------------------------------------------------------- views


def tree_lines(pool, S=None, root=0, depth=2, indent=""):
    """Tree view: distinct counts per node within result S; branches with no hit are pruned."""
    S = pool.alive if S is None else S
    lines = []
    kids = sorted(((pool.sub[c] & S).bit_count(), pool.seg[c], c) for c in pool.children[root].values()
                  if not pool._reserved(c))  # path tags only: a plain tag is in no tree
    for k, s, c in reversed(kids):
        if k:
            lines.append(f"{indent}{s}  {k}")
            if depth > 1:
                lines += tree_lines(pool, S, c, depth - 1, indent + "  ")
    return lines


def pivot(pool, seg, S=None):
    """Re-root every path containing keyword `seg` at it: merged descendants and their counts,
    plus the contexts (parent paths) it sits in: `/` for a first segment, empty for the plain tag."""
    S = pool.alive if S is None else S
    rel, ctx = defaultdict(int), Counter()
    for nd in pool.by_key.get(pool.fold(seg), ()):
        base = len(pool.path(nd))
        ctx[format_path(pool.path(nd)[:-1])] += (pool.sub[nd] & S).bit_count()
        stack = [nd]
        while stack:
            x = stack.pop()
            rel[pool.path(x)[base:]] |= pool.sub[x]
            stack.extend(pool.children[x].values())
    return {k: (v & S).bit_count() for k, v in rel.items()}, ctx


def facets(pool, S, depth=2):
    """Co-occurring plain tags and folder tags at `depth` within result S, with distinct counts."""
    c = Counter()
    for nd in pool.live_nodes()[1:]:
        p = pool.path(nd)
        if not pool._reserved(nd) and (pool.is_plain(nd) or len(p) == depth):
            k = (pool.sub[nd] & S).bit_count()
            if k:
                c[format_path(p)] = k
    return c


def near_key(s):
    s = s.casefold().replace(" ", "").replace("-", "").replace("_", "")
    return s[:-1] if s.endswith("s") and len(s) > 3 else s


def health(pool, min_members=2, max_depth=6):
    """Health view (view.health). Returns numbers plus findings keyed by rule ID."""
    un = pool.find((UNTAGGED,))
    nodes = [nd for nd in pool.live_nodes()[1:] if not pool._reserved(nd)]  # plain tags included
    leaves = [nd for nd in nodes if not pool.children[nd]]
    tree = {nd for nd in nodes if not pool.is_plain(nd)}
    firsts = {pool.fold(s) for s, c in pool.children[0].items() if not pool._reserved(c)}
    depth = Counter(len(pool.path(nd)) for nd in leaves if nd in tree)
    segs = {pool.seg[nd] for nd in nodes}
    groups = defaultdict(set)
    for s in segs:
        groups[near_key(s)].add(s)
    same = defaultdict(list)
    for nd in nodes:
        if pool.sub[nd].bit_count() >= min_members:
            same[pool.sub[nd]].append(nd)  # the bitmap is its own hash key

    def deepest(g):
        """One node per ancestor chain: drop any node with a descendant in the group."""
        ps = [pool.path(x) for x in g]
        return [p for p in ps if not any(len(q) > len(p) and q[: len(p)] == p for q in ps)]

    f = {
        "path.facet-roots": [format_path(pool.path(nd)) for nd in nodes
                             if nd in tree and len(pool.path(nd)) >= 2 and pool.fold(pool.seg[nd]) in firsts],
        "view.health/single-member": [format_path(pool.path(nd)) for nd in leaves
                                      if pool.sub[nd].bit_count() == 1],
        "view.health/near-duplicate": [" ~ ".join(sorted(g)) for g in groups.values() if len(g) > 1],
        "view.health/identical-members": [" = ".join(sorted(map(format_path, d))) for d in
                                          (deepest(g) for g in same.values()) if len(d) > 1],
        "view.health/over-deep": [format_path(pool.path(nd)) for nd in leaves
                                  if nd in tree and len(pool.path(nd)) > max_depth],
        "view.health/both-kinds": [" = ".join(pool.keyword_tags(k)[0]) for k in sorted(pool.both_kinds())],
        "pool.empty-tags": [format_path(pool.path(nd)) for nd in nodes if pool.sub[nd] == 0],
    }
    numbers = dict(
        resources=pool.alive.bit_count(), untagged=0 if un is None else pool.sub[un].bit_count(),
        plain_only=(pool.term(UNPLACED) & ~pool.term(UNTAGGED)).bit_count(), plain_tags=len(nodes) - len(tree),
        nodes=len(tree), leaves=len(tree.intersection(leaves)),
        segments=len(segs), keywords=len({pool.fold(s) for s in segs}),
        facet_roots=len(firsts), max_leaf_depth=max(depth, default=0), leaf_depth=dict(sorted(depth.items())),
    )
    return numbers, f


# ---------------------------------------------------------------- audit


def load_jsonl(path):
    """Read the export. Findings about resources carry resource IDs only, never keys."""
    res, ids, keys, st = [], defaultdict(list), defaultdict(list), Counter()
    ex = defaultdict(list)  # rule -> examples
    with open(path, encoding="utf-8") as fh:
        for ln, line in enumerate(fh, 1):
            if not line.strip():
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as e:
                raise ValueError(f"line {ln}: {e.msg}") from None
            if not isinstance(obj, dict):
                raise ValueError(f"line {ln}: not a JSON object")
            tags = obj.get("tags") or []
            if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
                raise ValueError(f"line {ln}: tags must be a list of strings")
            rid = str(obj.get("id", f"line {ln}"))
            ps = []
            for t in tags:  # path.valid: import normalizes, drops empty segments, reports each change
                rooted, slashed = t.lstrip().startswith(SEP), slash_problem(t.lstrip())
                raw = tuple(unescape(x) for x in split_esc(t.lstrip(), SEP)[1:]) if rooted else (unescape(t),)
                p = tuple(s for s in map(normalize_segment, raw) if s)
                if p != raw or t != t.lstrip() or any(segment_problem(s) for s in p):
                    st["invalid_tags"] += 1
                    ex["path.valid"].append(t if t.isprintable() else repr(t))
                p = p if rooted or not p else (PLAIN, *p)
                if slashed:  # path.kind: no leading `/`, so one plain name; never guessed to be a path
                    st["unrooted_tags"] += 1
                    ex["path.kind"].append(t if t.isprintable() else repr(t))
                else:
                    for s in p:
                        if SEP in s:
                            st["escaped_segments"] += 1  # occurrences, not distinct segments
                            ex["path.escape"].append(format_path(p))
                ps.append(p)
            st["tags_in"] += len(tags)
            is_reserved = lambda p: p[:1] in ((UNTAGGED,), (UNPLACED,)) or p[:1] == (PLAIN,) and p[1] in RESERVED
            reserved = [p for p in ps if is_reserved(p)]
            st["reserved_name_tags"] += len(reserved)
            ex["pool.untagged-inbox/reserved-name"] += [rid] * bool(reserved)
            ps = {p for p in ps if p and not is_reserved(p)}
            kept = strip_ancestors(ps)
            st["redundant_ancestor_tags"] += len(ps) - len(kept)
            ex["path.ancestors-implied"] += [rid] * (len(ps) > len(kept))
            ex["pool.untagged-inbox"] += [rid] * (not kept)
            ex["pool.unplaced"] += [rid] * (bool(kept) and all(p[0] == PLAIN for p in kept))
            st["tag_assignments"] += len(kept)
            res.append(kept)
            ids[rid].append(ln)
            if obj.get("key"):
                keys[str(obj["key"])].append(rid)
    dup_ids = [r for r, v in ids.items() if len(v) > 1]
    dup_keys = [v for v in keys.values() if len(v) > 1]
    st["duplicate_ids"], st["duplicate_keys"] = len(dup_ids), len(dup_keys)
    ex["pool.identity"] = [f"id {r} on lines {', '.join(map(str, ids[r]))}" for r in dup_ids]
    ex["pool.identity"] += [" = ".join(v) for v in dup_keys]
    ex["path.escape"] = list(dict.fromkeys(ex["path.escape"]))
    ex["path.valid"] = list(dict.fromkeys(ex["path.valid"]))
    ex["path.kind"] = list(dict.fromkeys(ex["path.kind"]))
    st["keys_given"] = sum(map(len, keys.values()))
    return res, st, ex


RULE_TEXT = {
    "path.ancestors-implied": "explicit ancestor tags that a deeper tag on the same resource already implies",
    "path.kind": "tags with a `/` but no leading one, kept as one plain name (a 3.x export needs the prefix first)",
    "path.escape": "segments containing the delimiter (must be escaped on import)",
    "path.valid": "tags changed on import (empty segment, edge space, non-NFC) or breaking a name check",
    "pool.identity": "duplicate resource IDs plus identity keys shared by more than one resource",
    "pool.untagged-inbox": "resources in the untagged class (the inbox)",
    "pool.untagged-inbox/reserved-name": "tags using a reserved name, (untagged) or (unplaced) (dropped on import)",
    "pool.unplaced": "resources with plain tags only, so in no place of the tree",
    "pool.empty-tags": "tags with no member (allowed; clean-up is optional)",
    "path.facet-roots": "a facet-root keyword reused below the first segment",
    "view.health/single-member": "leaf tags with one member",
    "view.health/near-duplicate": "segment groups differing only by case, spaces, - or _, or a plural s",
    "view.health/identical-members": "tag groups with identical members (not one ancestor chain)",
    "view.health/both-kinds": "names that are a plain tag and a folder tag (convert the plain one, or keep both)",
    "view.health/over-deep": "leaf tags deeper than the depth limit",
}


def audit(args):
    try:
        res, st, ex = load_jsonl(args.file)
    except (OSError, ValueError) as e:
        print(f"audit: cannot read {args.file}: {e}", file=sys.stderr)
        return 2
    t0 = time.perf_counter()
    pool = Pool(res, case_sensitive=args.case_sensitive)
    build_ms = (time.perf_counter() - t0) * 1000
    numbers, f = health(pool, args.min_members, args.max_depth)
    numbers.update(tag_assignments=st["tag_assignments"], tags_in=st["tags_in"], build_ms=round(build_ms, 1),
                   case_sensitive=args.case_sensitive)
    n = args.examples
    counts = {
        "path.ancestors-implied": (st["redundant_ancestor_tags"], ex["path.ancestors-implied"][:n]),
        "path.kind": (st["unrooted_tags"], ex["path.kind"][:n]),
        "path.escape": (st["escaped_segments"], ex["path.escape"][:n]),
        "path.valid": (st["invalid_tags"], ex["path.valid"][:n]),
        "pool.identity": (st["duplicate_keys"] + st["duplicate_ids"], ex["pool.identity"][:n]),
        "pool.untagged-inbox": (numbers["untagged"], ex["pool.untagged-inbox"][:n]),
        "pool.untagged-inbox/reserved-name": (st["reserved_name_tags"],
                                              ex["pool.untagged-inbox/reserved-name"][:n]),
        "pool.unplaced": (numbers["plain_only"], ex["pool.unplaced"][:n]),
    }
    for rule, items in f.items():
        counts[rule] = (len(items), items[: args.examples])
    if args.json:
        print(json.dumps({"numbers": numbers, "findings": {r: {"count": c, "examples": ex}
                                                           for r, (c, ex) in counts.items()}},
                         ensure_ascii=False, indent=2))
        return 0
    print("# taganize audit\n")
    for k, v in numbers.items():
        print(f"- {k}: {v}")
    if not st["keys_given"]:
        print("- identity keys: none given; pool.identity checks resource IDs only")
    print("\n## Findings\n")
    print("| Rule | Count | What |\n|---|---|---|")
    for rule, (c, _) in counts.items():
        print(f"| `{rule}` | {c} | {RULE_TEXT[rule]} |")
    for rule, (c, ex) in counts.items():
        if ex:
            print(f"\n`{rule}` examples:")
            for e in ex:
                print(f"- {e}")
    return 0


# ---------------------------------------------------------------- selftest


class Brute:
    """Reference semantics by linear scan over each live resource's tags."""

    def __init__(self, pool):
        self.fold, self.rows = pool.fold, []
        for i, nodes in enumerate(pool.res_nodes):
            if pool.alive >> i & 1:
                paths = [tuple(map(self.fold, pool.path(nd))) for nd in nodes]
                tree = [p for p in paths if p != (UNTAGGED,) and p[0] != PLAIN]
                prefixes = {p[:k] for p in tree for k in range(1, len(p) + 1)}
                names = {p[1] for p in paths if p[0] == PLAIN} | {s for p in tree for s in p}
                self.rows.append((i, paths, prefixes, names, tree))
        self.tags = [tuple(map(self.fold, pool.path(nd))) for nd in pool.live_nodes()[1:]
                     if not pool._reserved(nd)]  # every tag in the trie, empty ones included

    def compile(self, t):
        alts = split_esc(t, "|")
        if len(alts) > 1:
            return [x for a in alts for x in self.compile(a)]
        if t == UNTAGGED:
            return [("untagged", None)]
        if t == UNPLACED:
            return [("unplaced", None)]
        if t.startswith("*" + SEP):
            return [("frag", tuple(map(self.fold, parse_path(t[1:]))))]
        if t.startswith(SEP):
            return [("rooted", tuple(map(self.fold, parse_path(t))))]
        return [("kw", self.fold(unescape(t)))]

    @staticmethod
    def match(r, alts):
        _, paths, prefixes, kws, tree = r
        for kind, v in alts:
            if kind == "untagged" and paths == [(UNTAGGED,)]:
                return True
            if kind == "unplaced" and not tree:
                return True
            if kind == "frag" and v and any(p[j : j + len(v)] == v for p in tree
                                            for j in range(len(p) - len(v) + 1)):
                return True
            if (kind == "rooted" and v in prefixes) or (kind == "kw" and v in kws):
                return True
        return False

    def tiers(self):
        out = {}
        for p in self.tags:
            lvl = 0 if p[0] == PLAIN else len(p)
            out[p[-1]] = min(out.get(p[-1], lvl), lvl)
        return out

    def levels(self, q):
        keys = self.tiers()
        inc, exc = set(), set()
        for tok in tokens(q):
            for kind, v in self.compile(tok[1:] if tok[:1] in "-+" else tok):
                if kind == "kw":
                    (exc if tok.startswith("-") else inc).add(v)
        hit, cnt, rel = self.query(q), Counter(), set()
        for r in self.rows:
            if hit >> r[0] & 1:
                cnt.update(r[3])
                for p in r[4]:
                    if inc & set(p):
                        rel.update(p)
        return {k: ("include" if k in inc else "exclude" if k in exc else "dim" if not cnt[k]
                    else "related" if k in rel else "normal", cnt[k]) for k in keys}

    def query(self, q):
        terms = [(t.startswith("-"), self.compile(t[1:] if t[:1] in "-+" else t)) for t in tokens(q)]
        hit = 0
        for r in self.rows:
            if all(self.match(r, alts) != neg for neg, alts in terms):
                hit |= 1 << r[0]
        return hit


VOCAB = ["dev", "web", "tools", "Tools", "ai", "sys", "I/O", "notes", "read later", "python",
         "rust", "media", "a|b", "a,b", "e-commerce", "C++", "*x", "(x)", "Dev", "back\\slash",
         "/etc", "-x", "*"]  # the last two are invalid on entry (path.valid) but may arrive by import
ROOTS = ["topic", "type", "status", "source"]


def synth(n, rnd):
    rows = []
    for _ in range(n):
        tags = []
        for _ in range(rnd.choice([0, 1, 1, 2, 2, 3, 4])):
            head = [rnd.choice(ROOTS)] if rnd.random() < 0.8 else []
            p = tuple(head + [rnd.choice(VOCAB) for _ in range(rnd.randint(0 if head else 1, 3))])
            if rnd.random() < 0.25:
                p = (PLAIN, rnd.choice(VOCAB + ROOTS))
            tags.append(format_path(p))
            if p[0] != PLAIN and len(p) > 1 and rnd.random() < 0.2:
                tags.append(format_path(p[:-1]))  # explicit ancestor, stripped on load
        rows.append(tags)
    return rows


def gen_queries(pool, rnd, k):
    nodes = [nd for nd in pool.live_nodes()[1:] if not pool._reserved(nd)]
    deep = [nd for nd in nodes if len(pool.path(nd)) >= 2] or nodes
    name = lambda s: format_term((PLAIN, s))

    def one():
        r = rnd.random()
        if r < 0.4:
            return name(rnd.choice(VOCAB + ROOTS).swapcase() if rnd.random() < 0.2
                        else rnd.choice(VOCAB + ROOTS))
        if r < 0.45:
            return rnd.choice(RESERVED)
        if r < 0.75:
            p = pool.path(rnd.choice(nodes))
            return format_term(tuple(s.swapcase() for s in p) if rnd.random() < 0.2 else p)
        if r < 0.9:
            p = pool.path(rnd.choice(deep))[-2:]
            return ("*/" if p[0] == PLAIN else "*") + format_term(p)
        return "|".join(name(rnd.choice(VOCAB)) for _ in range(2))

    out = []
    for _ in range(k):
        inc = [one() for _ in range(rnd.randint(1, 3))]
        exc = ["-" + one() for _ in range(rnd.randint(0, 2))]
        sep = ", " if rnd.random() < 0.2 else " "
        out.append(sep.join(inc + exc) if rnd.random() > 0.05 else UNTAGGED)
    return out


def check_known():
    """Hand-written cases for each rule the core implements."""
    P = [["/a/b/c"], ["/a/d"], ["/b/a/d"], [], ["/x/Tools"], ["/dev/tools"], ["/a/b/c", "/a/b/e"], ["/m/I\\/O"]]
    rows = [[parse_path(t) for t in r] for r in P]
    p = Pool(rows)
    ids = lambda q, pool=p: set(bits(pool.query(q)))
    assert ids("a") == {0, 1, 2, 6}, "keyword anywhere"
    assert ids("/a") == {0, 1, 6} and ids("/") == set() and ids("//") == set(), "rooted single segment"
    assert ids("/a/b") == {0, 6} and ids("/A/B") == {0, 6}, "rooted path implies ancestors, any case"
    assert ids("*/a/d") == {1, 2}, "fragment"
    assert ids("tools") == {4, 5} and ids("tools -dev") == {4}, "case fold + exclusion"
    assert ids("TOOLS|c") == {0, 4, 5, 6}, "OR"
    assert ids(UNTAGGED) == {3}, "untagged class"
    assert ids("(UNTAGGED)") == set(), "the reserved class is not a keyword"
    assert ids("I\\/O") == {7} and ids("/m/I\\/O") == {7}, "escaped delimiter"
    assert set(bits(Pool(rows, case_sensitive=True).query("tools"))) == {5}, "case-sensitive switch"
    ab = p.find(("a", "b"))
    assert p.sub[ab].bit_count() == 2, "distinct count: resource 6 counts once under a/b"
    rel, ctx = pivot(p, "a")
    assert rel[()] == 4 and set(ctx) == {"/", "/b"}, "pivot merges every `a`"
    p.move(1, ("a", "d"), ("a", "b", "f"))
    assert ids("/a/b") == {0, 1, 6} and 1 not in ids("/a/d"), "move replaces one tag"
    p.add_tag(1, ("z",))
    assert 1 in ids("z") and 1 in ids("/a/b/f"), "Link adds a tag"
    p.remove_tag(1, ("z",))
    p.remove_tag(1, ("a", "b", "f"))
    assert ids(UNTAGGED) == {1, 3}, "last tag removed -> untagged class"
    p.move(3, (UNTAGGED,), ("q",))
    assert ids(UNTAGGED) == {1} and ids("q") == {3}, "drag out of the untagged class"
    for bad in [lambda: p.add_tag(3, ()), lambda: p.add_tag(3, ("a", "")),
                lambda: p.move(3, ("nope",), ("r",))]:
        try:
            bad()
            raise AssertionError("bad edit accepted")
        except (ValueError, KeyError):
            pass
    assert ids("r") == set(), "a refused move leaves no half edit"
    try:
        p.remove_tag(4, ("x", "tools"))
        raise AssertionError("operation resolved a case variant")
    except KeyError as e:
        assert "/x/Tools" in str(e), "a miss names the stored spelling"
    p.rename(p.find(("a", "b")), "B")
    assert ids("/a/B") == {0, 6} and p.find(("a", "b")) is None, "rename moves the subtree"
    p.reparent(p.find(("b", "a")), 0)  # b/a merges into a
    assert ids("/a/d") == {2} and p.find(("b", "a")) is None, "move folder merges same name"
    p.delete_resource(2)
    assert 2 not in ids("a") | ids(UNTAGGED), "delete source"
    p._ensure(("empty", "child"))
    assert p.cleanup_empty() >= 3, "empty tags removed (incl. b, a/d)"
    p.verify()
    a, aB = p.find(("a",)), p.find(("a", "B"))
    for bad in [lambda: p.reparent(a, aB), lambda: p.merge(a, a), lambda: p.merge(a, aB),
                lambda: p.merge(a, p.find((UNTAGGED,))), lambda: p.merge(a, 0)]:
        try:
            bad()
            raise AssertionError("bad merge or cycle accepted")
        except ValueError:
            pass
    p.verify()
    # moving a folder up onto its ancestor's name (x/x -> root, where x exists)
    q = Pool([[("x", "x", "x")], [("x", "x", "x", "y")], [("x",)]])
    q.reparent(q.find(("x", "x")), 0)
    q.verify()
    assert set(bits(q.query("/x/x"))) == {0, 1} and q.find(("x", "x", "x")) is None, "merge into ancestor"
    # Link folder, delete tag, Copy (new resource), trash and restore
    r = Pool([[("a", "b"), ("k",)], [("a", "b", "c")], [("a", "x")], [("k", "b", "z")]])
    ids = lambda q, pool=r: set(bits(pool.query(q)))
    r._ensure(("a", "b", "e"))  # an empty node travels with the link
    cp = r.link_folder(r.find(("a", "b")), r.find(("k",)))
    assert cp == r.find(("k", "b")) and ids("/k/b") == {0, 1, 3} and ids("/k/b/c") == {1}, "Link folder merges"
    assert ids("/a/b") == {0, 1} and r.find(("k", "b", "e")) is not None, "source stays; empty nodes linked"
    assert r.alive.bit_count() == 4, "Link folder duplicates no resource"
    for bad in [lambda: r.link_folder(r.find(("a",)), r.find(("a", "b"))),
                lambda: r.link_folder(r.find(("a",)), r.find(("a",))), lambda: r.link_folder(0, r.find(("k",))),
                lambda: r.delete_tag(0), lambda: r.copy(0, (UNTAGGED,))]:
        try:
            bad()
            raise AssertionError("bad link, delete or copy accepted")
        except ValueError:
            pass
    r.verify()
    r.delete_tag(r.find(("a",)))
    assert r.find(("a",)) is None and ids(UNTAGGED) == {2}, "delete tag: the last tag gone -> untagged"
    assert ids("/k/b/c") == {1} and r.alive.bit_count() == 4, "delete tag keeps other tags and every resource"
    j = r.copy(1, ("f",))
    assert ids("f") == {j} and r.res_nodes[j] == {r.find(("f",))} and ids("/k/b/c") == {1}, "Copy: destination only"
    assert r.copied_from[j] == 1, "Copy records its source"
    r.verify()
    r.delete_resource(3)
    r.delete_resource(j)
    assert 3 not in ids("k") and j not in ids("f"), "trash is out of every query"
    r._ensure(("m", "z"))
    r.merge(r.find(("k", "b")), r.find(("m",)))  # k/b/z merges into m/z
    r.delete_tag(r.find(("f",)))
    r.restore(3)
    r.restore(j)
    assert ids("/m/z") == {3} and j in ids(UNTAGGED), "restore follows merges, drops deleted nodes"
    try:
        r.restore(3)
        raise AssertionError("restored a resource that is not in the trash")
    except KeyError:
        pass
    r.verify()
    # subtree mode: listing once, edits act on every tag inside the viewed subtree
    s = Pool([[("a", "b", "c"), ("a", "b", "d"), ("k",)], [("a", "x")], [("a",)], [("k",)]])
    ids = lambda q, pool=s: set(bits(pool.query(q)))
    a = s.find(("a",))
    assert set(bits(s.listed(a))) == {2} and set(bits(s.listed(a, subtree=True))) == {0, 1, 2}, "subtree mode"
    assert len(s.tags_within(0, a)) == 2, "preview counts both tags under a"
    assert s.move_listed(0, a, ("z",)) == 2 and ids("z") == {0} and 0 not in ids("a") and 0 in ids("k"), \
        "subtree move replaces every tag inside the subtree, keeps the rest"
    assert s.move_listed(1, a, ("a", "x")) == 0 and ids("/a/x") == {1}, "subtree move onto its own tag keeps it"
    assert s.remove_listed(2, a) == 1 and ids(UNTAGGED) == {2}, "subtree remove: last tag -> untagged"
    for bad in [lambda: s.remove_listed(3, a), lambda: s.move_listed(0, 0, ("q",)),
                lambda: s.remove_listed(2, s.find((UNTAGGED,)))]:
        try:
            bad()
            raise AssertionError("bad subtree edit accepted")
        except (ValueError, KeyError):
            pass
    s.verify()
    # path.valid: normalization, refusals, legal punctuation, comma-separated queries
    assert parse_tag(" / a / Cafe\u0301 ") == ("a", "Caf\u00e9"), "NFC and trimmed edges"
    for bad in ["/a//b", "/", "/a/", "//repo", "//a/b", "-x", "/a/+1", "/a/*", "/a/b\nc", "/(untagged)/x", "(unplaced)", "", "a/b", "a/"]:
        try:
            parse_tag(bad)
            raise AssertionError(f"invalid tag accepted: {bad!r}")
        except ValueError:
            pass
    v = Pool([[("e-commerce",), ("C++",)], [("a,b",)], [("a",), ("b",)]])
    ids = lambda q, pool=v: set(bits(pool.query(q)))
    v.add_tag(2, ("c\u0301",))
    assert v.find(("\u0107",)) is not None, "add_tag stores the NFC form"
    for bad in [lambda: v.add_tag(0, ("-x",)), lambda: v.add_tag(0, ("*",)), lambda: v.rename(v.find(("a",)), "+a"),
                lambda: v.copy(0, ("x", "")), lambda: v.move(0, ("C++",), ("a\tb\n",))]:
        try:
            bad()
            raise AssertionError("invalid name accepted")
        except ValueError:
            pass
    assert ids("e-commerce") == {0} and ids("C++") == {0}, "- and + inside a name stay legal"
    assert ids("a\\,b") == {1} and ids(format_term((PLAIN, "a,b"))) == ids(format_term(("a,b",))) == {1}, "escaped comma is part of the name"
    assert ids("a, b") == ids("a b") == {2} and ids("a,-b") == set(), "comma separates terms"
    v.rename(v.find(("b",)), " B2 ")
    assert v.find(("B2",)) is not None, "rename stores the normalized name"
    v.verify()
    with tempfile.TemporaryDirectory() as d:  # import reports path.valid, never silently
        f = os.path.join(d, "x.jsonl")
        with open(f, "w", encoding="utf-8") as fh:
            for tags in (["/a//b", "/ok/x"], ["/ pad /x", "-neg", "Cafe\u0301", "a\nb"], ["e-commerce"], ["c/d", "/c/d"]):
                fh.write(json.dumps({"tags": tags}) + "\n")
        res, st, ex = load_jsonl(f)
        assert st["invalid_tags"] == 5 and "e-commerce" not in ex["path.valid"], "audit: path.valid"
        assert ("a", "b") in res[0] and ("pad", "x") in res[1] and (PLAIN, "Caf\u00e9") in res[1], "import normalizes"
        assert res[3] == [(PLAIN, "c/d"), ("c", "d")] and ex["path.kind"] == ["c/d"], \
            "import keeps `c/d` as one plain name and reports it"
        assert ex["pool.unplaced"] == ["line 3"] and not ex["path.escape"], "audit: plain tags only"
        assert repr("a\nb") in ex["path.valid"], "a control character is shown escaped"
    # keyword tiers and related levels, by hand
    kt = Pool([[("lang", "python"), ("project", "web")], [("lang", "rust"), ("a", "b", "python")],
               [("status", "draft")], []])
    assert kt.keyword_tiers() == {"lang": 1, "project": 1, "a": 1, "status": 1, "python": 2, "rust": 2,
                                  "web": 2, "b": 2, "draft": 2}, "tiers: shallowest position, listed once"
    lv = kt.keyword_levels("python")
    assert lv["python"] == ("include", 2) and lv["lang"] == ("related", 2) and lv["b"] == ("related", 1)
    assert lv["web"] == ("normal", 1) and lv["rust"] == ("normal", 1), "related: shares a path in the result"
    assert lv["status"] == ("dim", 0), "dim: count 0 in the result"
    lv = kt.keyword_levels("python -web")
    assert lv["web"] == ("exclude", 0) and lv["a"] == ("related", 1) and lv["lang"] == ("normal", 1), \
        "excludes do not make relations"
    lv = kt.keyword_levels("web, draft|rust")
    assert all(lv[k] == ("include", 0) for k in ("web", "draft", "rust")), "OR alternatives are selected too"
    assert all(l == "dim" for k, (l, _) in lv.items() if k not in ("web", "draft", "rust")), \
        "an empty result dims every other keyword"
    lv = kt.keyword_levels("/lang/python|status")
    assert lv["lang"] == ("normal", 1) and lv["python"] == ("normal", 1) and lv["rust"] == ("dim", 0), \
        "a rooted term selects no keyword"
    assert lv["status"] == ("include", 1) and lv["draft"] == ("related", 1), "its keyword alternative does"
    lv = kt.keyword_levels("web|draft")
    assert lv["web"][0] == lv["draft"][0] == "include" and lv["project"] == ("related", 1), "any include relates"
    assert lv["status"] == ("related", 1) and lv["lang"] == ("normal", 1), "a separate path is not related"
    kt.add_tag(3, ("misc",))
    kt.remove_tag(3, ("misc",))  # misc stays as an empty tag (pool.empty-tags)
    kt.rename(kt.find(("status",)), "state")
    assert kt.keyword_tiers()["misc"] == 1 and kt.keyword_levels("")["misc"] == ("dim", 0), "empty tag listed"
    assert "status" not in kt.keyword_levels("") and "status" not in kt.keyword_tiers(), "renamed away"
    # health, by hand
    h = Pool([[("topic", "dev", "Rust")], [("topic", "dev", "rust")], [("type", "note"), ("source", "web")],
              [("type", "notes"), ("source", "web")], [("topic", "status", "old"), ("status", "draft")],
              [("status", "draft"), ("a", "b", "c", "d")], []])
    h.add_tag(6, ("z",))  # the untagged node is now empty
    num, f = health(h, min_members=2, max_depth=3)
    assert set(f["view.health/near-duplicate"]) == {"Rust ~ rust", "note ~ notes"}, "health: near-duplicate"
    assert f["path.facet-roots"] == ["/topic/status"], "health: facet reuse"
    assert f["view.health/identical-members"] == ["/source/web = /type"], "health: one node per chain"
    assert set(f["view.health/single-member"]) == {"/topic/dev/Rust", "/topic/dev/rust", "/type/note", "/type/notes",
                                                   "/topic/status/old", "/a/b/c/d", "/z"}, "health: single-member"
    assert f["view.health/over-deep"] == ["/a/b/c/d"] and f["pool.empty-tags"] == [], "health: depth, empty"
    assert num["untagged"] == 0 and num["facet_roots"] == 6, "health: numbers"
    # node view, mixed selection, undo (view.child-rows, op.mixed-selection, op.node-link, op.undo)
    u = Pool([[("a",)], [("a", "b")], [("a", "b", "c")], [("k",)], [("a",), ("a", "c")]])
    ids = lambda q, pool=u: set(bits(pool.query(q)))
    a, ab, ac, k = u.find(("a",)), u.find(("a", "b")), u.find(("a", "c")), u.find(("k",))
    assert u.node_view(a) == ([ab, ac], [0, 4]), "child rows first, then direct members"
    assert u.node_view(a, subtree=True)[1] == [0, 1, 2, 4], "subtree mode lists every member once"
    start = u._state()
    assert u.batch("move", [ab], [0], a, k) == [] and ids("/k/b/c") == {2} and ids("k") == {0, 2, 1, 3}, \
        "batch move: the node moves as a folder, the resource moves from the node view"
    assert 0 not in ids("a") and ids("a") == {4}, "the moved resource left a, the rest stayed"
    u.undo()
    assert u._state() == start and ids("/a/b/c") == {2}, "one undo step restores the whole batch"
    assert u.batch("link", [ab], [4], a, k) == [] and ids("/k/b") == {1, 2} and ids("/a/b") == {1, 2}, \
        "a link on a node is Link folder: the subtree's shape under the target, source kept"
    assert u.res_nodes[1] == {ab, u.find(("k", "b"))} and k not in u.res_nodes[1], \
        "node link never flattens into giving members the target tag"
    assert 4 in ids("k") and 4 in ids("a"), "the resource in the batch gained the target tag"
    u.undo()
    assert u.batch("remove", [ac], [0, 4], a, subtree=True) == [] and ids(UNTAGGED) == {0, 4}, \
        "subtree remove: a tag under a selected node is left to the node; nothing else remains"
    u.undo()
    assert u.batch("remove", [ab], [2], a, subtree=True) == [2] and ids(UNTAGGED) == {1, 2}, \
        "a resource whose every tag sits under a selected node is skipped and reported"
    u.undo()
    assert u._state() == start, "undo restores the exact state"
    for bad in [lambda: u.batch("move", [a, ab], [], 0, k), lambda: u.batch("move", [ab], [3], a, k),
                lambda: u.batch("move", [ab], [0], a, ab)]:
        try:
            bad()
            raise AssertionError("bad batch accepted")
        except (ValueError, KeyError):
            pass
    assert u._state() == start and u.steps == [], "a refused batch leaves no half edit and no step"
    u.do(u.add_tag, 3, ("z",))
    u.add_tag(3, ("y",))  # a change outside the undo history (another client)
    try:
        u.undo()
        raise AssertionError("undo overwrote a newer change")
    except ValueError:
        pass
    assert 3 in ids("y") and 3 in ids("z"), "a refused undo changes nothing"
    u.verify()

    # stale saved query, clean-up under a filter (view.saved-query, op.cleanup-empty)
    v = Pool([[("sw", "tools")], [("dev", "tools")]])
    ids = lambda q, pool=v: set(bits(pool.query(q)))
    assert ids("tools -dev") == {0} and v.term("dev")
    v.rename(v.find(("dev",)), "code")
    assert ids("tools -dev") == {0, 1} and not v.term("dev"), \
        "a stale exclude matches more, not less: only the term that names nothing shows it"
    v._ensure(("plan", "later"))
    shown = v.query("sw")
    assert v.cleanup_empty() == 2 and v.find(("code", "tools")) and not v.sub[v.find(("code",))] & shown, \
        "clean-up drops the empty branch and keeps a node the filter hides"
    v.verify()

    # plain tags and path tags (path.kind, pool.unplaced, op.rename-keyword, op.convert)
    assert parse_tag("rust") == (PLAIN, "rust") and parse_tag("/rust") == ("rust",), "the leading / decides the kind"
    assert parse_tag("a\\/b") == (PLAIN, "a/b") and parse_tag("\\/etc") == (PLAIN, "/etc"), "one name with a slash"
    for t in ("rust", "/rust", "/a/I\\/O", "\\/etc", "a\\/b"):
        assert format_path(parse_tag(t)) == t, "both kinds round-trip"
    for bad in (lambda: parse_tag("a/b"), lambda: Pool([]).query("a/b")):
        try:
            bad()
            raise AssertionError("a/b without a leading / accepted")
        except ValueError as e:
            assert "/a/b " in str(e) and "a\\/b" in str(e), "the refusal offers both kinds"
    P = [["rust", "/lang/rust"], ["rust"], ["/dev/tools"], ["/home/tools/saw", "repo"], [], ["/rust"], ["Tools"]]
    w = Pool([[parse_tag(t) for t in x] for x in P])
    ids = lambda q, pool=w: set(bits(pool.query(q)))
    tags = lambda i, pool=w: {format_path(pool.path(x)) for x in pool.res_nodes[i]}
    assert ids("rust") == {0, 1, 5} and ids("/rust") == {5}, "one keyword, two tags"
    assert ids("*/rust") == {0, 5} and ids("rust -*/rust") == {1}, "a fragment sees path tags only"
    assert ids(UNPLACED) == {1, 4, 6} and ids("(unplaced) -(untagged)") == {1, 6}, "unplaced includes untagged"
    assert [w.seg[c] for c in w.node_view(0)[0]] == ["dev", "home", "lang", "rust"], "the tree holds path tags only"
    assert not any("repo" in x or "Tools" in x for x in tree_lines(w)), "no plain tag in the tree"
    assert w.listed(0) == w.listed(0, subtree=True) == w.alive, "no place selected: no place filter, in both modes"
    assert w.keyword_tiers() == {"rust": 0, "tools": 0, "repo": 0, "dev": 1, "home": 1, "lang": 1, "saw": 3}
    assert w.both_kinds() == {"rust", "tools"}, "level 0 marks what is also in the tree"
    lv = w.keyword_levels("repo")
    assert lv["repo"] == ("include", 1) and lv["home"] == lv["tools"] == ("normal", 1), "a plain tag relates nothing"
    assert pivot(w, "rust")[1] == {"": 2, "/lang": 1, "/": 1} and facets(w, w.alive, 1)["repo"] == 1
    num, f = health(w)
    assert f["view.health/both-kinds"] == ["/lang/rust = /rust = rust", "/dev/tools = /home/tools = Tools"]
    assert f["path.facet-roots"] == ["/lang/rust"], "facet reuse is about path tags"
    assert num["plain_only"] == 2 and num["plain_tags"] == 3 and num["facet_roots"] == 4, "health: plain numbers"
    un, plain = w.find((UNTAGGED,)), w.find((PLAIN, "rust"))
    dev = w.find(("dev",))
    start = w._state()
    for bad in [lambda: w.reparent(plain, dev), lambda: w.link_folder(plain, dev), lambda: w.reparent(dev, plain),
                lambda: w.link_folder(dev, plain), lambda: w.merge(plain, dev), lambda: w.merge(dev, plain),
                lambda: w.move(1, (PLAIN, "rust"), ("dev",)), lambda: w.move(2, ("dev", "tools"), (PLAIN, "x")),
                lambda: w.batch("remove", [], [1], 0, subtree=True), lambda: w.batch("move", [], [1], 0, dev),
                lambda: w.batch("link", [], [1], dev, plain), lambda: w.convert(un), lambda: w.convert(plain),
                lambda: w.convert(dev), lambda: w.convert(plain, (PLAIN, "x")), lambda: w.convert(0),
                lambda: w.rename_keyword("rust", "-x"), lambda: w.rename_keyword("rust", UNPLACED),
                lambda: w.rename_keyword("nope", "x"), lambda: parse_name("/a/b"), lambda: w.rename(w.parent[plain], "x"),
                lambda: w.delete_tag(w.parent[plain])]:
        try:
            bad()
            raise AssertionError("bad plain-tag edit accepted")
        except (ValueError, KeyError):
            pass
    assert w._state() == start, "refusals change nothing"
    assert w.batch("link", [], [1, 4], 0, dev) == [] and tags(1) == {"rust", "/dev"} and tags(4) == {"/dev"}, \
        "placing an unplaced resource is a Link: the plain tag stays"
    w.undo()
    w.do(w.rename, w.find(("lang", "rust")), "Rust2")
    assert tags(0) == {"rust", "/lang/Rust2"} and tags(5) == {"/rust"}, "a rename in the tree touches one node"
    w.undo()
    assert w.keyword_tags("tools") == (["/dev/tools", "/home/tools", "Tools"], 3), "the count shown first"
    w.do(w.rename_keyword, "tools", parse_name("I\\/O"))
    assert (tags(2), tags(3), tags(6)) == ({"/dev/I\\/O"}, {"/home/I\\/O/saw", "repo"}, {"I\\/O"}), \
        "a keyword rename reaches every place, homonyms and the plain tag"
    w.undo()
    assert w._state() == start, "a keyword rename is one undo step"
    w.rename_keyword("dev", "home")
    assert ids("/home/tools") == {2, 3} and w.find(("dev",)) is None, "names that meet merge"
    w._load(start)
    w.convert(plain, ("lang", "rust"))
    assert tags(0) == {"/lang/rust"} and tags(1) == {"/lang/rust"} and w.find((PLAIN, "rust")) is None, \
        "convert to a path merges into the existing one"
    w.convert(w.find(("lang", "rust")))
    assert tags(1) == {"rust"} and 1 not in ids("lang") and w.find(("lang",)), "convert to plain drops the ancestors"
    w.verify()
    for name in RESERVED:  # legal below the first segment, so a move or link must not lift it to the root
        d = Pool([[("a", name)], [("b",)]])
        for bad in (d.reparent, d.link_folder):
            try:
                bad(d.find(("a", name)), 0)
                raise AssertionError("a reserved name became a first segment")
            except ValueError:
                d.verify()
    box = Pool([[], [], [("k",)]])
    assert box.batch("move", [], [0, 1], box.find((UNTAGGED,)), box.find(("k",))) == [], "a batch out of the inbox"
    assert set(bits(box.query("/k"))) == {0, 1, 2} and box.query(UNTAGGED) == 0, "every one left the inbox"
    box.verify()
    cs = Pool([[("Rust",)], [("rust",)], [(PLAIN, "RUST")]], case_sensitive=True)
    cs.rename_keyword("Rust", "go")
    assert set(bits(cs.query("go"))) == {0} and set(bits(cs.query("rust"))) == {1}, "case switch on: exact spelling"



def selftest(args):
    rnd = random.Random(args.seed)
    check_known()
    rows = synth(args.n, rnd)
    parsed = [strip_ancestors({parse_path(t) for t in r}) for r in rows]
    for r in rows:
        for t in r:
            assert format_path(parse_path(t)) == t, f"escape round trip {t!r}"
    stats = Counter()
    for cs in (False, True):
        t0 = time.perf_counter()
        pool = Pool(parsed, case_sensitive=cs)
        build = time.perf_counter() - t0
        pool.verify()
        brute = Brute(pool)
        qt = []
        for q in gen_queries(pool, rnd, args.queries):
            t0 = time.perf_counter()
            got = pool.query(q)
            qt.append(time.perf_counter() - t0)
            assert got == brute.query(q), f"query mismatch (case_sensitive={cs}): {q}"
            assert pool.keyword_levels(q) == brute.levels(q), f"levels mismatch: {q}"
            stats["queries"] += 1
        assert pool.keyword_tiers() == brute.tiers(), "tiers mismatch"
        ops = ["move", "link", "remove", "rename", "rename_keyword", "convert", "reparent", "merge", "delete", "cleanup",
               "delete_tag", "link_folder", "copy", "restore", "move_listed", "remove_listed", "batch", "undo"]
        for step in range(args.ops):
            op = rnd.choice(ops)
            live = [i for i in range(pool.n) if pool.alive >> i & 1]
            nodes = [nd for nd in pool.live_nodes()[1:] if not pool._reserved(nd)]
            i = rnd.choice(live)
            tagged = [pool.path(nd) for nd in pool.res_nodes[i] if not pool._reserved(nd)]
            new = (rnd.choice(ROOTS), rnd.choice(VOCAB)) if rnd.random() < 0.8 else (PLAIN, rnd.choice(VOCAB))

            def replaced(sub):
                """Every resource's tags and every tag of the pool, with `sub` applied to each tag."""
                rows = [{sub(pool.path(nd)) for nd in x} for x in pool.res_nodes]
                tags = {sub(pool.path(nd)) for nd in nodes}
                return rows, {p[:k] for p in tags for k in range(1 + (p[0] == PLAIN), len(p) + 1)}

            def now():
                return ([{pool.path(nd) for nd in x} for x in pool.res_nodes],
                        {pool.path(nd) for nd in pool.live_nodes()[1:] if not pool._reserved(nd)})

            listed_at = [nd for nd in nodes if pool.sub[nd] >> i & 1]
            def act():
                if op == "move" and tagged:
                    pool.move(i, rnd.choice(tagged), new)
                elif op == "link":
                    pool.add_tag(i, new)
                elif op == "remove" and tagged:
                    pool.remove_tag(i, rnd.choice(tagged))
                elif op == "rename" and nodes:
                    pool.rename(rnd.choice(nodes), rnd.choice(VOCAB))
                elif op == "rename_keyword" and nodes:
                    k, name = pool.seg[rnd.choice(nodes)], rnd.choice(VOCAB)
                    want = replaced(lambda p: p if p == (UNTAGGED,) else
                                    tuple(name if s and pool.fold(s) == pool.fold(k) else s for s in p))
                    pool.rename_keyword(k, name)
                    assert now() == want, f"rename_keyword {k!r} -> {name!r} is not the replacement in every tag"
                elif op == "convert" and nodes:
                    leaf = rnd.choice([nd for nd in nodes if not pool.children[nd]])
                    a = pool.path(leaf)
                    b = (rnd.choice(ROOTS), rnd.choice(VOCAB)) if a[0] == PLAIN else (PLAIN, a[-1])
                    want = replaced(lambda p: b if p == a else p)
                    want[1].update(a[:k] for k in range(1, len(a)) if a[0] != PLAIN)  # the parents stay
                    pool.convert(leaf, b if a[0] == PLAIN else None)
                    assert now() == want, f"convert {a} -> {b} is not the replacement on every resource"
                elif op == "reparent" and nodes:
                    pool.reparent(rnd.choice(nodes), rnd.choice([0] + nodes))
                elif op == "merge" and nodes:
                    pool.merge(rnd.choice(nodes), rnd.choice(nodes))
                elif op == "delete" and len(live) > 1:
                    pool.delete_resource(i)
                elif op == "cleanup":
                    pool.cleanup_empty()
                elif op == "delete_tag" and nodes:
                    pool.delete_tag(rnd.choice(nodes))
                elif op == "link_folder" and nodes:
                    pool.link_folder(rnd.choice(nodes), rnd.choice([0] + nodes))
                elif op == "copy":
                    pool.copy(i, new)
                elif op == "move_listed" and listed_at:
                    pool.move_listed(i, rnd.choice(listed_at), new)
                elif op == "remove_listed" and listed_at:
                    pool.remove_listed(i, rnd.choice(listed_at))
                elif op == "restore" and pool.trash:
                    pool.restore(rnd.choice(sorted(pool.trash)))
                elif op == "batch" and nodes:
                    at = rnd.choice([0] + nodes)
                    kids = [c for c in pool.children[at].values() if not pool._reserved(c)]
                    sel = rnd.sample(kids, min(len(kids), 2))
                    res = sorted(bits(pool.listed(at, sub := rnd.random() < 0.5)))[:3]
                    kind = rnd.choice(["move", "link", "remove"])
                    pool.batch(kind, sel, res, at, None if kind == "remove" else rnd.choice(nodes), sub)
                    return "step"
                else:
                    return None
                return "op"

            if op == "undo" and pool.steps:
                pool.undo()
                pool.verify()
                brute = Brute(pool)
                for q in gen_queries(pool, rnd, 5):
                    assert pool.query(q) == brute.query(q), f"query mismatch after undo: {q}"
                stats["undo"] += 1
                continue
            before = pool._state()
            try:
                kind = pool.do(act)
            except (ValueError, KeyError):
                assert pool._state() == before, f"refused {op} left a half edit"
                stats["refused"] += 1  # cycles and reserved nodes are refused by design
                continue
            if kind != "op":
                pool.steps.pop()  # no edit, or the batch already recorded its own step
            if kind is None:
                continue
            pool.verify()
            stats[op] += 1
            if step % 20 == 0:
                brute = Brute(pool)
                for q in gen_queries(pool, rnd, 20):
                    assert pool.query(q) == brute.query(q), f"query mismatch after {op}: {q}"
                    assert pool.keyword_levels(q) == brute.levels(q), f"levels after {op}: {q}"
                    stats["queries"] += 1
                assert pool.keyword_tiers() == brute.tiers(), f"tiers mismatch after {op}"
        stats[f"build_ms_{'cs' if cs else 'ci'}"] = round(build * 1000, 1)
        stats[f"query_median_ms_{'cs' if cs else 'ci'}"] = round(statistics.median(qt) * 1000, 4)
    print(f"selftest: PASS (hand-written checks; {args.n} synthetic resources, both case modes)")
    for k, v in sorted(stats.items()):
        print(f"- {k}: {v}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("selftest", help="synthetic checks against brute force and full recomputation")
    s.add_argument("--n", type=int, default=2000)
    s.add_argument("--seed", type=int, default=36)
    s.add_argument("--queries", type=int, default=500)
    s.add_argument("--ops", type=int, default=200)
    a = sp.add_parser("audit", help="health report for a JSONL tag export")
    a.add_argument("file")
    a.add_argument("--case-sensitive", action="store_true")
    a.add_argument("--min-members", type=int, default=2, help="identical-member groups: smallest set")
    a.add_argument("--max-depth", type=int, default=6, help="over-deep: leaf depth limit")
    a.add_argument("--examples", type=int, default=5)
    a.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        return selftest(args) if args.cmd == "selftest" else audit(args)
    except AssertionError as e:
        print(f"{args.cmd}: FAIL {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
