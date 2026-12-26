# Skill Anatomy

The required shape of a skill in this repo. Enforced by
[`../../scripts/check_structure.py`](../../scripts/check_structure.py).

## Files

```
skills/<name>/
  SKILL.md            required
  CHANGELOG.md        required — one entry per version (§Version)
  references/*.md     optional — detail the router points at
  CONTEXT.md          optional — a glossary for the skill's own domain vocabulary
  docs/adr/*.md       optional — decisions about the pattern the skill teaches
  scripts/            optional — self-contained, no repo build step
  agents/openai.yaml  only for a user-invoked skill (§Frontmatter)
```

`<name>` is kebab-case and equals the frontmatter `name`.

## Frontmatter

| Field | Required | Notes |
|---|---|---|
| `name` | yes | Matches the directory name exactly |
| `description` | yes | Trigger conditions, not a summary. Keep under ~550 characters — every skill's description is resident in the agent's context on every request |
| `allowed-tools` | yes | The narrowest set the skill actually needs |
| `argument-hint` | only for command-shaped skills | e.g. `[init\|audit\|update]`; lists the capabilities invoked by name |
| `disable-model-invocation` | only for user-invoked skills | `true` when only the user starts the skill: it then stays out of the agent's context, and `description` is one line for people, not trigger conditions. Codex reads `policy.allow_implicit_invocation: false` in `agents/openai.yaml` instead, so ship both. No other skill can start it |
| `metadata.version` | yes | Semver string, e.g. `"1.1.0"` (§Version) |
| `metadata.capabilities` | yes | Space-separated string, e.g. `"init audit update"` (§Capabilities) |

`metadata` is the Agent Skills spec map of string values; `version` and `capabilities` are two
entries under it, indented two spaces:

```yaml
metadata:
  version: "1.0.0"
  capabilities: "init audit guide"
```

## Body

The body is a router. It states when the skill applies, then dispatches to references.

- No large artifact inlined in `SKILL.md`. A workflow file, a long template, or a table that
  only one task needs belongs in `references/`, or belongs to another skill that already owns
  it. The failure this rule exists to prevent: `github-init` once inlined a 326-line
  `release.yml` that `create-release-workflow` owned, and the copy silently rotted into a
  version missing three fixes the original had learned — see
  [`../audit/2026-09-09-skills-consolidation.md`](../audit/2026-09-09-skills-consolidation.md).
- One owner per topic. If two skills would both explain a thing, one owns it and the other
  links.
- A commit that adopts an outside source adds its row to [sources.md](sources.md). Adapted text or
  code is also credited inside the skill, which travels without this repo's docs.
- Every skill that presupposes or hands off to another names it, so no skill is reachable only
  by the agent guessing it exists.

## Document kinds

Every document in or about a skill has one kind. The kind decides where it lives, whether it binds
the reader, and whether it travels with the skill when installed alone (ADR 0001).

| Kind | Where | Binds | Travels |
|---|---|---|---|
| Rule | `SKILL.md` table, detail in `references/` | yes, at its grade where the skill grades | yes |
| Procedure | `references/`: steps, templates, per-target how-to | yes, as instructions | yes |
| Evidence | `references/<topic>.md` | no: the facts rules rest on | yes |
| Pattern decision | `skills/<name>/docs/adr/` | no | yes |
| Glossary | `skills/<name>/CONTEXT.md` | no | yes |
| Development record | root `docs/`: spec, plan, audit, [skill-notes.md](skill-notes.md) | no | no |
| Scratch | `docs/tmp/` | no | no, and never cited |

A link inside `skills/<name>/` resolves inside that folder: a link out of it breaks in a
standalone install.

### Evidence references

An evidence reference collects facts from outside the skill, such as prior systems, crate
versions or measurements, so the rules can stay short.

- The first paragraph after the H1 is the evidence line: `**Evidence**, checked YYYY-MM-DD
  against <basis>.`, then where the rules live and what calls for a re-check. The basis is primary
  sources, a named production project, or an experiment.
- Each claim links its primary source. A secondary source is labeled as one. A claim no source
  confirms is dropped, never kept as "unverified".
- No grade words (MUST, SHOULD, CONSIDER) outside code: evidence cites rule IDs and never sets a
  rule. Advice that binds moves to a rule or procedure.
- The router links it from the step that needs it, so it loads only then.
- A change to evidence alone is a PATCH (§Version).

