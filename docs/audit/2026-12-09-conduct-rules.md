# Conduct rules: whole-set audit (T18)
Status: Resolved (2026-12-09)

Every conduct rule of `repo-guides` 2.0.1 (core and the `dev`, `ops`, `nest` profiles, 27
rules), checked for overlap, gaps, grade, and fit with the live instruction files.

## Sources

- Rules: `skills/repo-guides/references/core/conduct.md`, `references/profiles/{dev,ops,nest}.md`
  §Conduct; related docs rules `docs.tmp`, `docs.changelog`, `docs.instruction-file`,
  `docs.service-inbox` in `references/core/docs.md`; versioning in `skills/repo-guides/SKILL.md`
  (a new or changed MUST is MAJOR; a changed rule is a new ID).
- Owner's global prompt: `~/.local/share/agm/prompts/MASTER.md`, the agm **Prompt**, linked as
  each tool's user-level file: `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`,
  `~/.gemini/GEMINI.md`, `~/.omp/agent/SYSTEM.md`. So it reaches this owner's tools on this
  machine only. It is not under git.
- Repo instruction files on the guide: `~/wenest/AGENTS.md` (nest), `~/repos/macmini-ops/AGENTS.md`
  (ops). These are the only repos on `repo-guides`; the dev repos in `~/repos` still follow the
  frozen `repo-docs`, so a MAJOR change today costs a re-pin in these two only.
- `skills/wens-dev-principles/SKILL.md`: leaves "minimal changes, reproduce before and after,
  commit and tooling rules" to "the agent instruction file".
- Loading behavior: [`../reference/instruction-file-loading.md`](../reference/instruction-file-loading.md).

## Inventory

`MASTER` = the global prompt states it too; `repo` = a repo instruction file restates it.

| Rule | Grade | Also in | Verdict |
|---|---|---|---|
| `conduct.record-now` | MUST | MASTER §No Session Memory | Sound |
| `conduct.align-first` | MUST | MASTER §Classify & Align | No exemption for questions — F2 |
| `conduct.approve-change` | MUST | MASTER §Confirm Before Acting | Plan scope unclear — F3 |
| `conduct.scratch-not-evidence` | MUST | — | Sound |
| `conduct.no-destroy` | MUST | MASTER §Forbidden | No override path — F4 |
| `conduct.verify-real` | MUST | MASTER §Bug-Fix 3–4, §Goal-Driven | Sound |
| `conduct.no-secrets` | MUST | repo (wenest) | Sound |
| `conduct.backup-outside-git` | MUST | MASTER §Confirm (config), repo (wenest `.bak`) | Sound |
| `conduct.read-only-first` | SHOULD | MASTER §Bug-Fix 1, repo (macmini-ops) | Sound |
| `conduct.task-close` | SHOULD | MASTER §After Each Task, repo (both) | Grade lower than every live use — F6 |
| `dev.plan-before-code` | MUST | MASTER §Confirm | Sound |
| `dev.bugfix-gate` | MUST | MASTER §Bug-Fix | Lacks "no exemption" and "the report ends the turn" — F11 |
| `dev.engineering` | SHOULD | — | Sound; the principles skill defers coding conduct back — F7 |
| `ops.remote-gate` | MUST | repo (macmini-ops) | Sound |
| `ops.scope` | MUST | repo (macmini-ops) | Sound |
| `ops.elevate-per-command` | MUST | — | Sound |
| `ops.security-tooling` | MUST | — | Sound |
| `ops.service-inbox` | MUST | repo (macmini-ops) | Same rule as `nest.service-inbox` — F10 |
| `ops.dry-run` | SHOULD | — | Sound |
| `ops.follow-playbook` | SHOULD | — | Sound |
| `ops.pilot-then-batch` | SHOULD | — | Sound |
| `ops.human-console` | SHOULD | — | Sound |
| `nest.owner-scope` | MUST | repo (wenest) | Sound |
| `nest.file-every-fact` | MUST | repo (wenest) | Sound |
| `nest.service-inbox` | MUST | repo (wenest) | F10 |
| `nest.memo-extract` | SHOULD | repo (wenest) | Sound |
| `nest.reply-language` | SHOULD | repo (wenest) | Sound |

No two rules contradict. `docs.tmp` ("approval every time" for a sweep) already agrees with
MASTER's "never clean up a scratch file you handed the user".

## Findings

