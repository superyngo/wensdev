#!/usr/bin/env python3
"""Lays down the repo-guides skeleton (procedures.md §Initialize) for a `dev` or `ops` repo:
CONTEXT.md, AGENTS.md, CLAUDE.md, CHANGELOG.md, the profile's folders with a stub README each,
docs/note/ in every profile, docs/tmp/.gitkeep, scripts/README.md, the BACKLOG, and (with --vcs git) .gitignore.
Create-if-absent: an existing file is left untouched and listed as
skipped, so running this again on an already-initialized repo creates nothing.

Reads this skill's own references/ at run time (templates.md markers, versions and pinned-rule text, the
profile's MUST rules and Layout table) — nothing here is a copy of their text.

Usage: uv run --python 3.14 python3 skeleton.py <repo> --profile dev|ops [--vcs git|none]
"""
import argparse
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
MARKER = re.compile(r"<!--\s*repo-guides template ([a-z0-9-]+) v(\d+)\s*-->")
MUST_ID = re.compile(r"^\|\s*`([a-z]+\.[a-z-]+)`\s*\|\s*MUST\s*\|", re.M)


def current_version():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version:\s*"([\d.]+)"', text).group(1)


def template_versions():
    text = (SKILL / "references/templates.md").read_text(encoding="utf-8")
    return dict(MARKER.findall(text))


def must_ids(path):
    return MUST_ID.findall(path.read_text(encoding="utf-8"))


def template_pins():
    """{id: text} from the `- `id` — text` lines of templates.md's instructions template."""
    text = (SKILL / "references/templates.md").read_text(encoding="utf-8")
    block = text.split("repo-guides template instructions v")[1].split("```")[0]
    return dict(re.findall(r"^- `([a-z]+\.[a-z-]+)` — (.+)$", block, re.M))


def conflict_line():
    """The instructions template's user-level-instructions precedence sentence, verbatim."""
    text = (SKILL / "references/templates.md").read_text(encoding="utf-8")
    block = text.split("repo-guides template instructions v")[1].split("## Pinned")[0]
    return re.search(r"^User-level instructions win.*?applies\.$", block, re.M | re.S).group(0)


def profile_rules(profile):
    """{id: Rule column} for the MUST rows of the profile's Conduct table, in the template's form."""
    text = (SKILL / f"references/profiles/{profile}.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\|\s*`([a-z]+\.[a-z-]+)`\s*\|\s*MUST\s*\|\s*([^|]+?)\s*\|", text, re.M)
    return {rid: rule[0].lower() + rule[1:].rstrip(".") + "." for rid, rule in rows}


def layout_rows(profile):
    """[Folder, Class, Holds] rows from the profile's `## Layout` table."""
    text = (SKILL / f"references/profiles/{profile}.md").read_text(encoding="utf-8")
    section = text.split("## Layout")[1].split("## Conduct")[0]
    rows = []
    for line in section.splitlines():
        line = line.strip()
        if not line.startswith("|") or set(line) <= set("|- "):
            continue
        cells = [c.strip().strip("`") for c in line.strip("|").split("|")]
        if cells[0] != "Folder":
            rows.append(cells)
    return rows


def write_if_absent(path, content, created, skipped):
    if path.exists():
        skipped.append(str(path))
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    created.append(str(path))


def canon(cls):
    return {"Living canonical": "Yes", "Living tracker": "No, live state"}.get(
        cls, "No, historical" if cls in ("Working record", "Decision") else "No")


