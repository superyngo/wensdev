#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# ///
"""Lays down the repo-guides skeleton (procedures.md §Initialize) for a `dev`, `ops`, or `work` repo:
CONTEXT.md, AGENTS.md, CLAUDE.md, CHANGELOG.md, the profile's folders with a stub README each,
docs/note/ in every profile, docs/tmp/.gitkeep, scripts/README.md, the BACKLOG, and (with --vcs git) .gitignore.
`work` lays down the dev folder set for work on the base itself, plus NOW.md, service-inbox/,
docs/log/, docs/reference/projects/, projects/README.md (incubation), the seeded playbooks,
docs/reference/resources/, and docs/reference/security.md; its BACKLOG gains a Project column.
Create-if-absent: an existing file is left untouched and listed as
skipped, so running this again on an already-initialized repo creates nothing.

Reads this skill's own references/ at run time (templates.md markers, versions and pinned-rule text, the
profile's MUST rules and Layout table) — nothing here is a copy of their text.

Usage: uv run --no-python-downloads skeleton.py <repo> --profile dev|ops|work [--vcs git|none]
"""
import argparse
import re
import sys
from datetime import date, timedelta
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


def template_body(name, version):
    """The fenced body of templates.md's `name` template, its marker stamped with @version."""
    text = (SKILL / "references/templates.md").read_text(encoding="utf-8")
    body = re.search(r"```markdown\n(<!-- repo-guides template " + name + r" v\d+) -->\n(.*?)\n```", text, re.S)
    return f"{body.group(1)} @{version} -->\n{body.group(2)}\n"


def playbook_seeds():
    """{type: [stage, ...]} from the seed-stage table after the playbook template."""
    text = (SKILL / "references/templates.md").read_text(encoding="utf-8")
    block = text.split("Seed stages")[1].split("\n## ")[0]
    return {t: [x.strip() for x in st.split(";")] for t, st in re.findall(r"^\| `([a-z-]+)` \| (.+?) \|$", block, re.M)}


def conflict_line():
    """The instructions template's user-level-instructions precedence sentence, verbatim."""
    text = (SKILL / "references/templates.md").read_text(encoding="utf-8")
    block = text.split("repo-guides template instructions v")[1].split("## Pinned")[0]
    return re.search(r"^User-level instructions win.*?applies\.$", block, re.M | re.S).group(0)


