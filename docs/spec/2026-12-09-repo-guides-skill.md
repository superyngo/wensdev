# repo-guides skill
Status: Shipped (2026-12-09)

## Goal

A repo adopting one profile gets both its document layout and a baseline of agent conduct, and
the two fit: every conduct **Rule** says which record it leaves. Built clean beside `repo-docs`
(ADR 0008), small, and shaped so later growth adds rows instead of forcing migrations.

## Decisions

| # | Question | Decision | Rejected alternative and why |
|---|---|---|---|
| 1 | Vehicle | New skill `repo-guides`; `repo-docs` frozen beside it | In-place upgrade: repoints numbered citations in frozen records across repos |
| 2 | Opt-in marker | `Guide: repo-guides v<N>` line in `CONTEXT.md`, next to `Profile:` | Detect by layout: a `repo-docs` repo has the same folders |
| 3 | Term | **Rule** (glossary); "principle" stays with `repo-docs` / `wens-dev-principles` | One word for both: blurs which skill a citation means |
| 4 | Rule IDs | `<namespace>.<name>`, cited `repo-guides <id>`; never renumbered, reused, or given a new meaning | Numbers: a reorder breaks citations (ADR 0003 alias) |
| 5 | Namespaces | `docs`, `conduct`, `dev`, `ops`, `nest` | `area` (glossary avoids it; `areas/` is a folder), `act` (unreadable in citations) |
| 6 | Core membership | A rule is in `docs`/`conduct` only if it applies to every registered profile | Core as "most repos": a profile would have to opt out |
| 7 | Layers | core → profile → repo. A profile adds or tightens, never relaxes a MUST or changes lifecycle rules | Free overrides: rules differ silently between repos |
| 8 | Tightening | A profile rule has its own ID and `Tightens: <core id>`; grade equal or stricter | Re-using the core ID: one ID, two meanings |
| 9 | `Leaves:` | Exact **Lifecycle class** names (one or more) or `none` | Free text: unverifiable |
| 10 | Class → rule index | Derived by `check_structure.py` from `Leaves:`; each class must be written by ≥ 1 rule; not hand-written | Hand table in `classes.md`: drifts |
| 11 | Profile registry | One table in `profiles/README.md` | Restated in two files (as in `repo-docs`) |
| 12 | Profile file contract | Required: Applies when, Layout, Conduct. Optional: Cadences, Decision scope, Changelog & commits, Mistakes, Open. Absent optional = core applies | All required: a new section edits every profile |
| 13 | One profile per repo | Exactly one; mixed content handled by that profile's mapping | Stacked profiles: conflicting rules with no order |
| 14 | Instruction file | Index: entry → `CONTEXT.md`, `Guide:`/`Profile:`, every MUST conduct rule pinned as `ID — one line`, "follow the profile conduct" for the rest, then repo rules one line each linking `docs/reference/` or an ADR | Reference only: safety gates vanish when the skill is not loaded; full restatement: duplication |
| 15 | Repo deviation | Standing SHOULD deviation: `Overrides: <id> — reason` line in the instruction file; MUST: ADR | Commit-body reason: covers one change, not a standing one |
| 16 | User-level instructions | Skill restates conduct standalone (ADR 0001); on conflict the stricter applies | Defer to the user's `CLAUDE.md`: plugin users do not have it |
| 17 | Versioning | Bump `v<N>` only when a compliant repo would become non-compliant (new or changed MUST, layout change); a rule's meaning never changes — retire and add. Templates carry `<!-- repo-guides template <name> v<N> -->`; a bump ships `migrations/v<N>-to-v<N+1>.md` | Bump on any edit: noise; unversioned: unknown baseline |
| 18 | Retired IDs | Table at the foot of `SKILL.md`, empty in v1; a retired ID appears in no rule table and its successor exists | Scattered notes: unfindable |
| 19 | `dev` conduct | Brief: plan before code, bug-fix gate, verify on the real artifact; links `wens-dev-principles` debug/agents | Restating debug practice: two sources of truth |
| 20 | `nest` profile (was `life`) | v1 holds what is settled: Applies when, Layout from the current base (life layout + `incubator/`), the five life conduct rules as `nest.*`; T10's design points in an `Open` section | Full layout now: T10 (next) would overturn it; keep `life`: ADR 0007 names `nest` |
| 21 | Machine intake | No new lifecycle class in v1; left to T10 (adding a class does not bump) | Add now: guesses T10's answer |
| 22 | Size | Whole skill ≤ ~700 lines; each rule = statement + one-line why | `repo-docs` is ~1400 lines |
| 23 | Check | `check_structure.py`: unique IDs; `Leaves:` resolve; every class written; `Tightens:` resolve and grade not looser; `Overrides:` resolve; retired IDs unused with existing successors; profiles have required sections | Manual review only |
| 24 | BACKLOG T4 | Template markers in v1; init script and hunk `update` later | Both now: scope before the base is proven |

