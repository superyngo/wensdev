#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# ///
"""Structural checks for the wensdev skills repo.

Recurring regression check for docs/reference/skill-anatomy.md; run before each skills commit.
Copied 2026-11-20 from the frozen repro in docs/audit/2026-09-09-skills-consolidation/ (which
stays as that audit's record); this copy additionally skips gitignored docs/tmp/ scratch.
Standard library only, no build step.
Usage: uv run --no-python-downloads scripts/check_structure.py [repo_root]
"""
import datetime
import re
import sys
from pathlib import Path

DESC_LIMIT = 550
REQUIRED = ("name", "description", "allowed-tools", "metadata.version", "metadata.capabilities")
PRIMARY = {"init", "audit", "debug", "workflow", "guide"}
SECONDARY = {"update"}
SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
CHANGELOG_HEAD = re.compile(r"^## \[(\d+\.\d+\.\d+)\] - \d{4}-\d{2}-\d{2}$", re.M)
MARKER = re.compile(r"(?:<!--|^[ \t]*#|^[ \t]*//)[ \t]*([a-z0-9-]+) template ([a-z0-9-]+) v(\d+)\b", re.M)
ARTIFACT_MARKER = re.compile(
    r"(?:<!--|^[ \t]*#|^[ \t]*//)[ \t]*([a-z0-9-]+) template ([a-z0-9-]+) v(\d+)(?: @(\d+\.\d+\.\d+))?\b",
    re.M,
)
LINK = re.compile(r"\[[^\]]*\]\(([^)#][^)]*)\)")
FENCE = re.compile(r"^\s*```")
EVIDENCE = re.compile(r"\A(?:---\n.*?\n---\n+)?#[^\n]*\n+\*\*Evidence\b", re.S)  # loose: a typo fails, never skips
EVIDENCE_LINE = re.compile(r"\A#[^\n]*\n+\*\*Evidence\*\*, checked (\d{4}-\d{2}-\d{2}) against ")
GRADE_WORD = re.compile(r"\b(MUST|SHOULD|CONSIDER)\b")


def prose(text):
    """Drop fenced code blocks: templates inside them are illustrative, not real links."""
    out, inside = [], False
    for line in text.splitlines():
        if FENCE.match(line):
            inside = not inside
            continue
        out.append("" if inside else line)
    return out


def check_evidence(md, root, fails):
    """skill-anatomy §Document kinds: an evidence reference has a dated evidence line and no grade word."""
    text = md.read_text(encoding="utf-8")
    if not EVIDENCE.match(text):
        return
    rel = md.relative_to(root)
    m = EVIDENCE_LINE.match(text)
    try:
        ok = bool(m) and bool(datetime.date.fromisoformat(m.group(1)))
    except ValueError:
        ok = False
    if not ok:
        fails.append(f"{rel}: evidence line is not '**Evidence**, checked YYYY-MM-DD against …'")
    inside = False
    for i, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            inside = not inside
        elif not inside:
            w = GRADE_WORD.search(re.sub(r"`[^`\n]*`", "", line))
            if w:
                fails.append(f"{rel}:{i}: grade word {w.group(1)} in an evidence reference")


def live(path, text):
    """Text that can hold a real marker: in Markdown, quoted examples (fenced blocks, inline code) are not copies."""
    if path.suffix != ".md":
        return text
    return re.sub(r"`[^`\n]*`", "", "\n".join(prose(text)))


RECORDS = {("repo-guides", "task-record")}  # templates whose copies are Working records
UNLANDED = re.compile(r"^Status:[ \t]*(Draft|Approved|In progress)\b", re.M)


def own_source(repo, path, owner):
    """A file inside skill <owner>'s own folder (e.g. an installed skill) is its source, not a stamped copy."""
    return any(d.name == owner and (repo / d / "SKILL.md").is_file() for d in path.relative_to(repo).parents)


def frozen(owner, art, text):
    """A record template's copy that has landed keeps the marker it landed with (docs.freeze)."""
    return (owner, art) in RECORDS and re.search(r"^Status:", text, re.M) and not UNLANDED.search(text)


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 3)
    if end == -1:
        return None
    out, parent = {}, None
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        k, v = (x.strip() for x in line.split(":", 1))
        if not line.startswith(" "):
            out[k], parent = v, (k if not v else None)
        elif parent:
            out[f"{parent}.{k}"] = v.strip("\"'")
    return out