def host_index_line():
    """The instructions template's host-index line (`docs.host-index`), verbatim."""
    text = (SKILL / "references/templates.md").read_text(encoding="utf-8")
    block = text.split("repo-guides template instructions v")[1].split("## This repo")[1]
    return re.search(r"^- .*`docs\.host-index`.*$", block, re.M).group(0)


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
    for folder, cls, holds in layout_rows("dev" if profile == "work" else profile):
        if "optional" in holds.lower() or "<" in folder:
            continue  # service-inbox/ (ops, optional), plan/<ROLL-UP>.md (a pattern, not a file)
        if folder.endswith("BACKLOG.md"):
            backlog_rel = folder
            continue
        folders.append((folder.rstrip("/"), cls, holds))
    # Never mapped away by any profile (profiles/README.md §File contract); not in a Layout table.
    folders.append(("adr", "Decision", "Decisions expensive to reverse, never edited, only superseded."))
    folders.append(("memo", "Human-owned", "The human's notes; not canonical, agents write only on request."))
    if profile == "work":  # task records and event logs (profiles/work.md Layout)
        folders = [(n, c, "Task records (`docs/plan/YYYY-MM-DD-kebab.md`, template `task-record`) and the one BACKLOG." if n == "plan" else h)
                   for n, c, h in folders]
        folders.append(("log", "Event log", "Events outside any task, one file each (`YYYY-MM-DD-kebab.md`) with a `Project:` line."))
    if profile == "work":  # work's note/ holds domain knowledge (profiles/work.md Layout)
        folders.append(("note", "Living canonical", "Domain knowledge: one folder per domain; its `README.md` holds principles, taste, and heuristics; topic notes end in `## Cases`."))
    elif "note" not in [n for n, _, _ in folders]:  # dev lists note/ as optional; it is laid down anyway
        folders.append(("note", "Living canonical", "Topic knowledge true beyond this repo; each note ends with `## Cases`."))

    for name, cls, holds in folders:
        title = name.replace("-", " ").title()
        if name == "adr":
            body = f"# Decisions\n\n{holds}\n\n| # | Decision | Status |\n|---|---|---|\n"
        elif name == "note":
            body = f"# Notes\n\n{holds}\n\n| Note | Topic |\n|---|---|\n"
        else:
            index = ""
            if profile == "work" and name == "reference":
                index = ("| File | Holds |\n|---|---|\n| [glossary.md](glossary.md) | Terms |\n"
                         "| [security.md](security.md) | Company policy summary |\n"
                         + "".join(f"| [playbooks/{k}.md](playbooks/{k}.md) | Playbook: {k} |\n" for k in playbook_seeds())
                         + "| [projects/](projects/README.md) | Project pages |\n"
                         + "| [resources/](resources/README.md) | Resource indexes |\n\n")
            body = f"# {title}\n\n{holds}\n\n{index}## In progress\n\n(none yet)\n"
        write_if_absent(repo / "docs" / name / "README.md", body, created, skipped)

    backlog_body = (
        "# Backlog\nStatus: In progress\n\n## Open\n"
        "| ID | Opened | Verified | Pri | Finding | Evidence | Effort | Acceptance |\n"
        "|---|---|---|---|---|---|---|---|\n\n## Pending verification\n"
        "| Item | Closed by | Verifies when | Fallback |\n|---|---|---|---|\n\n"
        "## Awaiting external\n| Item | Blocked on | Ready when |\n|---|---|---|\n\n"
        "## Watching\n| Item | Why not now | Trigger | Re-read |\n|---|---|---|---|\n\n"
        "## Done\n| ID | Finding | Closed by |\n|---|---|---|\n")
    if profile == "work":  # every table gains Project after ID (templates.md §Backlog)
        backlog_body = (backlog_body.replace("| ID |", "| ID | Project |").replace("| Item |", "| Item | Project |")
                        .replace("\n|---|", "\n|---|---|"))
    write_if_absent(repo / "docs/tmp/.gitkeep", "", created, skipped)
    write_if_absent(repo / "scripts/README.md",
                     "# Scripts\n\nReusable tools (`docs.tools`). Each opens with a header: purpose, usage, what it\n"
                     "writes, callers. A tool run from outside the repo lists its caller here; callers use the\n"
                     "absolute path.\n\n| Tool | Purpose | Called by |\n|---|---|---|\n", created, skipped)
    write_if_absent(repo / "docs" / backlog_rel,
                     f"<!-- repo-guides template backlog v{tmpl['backlog']} @{version} -->\n" + backlog_body,
                     created, skipped)

    rows = [f"| `docs/{n}/` | {h} | {canon(c)} | {c} |" for n, c, h in folders]
    if profile == "work":
        rows += ["| [`NOW.md`](NOW.md) | This week's focus, deadlines, `## Recurring` | No, live state | Living tracker |",
                 "| `service-inbox/` | Mail flagged for follow-up, script output, unfiled lines | No | Capture queue |",
                 "| [`projects/`](projects/README.md) | Incubating projects only, until §Graduate; `files/` Outside git, backed up per `Backup:` | Yes | Living canonical |"]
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
        "### Development skills\n\n"
        "| Skill | Checked against | Date | Covers here |\n|---|---|---|---|\n\n"
        "### Installed skills\n\n"
        "| Skill | Source (repo, path, pinned ref) | Installed | License | Requires |\n|---|---|---|---|---|\n\n"
        "## Reading order\n\n"
        "1. [`docs/reference/glossary.md`](docs/reference/glossary.md)\n"
        "2. [`docs/reference/README.md`](docs/reference/README.md)\n"
        "3. [`docs/adr/README.md`](docs/adr/README.md)\n"
        "4. `CHANGELOG.md`: the three most recent `### YYYY-MM-DD` days, then\n"
        f"   [`docs/{backlog_rel}`](docs/{backlog_rel}) above `## Done`\n")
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
        f"## This repo\n\n{host_index_line()}\n"
        "- <repo rule, one line, linking docs/reference/… or docs/adr/…>\n")
    write_if_absent(repo / "AGENTS.md", agents, created, skipped)
    write_if_absent(repo / "CLAUDE.md", "@AGENTS.md\n", created, skipped)
    write_if_absent(repo / "CHANGELOG.md", "# Changelog\n\n## [Unreleased]\n", created, skipped)
    write_if_absent(repo / "docs/reference/glossary.md",
                     "# Glossary\n\nTerms for this repo's own domain vocabulary.\n", created, skipped)

    if profile == "work":
        work_files(repo, version, created, skipped)

    gi = repo / ".gitignore"
    lines = ["docs/tmp/*-scratch/"] + (["service-inbox/*", "!service-inbox/README.md", "projects/*/files/"] if profile == "work" else [])
    if vcs == "none":
        pass  # no VCS: nothing to ignore (docs.tmp)
    else:
        text = gi.read_bytes().decode("utf-8") if gi.exists() else ""  # bytes: text mode turns CRLF into LF
        missing = [ln for ln in lines if ln not in text.splitlines()]
        if not missing:
            skipped.append(str(gi))
        else:
            nl = "\r\n" if "\r\n" in text else "\n"
            sep = nl if text and not text.endswith("\n") else ""
            gi.write_bytes((text + sep + nl.join(missing) + nl).encode("utf-8"))
            created.append(f"{gi}" + (" (appended)" if text else ""))

    print(f"created: {len(created)}")
    for c in created:
        print(f"  + {c}")
    print(f"skipped (already present): {len(skipped)}")
    return 0