## Layout

```
skills/repo-guides/
  SKILL.md                    router: layers, task → rule table, citation, versioning, extending, Retired
  references/
    core/docs.md              docs.* rules
    core/conduct.md           conduct.* rules (Grade, Leaves)
    core/classes.md           lifecycle classes (closed list)
    templates.md              CONTEXT.md, index instruction file, folder README, Status line, backlog row
    procedures.md             init, task close, tmp sweep, doc audit, changelog archive (checklists)
    profiles/README.md        registry + file contract + adding a profile
    profiles/dev.md | ops.md | nest.md
    migrations/from-repo-docs.md   repo-docs principle n → ID; `life` → `nest`; upgrade steps
```

## Rule inventory (v1)

`docs.*` — from `repo-docs` principles (number in brackets):
`docs.entry` [1], `docs.folder-set` [2], `docs.instruction-index` [3, per decision 14],
`docs.language` [4], `docs.reference-current` [5], `docs.glossary` [6], `docs.reference-split`
[7], `docs.freeze` [8], `docs.status-line` [9], `docs.filename-lifecycle` [10],
`docs.record-dir` [11], `docs.index-in-progress` [12], `docs.tmp` [13], `docs.audit` [14],
`docs.deviation-adr` [15], `docs.adr-scope` [16], `docs.adr-index` [17], `docs.changelog` [18],
`docs.backlog` [19], `docs.cite-symbol` [20], `docs.periodic-audit` [21], `docs.memo` [22],
`docs.note` [23], `docs.route-finding` [24], `docs.profile` [25].

`conduct.*`:

| ID | Rule | Leaves |
|---|---|---|
| `conduct.record-now` | A finding, decision, or follow-up goes to a file in the same turn | Living tracker, Working record, Scratch |
| `conduct.align-first` | State facts and unknowns before proposing execution | Working record |
| `conduct.approve-change` | Changes need explicit approval, for that action only; answers are input, not approval | Working record |
| `conduct.scratch-not-evidence` | A record never cites gitignored scratch; promote first | none |
| `conduct.task-close` | Per task: changelog entry, docs updated, one commit | Living canonical |
| `conduct.no-destroy` | No permanent deletion; trash or archive | Scratch |

Profile rules:

- `dev`: `dev.plan-before-code` (Tightens `conduct.approve-change`), `dev.bugfix-gate`,
  `dev.verify-real`, `dev.engineering`.
- `ops` (generalized from the operations repo's instruction file, no names or hosts):
  `ops.remote-gate` (Tightens `conduct.approve-change`), `ops.scope`, `ops.elevate-per-command`,
  `ops.read-only-first`, `ops.dry-run`, `ops.backup-first`, `ops.follow-playbook`,
  `ops.no-guess-secret`, `ops.human-console`, `ops.security-tooling`, `ops.pilot-then-batch`,
  `ops.verify-real`.
- `nest`: `nest.owner-scope`, `nest.file-every-fact` (Tightens `conduct.record-now`),
  `nest.no-secrets`, `nest.memo-extract`, `nest.reply-language`.

Exact `Leaves:` values and grades are settled while writing; the checks in decision 23 hold them.

## Scope (this change)

- `skills/repo-guides/` as above; `scripts/check_structure.py` (decision 23).
- `skills/repo-docs/SKILL.md`: description clause and Related line naming the successor.
- `skills/wens-dev-principles/SKILL.md`: one line pointing conduct baselines at `repo-guides`.
- `CONTEXT.md`, `README.md`, `.claude-plugin/plugin.json`, glossary, BACKLOG (T4, T10, T11), CHANGELOG.
- agm link into `~/.omp/agent/skills/` (outside git).

## Verification

- `uv run python scripts/check_structure.py` passes; descriptions ≤ 550 characters.
- The operations repo's instruction file checked line by line: each rule is covered by `ops` or
  is clearly repo-specific (its adoption is a separate, approved phase).

## Later phases

- T10 on the life base fills `nest` (machine intake, session-start triggers) and migrates it.
- Init script and hunk-by-hunk template `update` (T4).
- Target repos adopt one by one (operations repo first: OPS-23 there).

## References

- [ADR 0008](../adr/0008-repo-guides-succeeds-repo-docs.md)
- [repo-docs spec](2026-11-12-repo-docs-skill.md)