def check_skill_meta(s, fm, fails):
    """ADR 0009: semver version, capabilities, Capabilities table, skill changelog, migrations, markers."""
    ver = SEMVER.match(fm.get("metadata.version", ""))
    if not ver:
        fails.append(f"{s.name}: metadata.version {fm.get('metadata.version')!r} is not semver")
    caps = fm.get("metadata.capabilities", "").split()
    for c in sorted(set(caps) - PRIMARY - SECONDARY):
        fails.append(f"{s.name}: unknown capability {c!r}")
    if not set(caps) & PRIMARY:
        fails.append(f"{s.name}: no primary capability")
    if "update" in caps and "init" not in caps:
        fails.append(f"{s.name}: capability update requires init")
    body = (s / "SKILL.md").read_text(encoding="utf-8")
    rows = [r[0].strip("`") for h, r in tables(body) if h[0] == "Capability"]
    if sorted(rows) != sorted(caps):
        fails.append(f"{s.name}: Capabilities table {sorted(rows)} != metadata {sorted(caps)}")
    log = s / "CHANGELOG.md"
    if not log.is_file():
        fails.append(f"{s.name}: no CHANGELOG.md")
    elif ver:
        head = CHANGELOG_HEAD.search(log.read_text(encoding="utf-8"))
        if not head or head.group(1) != ver.group(0):
            fails.append(f"{s.name}: CHANGELOG.md top entry {head and head.group(1)!r} != {ver.group(0)}")
    if ver:
        for m in range(2, int(ver.group(1)) + 1):
            if not (s / "references/migrations" / f"v{m - 1}-to-v{m}.md").is_file():
                fails.append(f"{s.name}: MAJOR {m} has no references/migrations/v{m - 1}-to-v{m}.md")
    seen = {}
    for f in sorted(p for p in s.rglob("*") if p.is_file() and p.name != "CHANGELOG.md"
                    and "migrations" not in p.parts):
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for owner, art, n in MARKER.findall(text):
            if owner != s.name:
                fails.append(f"{f.relative_to(s.parent)}: marker names skill {owner!r}")
            elif seen.setdefault(art, n) != n:
                fails.append(f"{s.name}: artifact {art} marked both v{seen[art]} and v{n}")
    if "update" in caps and not seen:
        fails.append(f"{s.name}: capability update but no artifact marker")


GRADES = {"CONSIDER": 0, "SHOULD": 1, "MUST": 2}
RULE_ID = re.compile(r"^`([a-z]+)\.([a-z][a-z-]*)`$")
CELL = re.compile(r"(?<!\\)\|")
REQUIRED_PROFILE = ("## Applies when", "## Layout", "## Conduct")


def tables(text):
    """Yield (header cells, row cells) for each markdown table row in prose."""
    header = None
    for line in prose(text):
        s = line.strip()
        if not s.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in CELL.split(s.strip("|"))]
        if header is None:
            header = cells
        elif not set(s) <= set("|-: "):
            yield header, cells


def guide_rules(skill):
    """Rule rows of repo-guides: {id: {grade, leaves, tightens, file}}, plus duplicate IDs."""
    rules, dups = {}, []
    for md in sorted((skill / "references").rglob("*.md")):
        if "migrations" in md.parts:
            continue
        for head, row in tables(md.read_text(encoding="utf-8")):
            if "Grade" not in head or not RULE_ID.match(row[0]):
                continue
            rid = row[0].strip("`")
            col = dict(zip(head, row))
            if rid in rules:
                dups.append(rid)
            rules[rid] = {"grade": col.get("Grade"), "leaves": col.get("Leaves"),
                          "tightens": (col.get("Tightens") or "—").strip("`"), "file": md.name}
    return rules, dups