### F1 — The split between the global prompt and the guide is unstated
MASTER carries conduct the guide lacks (F7, F8). An agent without MASTER (on another machine,
another person's, a cloud or CI agent) sees only the repo's instruction file, so a rule held only
in MASTER does not reach it. (The first draft listed Codex here; on this machine agm links MASTER
into Codex and Gemini too.) **Proposal:** one paragraph in `core/conduct.md`: the guide
holds what any agent in the repo must follow; a personal global prompt may add habits (request
classification, tooling preferences) but is never the only home of a rule a repo relies on.
PATCH.

### F2 — `conduct.align-first` demands a confirmation round for pure questions
MASTER exempts Research/Consult from the mutual-understanding confirmation; the rule has no
exemption, so a lookup taken literally needs a "do you understand" round. **Proposal:** "a request
that changes nothing (research, consult) skips the confirmation". A relaxation leaves no
compliant repo non-compliant, but the ID policy calls any changed rule a new ID — see D1.

### F3 — `conduct.approve-change` reads as one approval per action, even inside an approved plan
"Approval does not carry to the next action" taken literally makes an approved plan approve
nothing; in practice (this session's T11 and T20) the plan's steps ran on one go-ahead, as
MASTER's "loop independently within the approved scope" says. **Proposal:** "An approved plan
covers the steps it lists; a step outside it, or one that changed, needs its own approval."
States current practice. PATCH.

### F4 — `conduct.no-destroy` has no path for a deletion the owner orders
MASTER allows a deletion only when the owner's instruction names that operation; the rule allows
none, so dropping a throwaway test database breaks it. **Proposal:** "unless the owner names that
deletion explicitly — never inferred from context, a prior session, or a summary". Relaxation
— see D1.

### F5 — Scratch the agent handed the user
MASTER forbids cleaning it up; `docs.tmp` sweeps need approval every time. Consistent; no change.

### F6 — `conduct.task-close` is SHOULD, but every live use treats it as always
MASTER (§After Each Development Task), macmini-ops ("CHANGELOG + one commit"), and wenest
("commit after each change set") all require it. **Proposal:** raise to MUST under a new ID.
MAJOR: repos re-pin (wenest, macmini-ops), migration note.

### F7 — `dev` has no rule for minimal changes, sync-before-start, or self-review
`wens-dev-principles` hands these to "the agent instruction file", and the `dev` profile has
nothing for them, so outside MASTER they exist nowhere. **Proposal:** `dev` SHOULD rules:
`dev.minimal-change` (touch only what the request needs; no unasked refactor or abstraction;
mention unrelated dead code, do not delete it), `dev.sync-first` (`git status`, fetch, not
behind before starting), `dev.self-review` (the diff is reviewed against the spec before "done").
MINOR.

### F8 — The owner's word on what is done or confirmed
wenest carries a repo rule: an owner's "already confirmed/done" is taken at face value; further
checking is proposed with what, why, and cost before running it (T18 point 10). It fits every
repo and does not conflict with `conduct.verify-real` (that rule is about the agent's own
claims). **Proposal:** core SHOULD `conduct.owner-word`; wenest's line then cites the ID. MINOR.

### F9 — Home files (T18 point 9)
`my-home` is retired (owner 2026-12-09). Of wenest's home-file line, `.bak-YYYYMMDD` is
`conduct.backup-outside-git` and "trash after approval" is `conduct.no-destroy` plus
`conduct.approve-change`; the rest (plan + reverse script above ~20 files or anything synced,
`old → new` journal, hands-off and look-only lists) is specific to wenest's
`docs/reference/home-map.md`. **Proposal:** no `nest.*` rule; optionally shorten the wenest line
to the uncovered part. No guide change.

### F10 — `ops.service-inbox` and `nest.service-inbox` are one rule in two wordings
Both triage the inbox at session start; they differ only in where items get filed.
**Proposal:** one core `conduct.service-inbox` MUST ("if the repo has or reads a service inbox"),
retiring both. MAJOR for little gain now — bundle into the next MAJOR, if there is one.

### F11 — `dev.bugfix-gate` is weaker than the gate in use
MASTER adds "no exemption for obvious or one-line fixes" and "the report ends the turn; no
further investigation or code in it". **Proposal:** fold both into the rule under a new ID. MAJOR.

### F12 — omp subagents and `AGENTS.md`-only repos
omp task subagents drop files named `AGENTS.md` but keep text imported through `CLAUDE.md` (omp
docs; not tested). An `AGENTS.md`-only repo (sshdr, sshi) therefore gives them no pinned rules,
and Claude Code skips such a repo below any ancestor `CLAUDE.md`. **Proposal:** in
`docs.instruction-file`, "where present" becomes "always" for the one-line `CLAUDE.md`. A
SHOULD change: MINOR.

## Decisions for the owner

- **D1 — relaxing a MUST (F2, F4):** (a) edit in place, keep the ID, PATCH — the ID policy gains
  "a relaxation keeps its ID; a tightening is a new ID"; (b) new IDs, MAJOR.
- **D2 — bundle:** MINOR now (F1, F3, F7, F8, F12, plus F2/F4 under D1a → 2.1.0); the MAJOR set
  (F6, F10, F11) now as 3.0.0, later, or not at all.

## Outcome

The owner adopted F1–F12, chose D1 (a) and D2 now: `repo-guides` 3.0.0 lands every finding, with
[migrations/v2-to-v3.md](../../skills/repo-guides/references/migrations/v2-to-v3.md); wenest and
macmini-ops re-pinned to 3.0.0. New IDs: `conduct.task-commit`, `conduct.service-inbox`,
`conduct.owner-word`, `dev.bugfix-report`, `dev.minimal-change`, `dev.sync-first`,
`dev.self-review`.
