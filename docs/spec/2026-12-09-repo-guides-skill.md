# repo-guides skill
Status: Draft

## Goal

A repo adopting one profile gets both its document layout and a baseline of agent conduct, and
the two fit: every rule says what record it leaves, every record says which rules write it.
Built clean beside `repo-docs` (ADR 0008), small, and shaped so later growth adds rows instead
of forcing migrations.

## Decisions

| # | Question | Decision | Rejected alternative and why |
|---|---|---|---|
| 1 | Vehicle | New skill `repo-guides`; `repo-docs` frozen beside it | In-place upgrade: repoints numbered citations in frozen records across repos |
| 2 | Opt-in marker | `Guide: repo-guides v<N>` line in `CONTEXT.md`, next to `Profile:` | Detect by layout: a `repo-docs` repo has the same folders, so detection is ambiguous |
| 3 | Rule IDs | Stable slugs `<area>.<name>`, cited `repo-guides <id>`; never renumbered or reused; a Retired table maps old IDs to successors | Numbers: a reorder breaks citations (ADR 0003 alias) |
| 4 | Layers | core → profile → repo. A profile adds or tightens core rules, never relaxes a MUST or changes lifecycle rules; a repo deviates from a MUST only by ADR | Profiles free to override: rules would differ silently between repos |
| 5 | Pairing | Each conduct rule has `Leaves:` naming a record class; `core/classes.md` lists, per class, the rules that write it | Prose cross-references: drift unnoticed |
| 6 | Profile registry | One table in `profiles/README.md`; `SKILL.md` links it | Restated in two files (as in `repo-docs`) |
| 7 | Profile file contract | Required: Applies when, Layout, Conduct. Optional: Cadences, Decision scope, Changelog & commits, Mistakes. Absent optional = core applies | All sections required: a new section means editing every profile |
| 8 | Instruction file | Index style: entry → `CONTEXT.md`, `Guide:`/`Profile:`, "follow the profile conduct", then one line per repo rule linking `docs/reference/` or an ADR | Full conduct restated per repo: today's duplication |
| 9 | Versioning | `v<N>` on the Guide line; templates carry `<!-- repo-guides template <name> v<N> -->`; a breaking change ships `migrations/v<N>-to-v<N+1>.md` | Unversioned: no way to tell which rules a repo was set up under |
| 10 | `dev` conduct | Brief: plan before code, bug-fix gate with debug record, changelog + commit per task; links `wens-dev-principles` debug/agents | Restating debug practice: two sources of truth |
| 11 | Size | Whole skill ≤ ~700 lines; each rule = statement + one-line why | Essays per rule (`repo-docs` is ~1400 lines) |
| 12 | Language | Skill files English; target-repo docs English unless the profile says otherwise | — |
| 13 | Check | `check_structure.py` verifies unique IDs, each `Leaves:` resolves to a class, each profile has the required sections | Manual review only |
| 14 | Scope of BACKLOG T4 / T10 | T4: template markers in v1, init script later. T10: designed in `repo-guides`, `repo-docs` not extended | Both in v1: grows scope before the base is proven |

## Layout

```
skills/repo-guides/
  SKILL.md                    router: layers, task → rule table, citation, versioning, extending
  references/
    core/docs.md              docs.* rules
    core/conduct.md           act.* rules, each with Grade and Leaves
    core/classes.md           lifecycle classes (closed list) and which rules write each
    templates.md              CONTEXT.md, index AGENTS.md, folder README, Status line, backlog row
    procedures.md             init, task close, tmp sweep, doc audit, changelog archive (checklists)
    profiles/README.md        registry + file contract + adding a profile
    profiles/dev.md | ops.md | life.md
    migrations/from-repo-docs.md   repo-docs principle n → ID; upgrade steps
```

## Rule inventory (v1)