A procedure that rests on outside facts may open with a basis line instead: `**Basis:**
production (<project>, since <version or date>)` or `**Basis:** official documentation; not run in
production by the authoring project`, then any caveat in the same paragraph.

`scripts/check_structure.py` fails a skill file whose Markdown link resolves outside its skill
folder, an evidence line without a valid `checked YYYY-MM-DD` date, and a grade word in an
evidence reference outside code.

## Capabilities

| Capability | Kind | Means |
|---|---|---|
| `init` | primary | Sets something up in a target repo: files, a workflow, a scaffold |
| `audit` | primary | Checks a target repo or code against the skill and reports. Read-only |
| `debug` | primary | Diagnoses a failure in the skill's domain |
| `workflow` | primary | Runs a multi-step procedure (release, design-review-handoff, …) |
| `guide` | primary | Knowledge or conduct the agent consults while working |
| `update` | secondary | Brings a repo set up by `init` up to the current skill version (§Update) |

- At least one primary. `update` requires `init`.
- Declare only what the body implements.
- The body has a `## Capabilities` table whose first column lists exactly the declared set, in
  backticks, with the entry point and the section or reference that implements each one:

  ```
  | Capability | Entry | Where |
  |---|---|---|
  | `init` | `/repo-guides init`, or a repo with no `CONTEXT.md` | procedures §Initialize |
  ```

## Version

- **MAJOR:** a repo aligned by `init`/`update` would become non-compliant, or an artifact needs
  manual migration. Ships `references/migrations/v<M-1>-to-v<M>.md`, one per step.
- **MINOR:** a new capability, rule, or artifact, or an artifact change that `update` can carry.
- **PATCH:** wording or a fix with no artifact change.

Every commit that changes a skill's payload bumps `metadata.version` and adds a
`CHANGELOG.md` entry. The top entry always equals `metadata.version`:

```
# Changelog — <name>

## [1.1.0] - 2026-12-09

- What changed, for someone whose repo was set up by this skill.

### Artifacts

- `context` v1 → v2: what `update` must carry into an existing copy.
```

The skill changelog has no `[Unreleased]` section: every commit to a skill's payload bumps its
version, so nothing is ever unreleased. How a skill is installed plays no part (ADR 0012). The
repo `CHANGELOG.md` keeps its own form (ADR 0002).

## Artifact markers

Every file or block a skill writes into another repo carries a marker in that file's comment
syntax: `<!-- <skill> template <artifact> v<N> -->`, `# <skill> template <artifact> v<N>`, or
`// …`.

- **In the skill:** `v<N>` only. `<artifact>` is unique within the skill. `v<N>` is bumped when
  that artifact's content changes, and the bump is listed under `### Artifacts`.
- **When written into a target repo:** the current skill version is stamped as well, e.g.
  `<!-- repo-guides template context v1 @1.1.0 -->`. A missing marker counts as v0. A missing
  `@` means the baseline is unknown.

`scripts/check_structure.py --artifacts <repo>` scans one target repo's own files for every
`<skill> template <artifact> v<N>` marker, across all skills, and reports each one behind the
skill's current `v<N>` or `@` version (note) or ahead of either, or naming an unknown skill or
artifact (failure). It cannot see an artifact with no marker at all (v0) — only that a marker
was never stamped. It and `--guide-repo` skip what is not a stamped copy: a marker quoted in a
Markdown code block or inline code, a file inside the owning skill's own folder (an installed
skill), and a landed `repo-guides` `task-record` (frozen with the marker it landed with).

## Update

A skill with `update` carries its own procedure (ADR 0009), in this shape:

1. Find the skill's markers in the target repo. Note each artifact's `v<N>` and `@` version.
2. Read the skill `CHANGELOG.md` from the oldest `@` onward (the whole file if unknown). For
   each MAJOR crossed, follow its migration file first.
3. For each artifact behind, get the change to apply:
   - **Copied template:** the template's diff from its old `v<N>` to now, taken from
     `git -C "$(realpath <skill dir>)" log -p -- <template file>`. If there is no git history,
     use the `### Artifacts` lines.
   - **Generated artifact:** apply the `### Artifacts` lines.
4. Show each change as a hunk the owner accepts or skips. Owner edits survive. Skipped hunks are
   reported.
5. Restamp the markers `v<N> @<current version>`. Offer any new artifacts. Commit once with
   explicit paths.
