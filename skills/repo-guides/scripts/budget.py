#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# ///
"""Context budget report (procedures.md §Documentation audit): what an agent reads at a cold start in
a repo-guides repo, file by file, following root CONTEXT.md `## Reading order`, plus CONTEXT.md and the
instruction file. For each file: full bytes, the bytes the reading order asks for (an item naming
"three most recent" days reads only those `### YYYY-MM-DD` days, released sections included; one naming
"above `## Done`" reads the file up to that heading), and ~tokens (bytes / 4).

Flags, each a defect: Done rows over 10 (`docs.backlog-archive`), `## [Unreleased]` days older than
90 days in a changelog with no released section (`docs.changelog-window`), a `CHANGELOG.md` of over
16,000 bytes and three days that the reading order asks for whole, a reading-order link that does not
resolve, no `## Reading order`.

Read-only; writes nothing. Exit 0 with the report, 2 when <repo>/CONTEXT.md is missing.

Usage: uv run --no-python-downloads budget.py <repo> [--today YYYY-MM-DD]
"""
import argparse
import re
import sys
from datetime import date, timedelta
from pathlib import Path

DONE_MAX, WINDOW_DAYS, DAYS_READ, WHOLE_MAX = 10, 90, 3, 16000
# A link target, or a backticked .md path that is not link text.
TARGET = re.compile(r"\]\(([^)#\s]+)|`([^`\s]+\.md)`(?![^\[\]]*\]\()")
DAY = re.compile(r"^### (\d{4}-\d{2}-\d{2})\s*$", re.M)
RELEASED = re.compile(r"^## \[v?\d+\.\d+\.\d+\]", re.M)


def section(text, heading):
    """Body of `## <heading>` up to the next `## `, or None."""
    m = re.search(rf"^## {re.escape(heading)}\s*$", text, re.M)
    if not m:
        return None
    end = re.search(r"^## ", text[m.end():], re.M)
    return text[m.end():m.end() + end.start()] if end else text[m.end():]


def days(text):
    """[(date, bytes)] for each `### YYYY-MM-DD` under `## [Unreleased]`."""
    body = section(text, "[Unreleased]") or ""
    heads = list(DAY.finditer(body))
    ends = [h.start() for h in heads[1:]] + [len(body)]
    return [(date.fromisoformat(h.group(1)), len(body[h.start():e].encode("utf-8")))
            for h, e in zip(heads, ends)]


def recent_days(text):
    """Bytes of each of the DAYS_READ latest days in the whole file; a date in two sections is one day."""
    sizes = {}
    for part in re.split(r"^(?=## )", text, flags=re.M):
        heads = list(DAY.finditer(part))
        for h, end in zip(heads, [n.start() for n in heads[1:]] + [len(part)]):
            sizes[h.group(1)] = sizes.get(h.group(1), 0) + len(part[h.start():end].encode("utf-8"))
    return [sizes[d] for d in sorted(sizes, reverse=True)[:DAYS_READ]]


def done_rows(text):
    body = section(text, "Done")
    if body is None:
        return None
    rows = [l for l in body.splitlines() if l.startswith("|")]
    return max(len(rows) - 2, 0)  # header and separator


def main(repo, today):
    ctx = repo / "CONTEXT.md"
    if not ctx.is_file():
        print(f"no CONTEXT.md in {repo}", file=sys.stderr)
        return 2
    ctx_text = ctx.read_text(encoding="utf-8")
    flags = []
    order = section(ctx_text, "Reading order")
    if order is None:
        flags.append("CONTEXT.md has no `## Reading order` (docs.entry)")
        order = ""

    items = [("CONTEXT.md", "")]
    agents, claude = repo / "AGENTS.md", repo / "CLAUDE.md"
    if agents.is_file():
        items.append(("AGENTS.md", ""))
    if claude.is_file() and claude.read_text(encoding="utf-8").strip() != "@AGENTS.md":
        items.append(("CLAUDE.md", ""))
    for line in re.split(r"\n(?=\s*\d+\.)", order):  # one numbered item, continuation lines included
        for target in [a or b for a, b in TARGET.findall(line)]:
            if target not in [p for p, _ in items]:
                items.append((target, line))

    rows, total_full, total_read = [], 0, 0
    for rel, line in items:
        path = repo / rel
        if not path.is_file():
            flags.append(f"reading order names `{rel}`, which does not resolve")
            continue
        text = path.read_text(encoding="utf-8")
        full = len(text.encode("utf-8"))
        read, note = full, ""
        segment = line.split(f"`{rel}`")[-1].split(f"({rel})")[-1] if line else ""
        segment = re.split(r"\]\(|`[^`]+\.md`", segment)[0] if segment else ""
        if "most recent" in segment:
            recent = recent_days(text)
            read, note = sum(recent), f"{len(recent)} latest days"
        elif "above `## Done`" in segment and "## Done" in text:
            read, note = len(text.split("\n## Done", 1)[0].encode("utf-8")), "above Done"
        if path.name == "CHANGELOG.md" and not note and full > WHOLE_MAX and len(set(DAY.findall(text))) > DAYS_READ:
            flags.append(f"`{rel}` is read whole, ~{full // 4} tokens; name its three most recent days in the "
                         "reading order (templates `context`)")
        rows.append((rel, full, read, note))
        total_full += full
        total_read += read

        n = done_rows(text)
        if n is not None and n > DONE_MAX:
            flags.append(f"`{rel}` Done holds {n} rows, over {DONE_MAX} (docs.backlog-archive)")
        if DAY.search(text) and not RELEASED.search(text):
            old = [d for d, _ in days(text) if d < today - timedelta(days=WINDOW_DAYS)]
            if old:
                flags.append(f"`{rel}` has {len(old)} `## [Unreleased]` days older than {WINDOW_DAYS} days, "
                             f"oldest {min(old)} (docs.changelog-window)")

    width = max([len(r[0]) for r in rows] + [len("Total")])
    print(f"Context budget: {repo} ({today})\n")
    print(f"{'File':<{width}}  {'Bytes':>8}  {'Read':>8}  {'~Tokens':>8}  Read part")
    for rel, full, read, note in rows:
        print(f"{rel:<{width}}  {full:>8}  {read:>8}  {read // 4:>8}  {note or 'whole file'}")
    print(f"{'Total':<{width}}  {total_full:>8}  {total_read:>8}  {total_read // 4:>8}")
    print("\nFlags:" + ("".join(f"\n- {f}" for f in flags) if flags else " none"))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("repo", type=Path)
    ap.add_argument("--today", type=date.fromisoformat, default=date.today())
    a = ap.parse_args()
    sys.exit(main(a.repo.resolve(), a.today))