def check_guides(root, fails):
    skill = root / "skills" / "repo-guides"
    if not skill.is_dir():
        return {}
    rules, dups = guide_rules(skill)
    fails += [f"repo-guides: duplicate rule ID {d}" for d in dups]
    classes = {r[0] for h, r in tables((skill / "references/core/classes.md").read_text(encoding="utf-8"))
               if h[0] == "Class"}
    profiles = {r[0].strip("`") for h, r in tables((skill / "references/profiles/README.md")
                .read_text(encoding="utf-8")) if h[0] == "Profile"}
    written = set()
    for rid, r in rules.items():
        ns = rid.split(".")[0]
        if ns not in {"docs", "conduct"} | profiles:
            fails.append(f"repo-guides: {rid} has unknown namespace")
        if r["grade"] not in GRADES:
            fails.append(f"repo-guides: {rid} grade {r['grade']!r}")
        if ns != "docs":
            if r["leaves"] is None:
                fails.append(f"repo-guides: {rid} has no Leaves")
            elif r["leaves"] != "none":
                for c in (x.strip() for x in r["leaves"].split(",")):
                    if c in classes:
                        written.add(c)
                    else:
                        fails.append(f"repo-guides: {rid} Leaves unknown class {c!r}")
        t = r["tightens"]
        if t != "—":
            if t not in rules:
                fails.append(f"repo-guides: {rid} tightens unknown {t}")
            elif GRADES.get(r["grade"], -1) < GRADES.get(rules[t]["grade"], 9):
                fails.append(f"repo-guides: {rid} is looser than {t}")
    fails += [f"repo-guides: no rule leaves class {c!r}" for c in sorted(classes - written)]
    for p in profiles:
        text = (skill / "references/profiles" / f"{p}.md").read_text(encoding="utf-8")
        heads = [l for l in text.splitlines() if l.startswith("## ")]
        if [h for h in heads if h in REQUIRED_PROFILE] != list(REQUIRED_PROFILE):
            fails.append(f"repo-guides: profile {p} lacks required sections in order")
    for h, r in tables((skill / "SKILL.md").read_text(encoding="utf-8")):
        if h[0] == "ID" and r[0]:
            old, new = r[0].strip("`"), r[1].strip("`")
            if old in rules:
                fails.append(f"repo-guides: retired {old} still in a rule table")
            if new not in rules:
                fails.append(f"repo-guides: retired {old} successor {new} missing")
    print(f"repo-guides rules: {len(rules)}, classes written: {len(written)}/{len(classes)}")
    return rules


def semver(v):
    return tuple(int(x) for x in v.split("."))