def work_files(repo, version, created, skipped):
    """The `work` paths outside the core folder set (profiles/work.md Layout)."""
    monday = date.today() - timedelta(days=date.today().weekday())
    write_if_absent(repo / "NOW.md",
                     f"# NOW\n\nWeek of {monday.isoformat()}\n\n## Focus\n\n| Item | Project | Due |\n|---|---|---|\n\n"
                     "## Deadlines ahead\n\n## Recurring\n\n| Duty | Cadence | Next |\n|---|---|---|\n", created, skipped)
    write_if_absent(repo / "service-inbox/README.md",
                     "# Service inbox\n\nMail flagged for follow-up, script output, and the owner's unfiled lines "
                     "(`docs.service-inbox`). Triaged at session start; each item is filed, then removed.\n", created, skipped)
    write_if_absent(repo / "docs/reference/projects/README.md",
                     "# Projects\n\nOne row per project; each page lists the project's file locations (`work.file-refs`). "
                     "An incubating project links `projects/<id>/README.md`.\n\n"
                     "| Id | Title | Type | Status |\n|---|---|---|---|\n", created, skipped)
    write_if_absent(repo / "projects/README.md",
                     "# Incubating projects\n\nA project with no work folder yet: `projects/<id>/README.md` (template `project-page`, "
                     "`Status: Incubating`) and `files/`. It graduates when the owner names its work folder "
                     "(procedures §Graduate); the index is `docs/reference/projects/README.md`.\n", created, skipped)
    for kind, stages in playbook_seeds().items():
        body = template_body("playbook", version).replace("<type>", kind)
        body = body.replace("1. <stage>", "\n".join(f"{i}. {s}" for i, s in enumerate(stages, 1)))
        write_if_absent(repo / f"docs/reference/playbooks/{kind}.md", body, created, skipped)
    write_if_absent(repo / "docs/reference/resources/README.md",
                     "# Resources\n\nIndexes of file stores, bookmarks, mail folders, and file-type routes, "
                     "one file per kind, written from reads only.\n\n| Index | Covers |\n|---|---|\n", created, skipped)
    write_if_absent(repo / "docs/reference/security.md", template_body("security", version), created, skipped)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo", type=Path)
    ap.add_argument("--profile", required=True, choices=["dev", "ops", "nest", "work"])
    ap.add_argument("--vcs", choices=["git", "none"],
                    help="from the survey (docs.vcs); default: an existing CONTEXT.md's VCS: line, else git")
    args = ap.parse_args()
    if args.profile == "nest":
        print("nest is not laid out by this script: its areas/, NOW.md, and incubator/ shape comes "
              "from the owner's existing nest repo. See references/profiles/nest.md.")
        sys.exit(1)
    repo = args.repo.resolve()
    vcs = args.vcs
    if vcs is None:
        ctx = repo / "CONTEXT.md"
        m = ctx.is_file() and re.search(r"^VCS:\s*(git|none)\s*$", ctx.read_text(encoding="utf-8"), re.M)
        vcs = m.group(1) if m else "git"
    sys.exit(main(repo, args.profile, vcs))