`docs.*` — from `repo-docs` principles (number in brackets):
`docs.entry` [1], `docs.folder-set` [2], `docs.instruction-index` [3, rewritten per decision 8],
`docs.language` [4], `docs.reference-current` [5], `docs.glossary` [6], `docs.reference-split`
[7], `docs.freeze` [8], `docs.status-line` [9], `docs.filename-lifecycle` [10],
`docs.record-dir` [11], `docs.index-in-progress` [12], `docs.tmp` [13], `docs.audit` [14],
`docs.deviation-adr` [15], `docs.adr-scope` [16], `docs.adr-index` [17],
`docs.changelog` [18], `docs.backlog` [19], `docs.cite-symbol` [20], `docs.periodic-audit` [21],
`docs.memo` [22], `docs.note` [23], `docs.route-finding` [24], `docs.profile` [25].

`act.*` — core conduct:

| ID | Rule | Leaves |
|---|---|---|
| `act.record-now` | A finding, decision, or follow-up goes to a file in the same turn; no session memory | Tracker / working record / scratch |
| `act.align-first` | Gather and state facts and unknowns before proposing execution | Working record |
| `act.approve-change` | Changes need explicit approval; approval covers that action only; answers to questions are input, not approval | Working record (the plan) |
| `act.verify-real` | Evidence comes from where it runs, not from a proxy | Working record (debug/audit) |
| `act.scratch-not-evidence` | A living or frozen record never cites gitignored scratch; promote first | — (constraint on records) |
| `act.task-close` | Per task: changelog entry, docs updated, one commit | Changelog |
| `act.no-destroy` | No permanent deletion; trash or archive | Scratch (archive) |

Profile conduct (`dev.*`, `ops.*`, `life.*`):

- `dev`: `dev.plan-before-code`, `dev.bugfix-gate` (diagnose → report → approve; Leaves debug),
  `dev.engineering` (link to `wens-dev-principles`).
- `ops` (generalized from the operations repo's `AGENTS.md` §0–§1, no names or hosts):
  `ops.remote-gate` (host, owner, full command, risk, then approval), `ops.scope` (own
  responsibility only; never browse others' homes), `ops.elevate-per-command` (`sudo`, never `su`
  or root login), `ops.read-only-first` (queries consolidated into one connection),
  `ops.dry-run`, `ops.backup-first` (record the path), `ops.follow-playbook`, `ops.no-guess-secret`,
  `ops.human-console`, `ops.security-tooling` (no unknown binaries, no connection bursts, no
  obfuscated one-liners), `ops.pilot-then-batch`.
- `life`: `life.owner-scope`, `life.file-every-fact`, `life.no-secrets`, `life.memo-extract`,
  `life.reply-language`.

## Scope (this change)

- `skills/repo-guides/` as above.
- `scripts/check_structure.py`: the checks in decision 13.
- `skills/repo-docs/SKILL.md`: description clause and Related line naming the successor.
- `skills/wens-dev-principles/SKILL.md`: one line pointing conduct baselines at `repo-guides`.
- `CONTEXT.md` skill table, `README.md`, `.claude-plugin/plugin.json`, glossary if new terms,
  BACKLOG (T4, T10 retargeted; a row for target-repo adoption), CHANGELOG.
- agm link into `~/.omp/agent/skills/` (outside git).

## Verification

- `uv run python3 scripts/check_structure.py` passes, descriptions ≤ 550 characters.
- Every profile has the required sections; every `Leaves:` resolves; no broken links.
- The operations repo's `AGENTS.md` checked line by line: each rule is covered by the `ops`
  profile or is clearly repo-specific (its adoption is a separate, approved phase).

## Later phases

- Idempotent init script and hunk-by-hunk template `update` (BACKLOG T4).
- Machine-written intake and session-start triggers (BACKLOG T10).
- Target repos adopt one by one (operations repo first: BACKLOG OPS-23 there).

## References

- [ADR 0008](../adr/0008-repo-guides-succeeds-repo-docs.md)
- [repo-docs spec](2026-11-12-repo-docs-skill.md)