def check_guide_repo(repo, rules, fails, skill):
    """A target repo: Guide: version and template markers vs the skill; pinned IDs and Overrides:
    lines resolve; MUST conduct pinned. Behind-but-same-MAJOR is a note, not a failure."""
    text = (repo / "CONTEXT.md").read_text(encoding="utf-8")
    cur = frontmatter((skill / "SKILL.md").read_text(encoding="utf-8"))["metadata.version"]
    guide = re.search(r"^Guide:\s*repo-guides\s+(v1|\d+\.\d+\.\d+)\s*$", text, re.M)
    if not guide:
        fails.append(f"{repo}: needs 'Guide: repo-guides <version>' in CONTEXT.md")
    else:
        have = "1.0.0" if guide.group(1) == "v1" else guide.group(1)
        if semver(have) > semver(cur):
            fails.append(f"{repo}: Guide {have} is newer than repo-guides {cur}")
        elif semver(have)[0] < semver(cur)[0]:
            fails.append(f"{repo}: Guide {have} is a MAJOR behind repo-guides {cur}; run update")
        elif have != cur:
            print(f"note: {repo.name}: Guide {have} behind repo-guides {cur}; run update")
    vcs = re.search(r"^VCS:[ \t]*(.*?)\s*$", text, re.M)
    if vcs and vcs.group(1) not in ("git", "none"):
        fails.append(f"{repo}: VCS: is {vcs.group(1)!r}, not git or none (docs.vcs)")
    if re.search(r"^Backup:[ \t]*$", text, re.M):
        fails.append(f"{repo}: Backup: is empty; name a destination or 'none — <reason>' (docs.backup-destination)")
    skills = re.search(r"^## Skills\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if skills:  # flat table (pre-4.2.0) counts as repo skills
        part = "repo"
        for line in skills.group(1).splitlines():
            head = re.match(r"^### (Repo|Development|Installed) skills\s*$", line)
            if head:
                part, col = head.group(1).lower(), None
                continue
            if not line.startswith("|"):
                continue
            if part == "development":
                cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
                if "Checked against" in cells:
                    col = cells.index("Checked against")
                elif col is not None and not set(line) <= set("|-: "):
                    have = cells[col] if col < len(cells) else ""
                    if not re.fullmatch(r"\d+\.\d+\.\d+|[0-9a-f]{7,40}|markers|unknown", have):
                        fails.append(f"{repo}: {cells[0]}: Checked against is {have!r}, not a version, a commit, "
                                     "markers or unknown (docs.skill-baseline)")
            for target in re.findall(r"\]\(([^)\s]+)\)", line):
                m = re.fullmatch(r"\.agents/skills/([^/]+)/SKILL\.md", target)
                if not m or not (repo / target).is_file():
                    if m or ".agents/skills/" in target:
                        fails.append(f"{repo}: ## Skills link {target} does not resolve to .agents/skills/<name>/SKILL.md")
                    continue
                if part == "installed" and not any(p.name.upper().startswith(("LICENSE", "LICENCE"))
                                                   for p in (repo / target).parent.iterdir()):
                    fails.append(f"{repo}: installed skill {m.group(1)} has no license file (docs.skill-source)")
    tmpl = {a: int(n) for _, a, n in MARKER.findall((skill / "references/templates.md").read_text(encoding="utf-8"))}
    for md in sorted(repo.rglob("*.md")):
        rel = md.relative_to(repo).as_posix()
        if rel.startswith((".git/", "docs/tmp/")) or md.resolve() == (skill / "references/templates.md").resolve() \
                or own_source(repo, md, "repo-guides"):
            continue  # the template source itself is not a copy
        src = md.read_text(encoding="utf-8")
        for art, n, at in re.findall(r"<!--\s*repo-guides template ([a-z0-9-]+) v(\d+)(?: @(\d+\.\d+\.\d+))?\s*-->",
                                     live(md, src)):
            if frozen("repo-guides", art, src):
                continue
            if art not in tmpl:
                fails.append(f"{rel}: unknown repo-guides template {art!r}")
            elif int(n) > tmpl[art]:
                fails.append(f"{rel}: template {art} v{n} is newer than v{tmpl[art]}")
            elif int(n) < tmpl[art] or at != cur:
                print(f"note: {rel}: template {art} v{n} @{at or '?'} behind v{tmpl[art]} @{cur}; run update")
    prof = re.search(r"^Profile:\s*(\S+)", text, re.M)
    found = [f for f in ("AGENTS.md", "CLAUDE.md") if (repo / f).is_file()]
    if not found or not prof:
        fails.append(f"{repo}: needs Profile: in CONTEXT.md and an AGENTS.md/CLAUDE.md")
        return
    if prof.group(1) == "work":
        pages = [p for p in sorted(repo.glob("docs/reference/projects/*.md")) if p.name != "README.md"]
        for page in pages + sorted(repo.glob("projects/*/README.md")):  # project pages (templates.md project-page)
            body = page.read_text(encoding="utf-8")
            if not re.search(r"^Type:[ \t]*\S", body, re.M) or not re.search(r"^Status:[ \t]*(Incubating|Active|Closed)[ \t]*$", body, re.M):
                fails.append(f"{page.relative_to(repo).as_posix()}: a project page needs 'Type:' and 'Status: Incubating|Active|Closed' (work.file-refs)")
    inst = "\n".join((repo / f).read_text(encoding="utf-8") for f in found)
    if "CLAUDE.md" in found and (repo / "CLAUDE.md").read_text(encoding="utf-8").strip() != "@AGENTS.md":
        print(f"note: {repo.name}: CLAUDE.md is not the single line @AGENTS.md (docs.instruction-file)")
    elif "CLAUDE.md" not in found:
        print(f"note: {repo.name}: no CLAUDE.md with the single line @AGENTS.md (docs.instruction-file)")
    for rid in set(re.findall(r"`([a-z]+\.[a-z][a-z-]*)`", inst)) | set(
            re.findall(r"^\s*-?\s*Overrides:\s*([a-z]+\.[a-z-]+)", inst, re.M)):
        if rid.split(".")[0] in {"docs", "conduct", prof.group(1)} and rid not in rules:
            fails.append(f"{repo}: cites unknown rule {rid}")
    for rid, r in rules.items():
        if r["grade"] == "MUST" and rid.split(".")[0] in {"conduct", prof.group(1)} and f"`{rid}`" not in inst:
            fails.append(f"{repo}: MUST rule {rid} not pinned")


def artifact_catalog(skills):
    """Current v<N> per (skill, artifact), from each skill's own files (ADR 0009 markers)."""
    catalog = {}
    for s in skills:
        for f in sorted(p for p in s.rglob("*") if p.is_file() and p.name != "CHANGELOG.md"
                        and "migrations" not in p.parts):
            try:
                text = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for owner, art, n in MARKER.findall(text):
                if owner == s.name:
                    catalog[(owner, art)] = int(n)
    return catalog


def check_artifacts(repo, catalog, versions, fails):
    """A target repo's own files: every <skill> template <artifact> v<N>[ @x.y.z] marker vs the
    skill's current artifact version and metadata.version. An unknown skill/artifact or a
    version newer than the skill's own is a failure; behind or missing @ is a note — a marker
    with no @ at all (stamped before the skill tracked it) can't be told from one on v0.
    Not copies: quoted examples, a skill's own files (an installed skill), landed records."""
    for p in sorted(repo.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(repo).as_posix()
        if rel.startswith((".git/", "docs/tmp/", "node_modules/", "target/")):
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for owner, art, n, at in ARTIFACT_MARKER.findall(live(p, text)):
            if own_source(repo, p, owner) or frozen(owner, art, text):
                continue
            if owner not in versions:
                fails.append(f"{rel}: unknown skill {owner!r}")
                continue
            key = (owner, art)
            if key not in catalog:
                fails.append(f"{rel}: {owner}: unknown artifact {art!r}")
                continue
            cur_n, cur_v = catalog[key], versions[owner]
            if int(n) > cur_n:
                fails.append(f"{rel}: {owner} template {art} v{n} is newer than v{cur_n}")
            elif int(n) < cur_n:
                print(f"note: {rel}: {owner} template {art} v{n} behind v{cur_n}")
            elif not at:
                print(f"note: {rel}: {owner} template {art} v{n} missing @version (current @{cur_v})")
            elif at != cur_v:
                print(f"note: {rel}: {owner} template {art} v{n} @{at} behind @{cur_v}")


def main(root, guide_repo=None, artifacts_repo=None):
    fails = []
    versions = {}
    skills = sorted(p for p in (root / "skills").iterdir() if p.is_dir())
    print(f"skills: {len(skills)}")

    for s in skills:
        f = s / "SKILL.md"
        if not f.is_file():
            fails.append(f"{s.name}: no SKILL.md")
            continue
        fm = frontmatter(f.read_text(encoding="utf-8"))
        if fm is None:
            fails.append(f"{s.name}: unparseable frontmatter")
            continue
        for key in REQUIRED:
            if key not in fm:
                fails.append(f"{s.name}: missing frontmatter '{key}'")
        if fm.get("name") != s.name:
            fails.append(f"{s.name}: frontmatter name is {fm.get('name')!r}")
        n = len(fm.get("description", ""))
        if n > DESC_LIMIT:
            fails.append(f"{s.name}: description {n} chars > {DESC_LIMIT}")
        check_skill_meta(s, fm, fails)
        versions[s.name] = fm.get("metadata.version")

    # every relative markdown link resolves
    for md in root.rglob("*.md"):
        rel = md.relative_to(root).as_posix()
        if rel.startswith((".git/", "docs/tmp/")):
            continue
        for target in LINK.findall("\n".join(prose(md.read_text(encoding="utf-8")))):
            if "://" in target or target.startswith("mailto:"):
                continue
            if not (md.parent / target.split("#")[0]).exists():
                fails.append(f"{md.relative_to(root)}: dead link -> {target}")

    # a skill travels alone (ADR 0001): its links stay inside its folder; evidence is dated, ungraded
    for s in skills:
        base = s.resolve()
        for md in s.rglob("*.md"):
            for target in LINK.findall("\n".join(prose(md.read_text(encoding="utf-8")))):
                if "://" in target or target.startswith("mailto:"):
                    continue
                dest = (md.parent / target.split("#")[0]).resolve()
                if dest != base and base not in dest.parents:
                    fails.append(f"{md.relative_to(root)}: link leaves the skill -> {target}")
            check_evidence(md, root, fails)

    # no references to skills that no longer exist
    names = {s.name for s in skills}
    # Scoped to skills/ and README.md: historical prose in docs/ may name a removed skill,
    # but a live pointer to one is a broken handoff.
    targets = list((root / "skills").rglob("*.md")) + [root / "README.md"]
    for gone in {"dev-prompt", "github-init", "git-release"} - names:
        for md in targets:
            for i, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
                if re.search(rf"\b{re.escape(gone)}\b", line):
                    fails.append(f"{md.relative_to(root)}:{i}: stale ref to {gone}")

    total = sum(len(frontmatter((s / "SKILL.md").read_text(encoding="utf-8")).get("description", ""))
                for s in skills)
    print(f"resident description budget: {total} chars")

    rules = check_guides(root, fails)
    if guide_repo:
        check_guide_repo(guide_repo, rules, fails, root / "skills" / "repo-guides")
    if artifacts_repo:
        check_artifacts(artifacts_repo, artifact_catalog(skills), versions, fails)
    for x in fails:
        print(f"FAIL {x}")
    print("OK" if not fails else f"{len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    repo = None
    artifacts = None
    if "--guide-repo" in args:
        i = args.index("--guide-repo")
        repo = Path(args[i + 1]).resolve()
        del args[i:i + 2]
    if "--artifacts" in args:
        i = args.index("--artifacts")
        artifacts = Path(args[i + 1]).resolve()
        del args[i:i + 2]
    sys.exit(main(Path(args[0] if args else ".").resolve(), repo, artifacts))