def main(repo, profile, vcs="git"):
    version = current_version()
    tmpl = template_versions()
    created, skipped = [], []

    core_musts = must_ids(SKILL / "references/core/conduct.md")
    prof_musts = must_ids(SKILL / f"references/profiles/{profile}.md")

    folders, backlog_rel = [], "plan/BACKLOG.md"
    for folder, cls, holds in layout_rows(profile):
        if "optional" in holds.lower() or "<" in folder:
            continue  # service-inbox/ (ops, optional), plan/<ROLL-UP>.md (a pattern, not a file)
        if folder.endswith("BACKLOG.md"):
            backlog_rel = folder
            continue
        folders.append((folder.rstrip("/"), cls, holds))
    # Never mapped away by any profile (profiles/README.md §File contract); not in a Layout table.
    folders.append(("adr", "Decision", "Decisions expensive to reverse, never edited, only superseded."))
    folders.append(("memo", "Human-owned", "The human's notes; not canonical, agents write only on request."))
    if "note" not in [n for n, _, _ in folders]:  # dev lists note/ as optional; it is laid down anyway
        folders.append(("note", "Living canonical", "Topic knowledge true beyond this repo; each note ends with `## Cases`."))

    for name, cls, holds in folders:
        title = name.replace("-", " ").title()
        if name == "adr":
            body = f"# Decisions\n\n{holds}\n\n| # | Decision | Status |\n|---|---|---|\n"
        elif name == "note":
            body = f"# Notes\n\n{holds}\n\n| Note | Topic |\n|---|---|\n"
        else:
            body = f"# {title}\n\n{holds}\n\n## In progress\n\n(none yet)\n"
        write_if_absent(repo / "docs" / name / "README.md", body, created, skipped)

    backlog_body = (
        "# Backlog\nStatus: In progress\n\n## Open\n"
        "| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |\n"
        "|---|---|---|---|---|---|---|---|\n\n## Pending verification\n"
        "| Item | Closed by | Verifies when | Fallback |\n|---|---|---|---|\n\n"
        "## Awaiting external\n| Item | Blocked on | Ready when |\n|---|---|---|\n\n"
        "## Watching\n| Item | Why not now | Trigger | Re-read |\n|---|---|---|---|\n\n"
        "## Done\n| ID | Finding | Closed by |\n|---|---|---|\n")
    write_if_absent(repo / "docs/tmp/.gitkeep", "", created, skipped)
    write_if_absent(repo / "scripts/README.md",
                     "# Scripts\n\nReusable tools (`docs.tools`). Each opens with a header: purpose, usage, what it\n"
                     "writes, callers. A tool run from outside the repo lists its caller here; callers use the\n"
                     "absolute path.\n\n| Tool | Purpose | Called by |\n|---|---|---|\n", created, skipped)
    write_if_absent(repo / "docs" / backlog_rel,
                     f"<!-- repo-guides template backlog v{tmpl['backlog']} @{version} -->\n" + backlog_body,
                     created, skipped)

    rows = [f"| `docs/{n}/` | {h} | {canon(c)} | {c} |" for n, c, h in folders]
    rows.append(f"| `docs/{backlog_rel}` | The one open-work tracker | No, live state | Living tracker |")
    rows.append("| `docs/tmp/` | Scratch; `<agent>-scratch/` gitignored (git); `snapshots/` task snapshots | No | Scratch |")
    rows.append("| [`scripts/`](scripts/README.md) | Reusable tools, each with a header | Yes, for what it runs | Living canonical |")
    context = (
        f"<!-- repo-guides template context v{tmpl['context']} @{version} -->\n"
        "# CONTEXT\n\n"
        "Entry point for all documentation. Root files (`README.md`, `CHANGELOG.md`, `LICENSE`) stay\n"
        "at the root; everything else lives under `docs/`.\n\n"
        f"Guide: repo-guides {version}\n"
        f"Profile: {profile}\n"
        f"VCS: {vcs}\n\n"
        "| Folder | Holds | Canonical? | Lifecycle |\n|---|---|---|---|\n" + "\n".join(rows) + "\n\n"
        "## Skills\n\n"
        "Read the matching skill's `SKILL.md` when what the owner says matches a row.\n\n"
        "### Repo skills\n\n"
        "| Skill | Owner says (examples) | Runs on its own when |\n|---|---|---|\n\n"
        "### Installed skills\n\n"
        "| Skill | Source (repo, path, pinned ref) | Installed | License | Requires |\n|---|---|---|---|---|\n\n"
        "## Reading order\n\n"
        "1. [`docs/reference/glossary.md`](docs/reference/glossary.md)\n"
        "2. [`docs/reference/README.md`](docs/reference/README.md)\n"
        "3. [`docs/adr/README.md`](docs/adr/README.md)\n"
        f"4. `CHANGELOG.md`, then [`docs/{backlog_rel}`](docs/{backlog_rel})\n")
    write_if_absent(repo / "CONTEXT.md", context, created, skipped)

    core_text, prof_text = template_pins(), profile_rules(profile)
    pins = [f"- `{rid}` — {core_text[rid]}" for rid in core_musts]
    pins += [f"- `{rid}` — {prof_text[rid]}" for rid in prof_musts]
    agents = (
        f"<!-- repo-guides template instructions v{tmpl['instructions']} @{version} -->\n"
        "# AGENTS\n\n"
        f"Start at [CONTEXT.md](CONTEXT.md). Guide: repo-guides {version}, Profile: {profile}.\n"
        f"Follow the conduct of that profile (`repo-guides` skill, references/profiles/{profile}.md).\n"
        f"{conflict_line()}\n\n"
        "## Pinned MUST rules\n\n" + "\n".join(pins) + "\n\n"
        "## This repo\n\n"
        "- <repo rule, one line, linking docs/reference/… or docs/adr/…>\n")
    write_if_absent(repo / "AGENTS.md", agents, created, skipped)
    write_if_absent(repo / "CLAUDE.md", "@AGENTS.md\n", created, skipped)
    write_if_absent(repo / "CHANGELOG.md", "# Changelog\n\n## [Unreleased]\n", created, skipped)
    write_if_absent(repo / "docs/reference/glossary.md",
                     "# Glossary\n\nTerms for this repo's own domain vocabulary.\n", created, skipped)

    gi, line = repo / ".gitignore", "docs/tmp/*-scratch/"
    if vcs == "none":
        pass  # no VCS: nothing to ignore (docs.tmp)
    elif gi.exists():
        text = gi.read_text(encoding="utf-8")
        if line in text.splitlines():
            skipped.append(str(gi))
        else:
            gi.write_text(text.rstrip("\n") + f"\n{line}\n", encoding="utf-8")
            created.append(f"{gi} (appended)")
    else:
        gi.write_text(line + "\n", encoding="utf-8")
        created.append(str(gi))

    print(f"created: {len(created)}")
    for c in created:
        print(f"  + {c}")
    print(f"skipped (already present): {len(skipped)}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo", type=Path)
    ap.add_argument("--profile", required=True, choices=["dev", "ops", "nest"])
    ap.add_argument("--vcs", choices=["git", "none"],
                    help="from the survey (docs.vcs); default: an existing CONTEXT.md's VCS: line, else git")
    args = ap.parse_args()
    if args.profile == "nest":
        print("nest is not laid out by this script: its areas/, NOW.md, and incubator/ shape is "
              "built from one real repo's practice (profiles/README.md §Adding a profile), and "
              "~/wenest, the one nest repo, already exists. See references/profiles/nest.md.")
        sys.exit(1)
    repo = args.repo.resolve()
    vcs = args.vcs
    if vcs is None:
        ctx = repo / "CONTEXT.md"
        m = ctx.is_file() and re.search(r"^VCS:\s*(git|none)\s*$", ctx.read_text(encoding="utf-8"), re.M)
        vcs = m.group(1) if m else "git"
    sys.exit(main(repo, args.profile, vcs))
