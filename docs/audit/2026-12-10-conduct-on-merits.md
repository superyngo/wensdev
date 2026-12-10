# Conduct rules: review on their own merits (T23)
Status: Resolved (2026-12-10)

Every conduct rule of `repo-guides` 3.2.0 (core and the `dev`, `ops`, `nest` profiles, 30
rules) judged on what it buys a repo and what it costs, with no reference to any user-level
instructions (ADR 0012 decision 2). The previous review,
[2026-12-09-conduct-rules.md](2026-12-09-conduct-rules.md), measured the rules against the
owner's global prompt; this one does not. Two agent-practice write-ups are the outside input.
This record proposes; it changes no rule. Each proposal waits for the owner's approval.

## Sources

- Rules: `skills/repo-guides/references/core/conduct.md`, `references/profiles/{dev,ops,nest}.md`
  §Conduct; versioning in `skills/repo-guides/SKILL.md` (a new or changed MUST is MAJOR, a new
  or changed SHOULD is MINOR, a changed rule gets a new ID).
- **[AO]** Addy Osmani, "Your Ambition is your Agent's Bottleneck" (2026-12-02), owner's
  summary at `~/wenest/areas/dev/log/2026-12-10-addy-osmani-agent-ambition.md` (tracked in
  wenest). Main points: hand agents the big version of a task as goal + guardrails + definition
  of done + check; output goes up 10x only as fast as verification (verify, decide, kill) keeps
  up; revert rate is the first metric; record failed tasks in an `IMPOSSIBLE.md` and rerun them
  on new models.
- **[GI]** Greg Isenberg, "How to get dangerously good with AI agents" (2026-12-03), owner's
  summary at `~/wenest/areas/dev/log/2026-12-10-greg-isenberg-agent-setup.md` (tracked in
  wenest, commit `a35368b`). Main points: a brief has goal, context, what done looks like,
  what to avoid (including approaches that already failed), and a self-check; memory is plain
  files; when files contradict, report and ask; date new facts; one task per session, and a
  one-page `handoff.md` when context degrades; a written authorization list (reversible things
  the agent decides, money and outbound always ask); the reviewer uses a different model from
  the builder; scheduled jobs write proposals, never the canonical files.

## Judgment

Test for each rule: what goes wrong without it, how often, how badly, and what it costs per
use. `Sound` means keep as written.

| Rule | Grade | Verdict |
|---|---|---|
| `conduct.record-now` | MUST | Sound. [GI] "said twice means a memory gap" is the failure it prevents |
| `conduct.align-first` | MUST | Sound in purpose; the content it asks for misses the definition of done and the check — F1 |
| `conduct.approve-change` | MUST | Sound for anything hard to undo; heavy for changes git can undo in one command — F2 |
| `conduct.scratch-not-evidence` | MUST | Sound |
| `conduct.no-destroy` | MUST | Sound; [GI] lists the same rule |
| `conduct.verify-real` | MUST | Sound; [AO] makes verification the limit on all throughput |
| `conduct.no-secrets` | MUST | Sound; [GI] same |
| `conduct.backup-outside-git` | MUST | Sound |
| `conduct.task-commit` | MUST | Sound; one task per commit is what makes a revert, and [AO]'s revert rate, possible |
| `conduct.service-inbox` | MUST | Sound; [GI]'s `inbox.md` filed nightly is the same mechanism |
| `conduct.read-only-first` | SHOULD | Sound |
| `conduct.owner-word` | SHOULD | Sound |
| `dev.plan-before-code` | MUST | Sound; [GI] "big tasks: plan first, approve, then act" |
| `dev.bugfix-report` | MUST | Sound in purpose (wrong-layer fixes); costs a full round trip on every bug — F2 |
| `dev.minimal-change` | SHOULD | Sound. Not in tension with [AO]: ambition is the size of the task the human hands out; this rule stops the agent exceeding the task it got |
| `dev.sync-first` | SHOULD | Sound |
| `dev.self-review` | SHOULD | Sound; a reviewer separate from the author catches more — F4 |
| `dev.engineering` | SHOULD | Sound |
| `ops.remote-gate` | MUST | Sound |
| `ops.scope` | MUST | Sound |
| `ops.elevate-per-command` | MUST | Sound |
| `ops.security-tooling` | MUST | Sound |
| `ops.dry-run` | SHOULD | Sound |
| `ops.follow-playbook` | SHOULD | Sound |
| `ops.pilot-then-batch` | SHOULD | Sound; [GI]'s "drafts only for two weeks" applies the same idea to schedules |
| `ops.human-console` | SHOULD | Sound |
| `nest.owner-scope` | MUST | Sound in purpose; "do not pre-plan" can read as "never suggest" — F6 |
| `nest.file-every-fact` | MUST | Sound; facts filed without a date age silently — F5 |
| `nest.memo-extract` | SHOULD | Sound |
| `nest.reply-language` | SHOULD | Sound |

No two rules contradict. The gaps are in F3 and F7.

## Findings

### F1 — Alignment does not ask for the definition of done
`align-first` lists facts, scope, assumptions, and unknowns. Both sources name the same missing
pair: what done looks like and how it will be checked ([AO] "goal + guardrails + definition of
done + check"; [GI] "what done looks like … self-check"). Without them `verify-real` has nothing
to check against, and "the agent produced junk" usually means "good was never defined" [AO].
**Proposal P1:** add "what done looks like and how it will be checked" to the rule's list.
A changed MUST: new ID (`conduct.align-done`, retiring `conduct.align-first`), MAJOR, re-pin in
every repo on the guide.

### F2 — Every change needs approval, however easily undone
`approve-change` (and its tightenings `dev.plan-before-code`, `dev.bugfix-report`) puts one
round trip in front of every change. For a change git undoes in one command, inside the repo,
that turn is the bottleneck [AO] and [GI] both describe ("is the agent waiting on quota, or on
you?"). [GI] answers with an authorization list in the repo's instruction file: reversible
things the agent decides, irreversible or outbound things always ask. The risk is a list written
too broadly. **Proposal P2 (owner's choice):**
- (a) Keep as is.
- (b) Add `docs.authorization-list` (SHOULD): the repo's instruction file may list kinds of change
  the agent makes without asking. Only changes inside the repo, undone by git, and never anything
  covered by `no-destroy`, `no-secrets`, `backup-outside-git`, `ops.remote-gate`, or a push.
  `approve-change` gets a new ID that names the exception. MAJOR, because a MUST changes.

Recommendation: (b). The list is empty by default, so no repo changes until its owner writes one.

### F3 — Nothing says what to leave when a session ends mid-task
`record-now` covers single facts. It does not cover the state of an unfinished task: what was
decided and why, what is done and what is not, the key files, and what was tried and failed.
[GI] makes this a one-page `handoff.md`, written when context degrades or the session ends. A
new session without it repeats failed attempts. **Proposal P3:** new SHOULD
`conduct.handoff`: a session that stops with a task unfinished writes that state to the task's
plan, or to `docs/tmp/<agent>-scratch/` when there is no plan, and states the path. MINOR.

### F4 — Self-review does not prefer a separate reviewer
An author reviewing its own diff is lenient; [GI] goes further and has the reviewer run on a
different model from the builder. **Proposal P4:** reword `dev.self-review` to say the diff is
reviewed by a separate reviewer agent when one is available, else by the author. A changed
SHOULD: new ID `dev.diff-review`. MINOR.

### F5 — Filed facts carry no date
`nest.file-every-fact` files a fact but does not date it, so a stale fact cannot be told apart
from a fresh one. [GI]: "date new facts". **Proposal P5:** add "each with the date it was learned"
to the rule. A changed MUST: new ID, MAJOR for nest (one repo, `~/wenest`).

### F6 — "Do not pre-plan" can suppress a useful suggestion
[AO]'s point is that the human's estimate of what is possible is usually too small. A rule read
as "never suggest" removes the one voice that could say so. The rule's purpose is that the agent
never adds items to the owner's files on its own, not that it keeps quiet. **Proposal P6:**
reword it as "the owner decides scope: never add items or plans to the owner's files unasked;
a suggestion goes in the reply, once". A changed MUST: new ID, MAJOR for nest. If the owner
reads the present wording that way already, drop P6.

### F7 — Files that disagree are resolved silently
`docs.one-home` prevents two homes for a fact, but nothing tells an agent what to do when it
finds two files that disagree. Picking one silently spreads the error. [GI]: "when files
contradict, report and ask". **Proposal P7:** new SHOULD `conduct.report-conflict`: when two
repo files disagree on a fact, report both and ask which holds before acting on either. MINOR.

### Considered, not proposed

- **Failed-task log ([AO] `IMPOSSIBLE.md`), eval sets, taste files ([GI]):** these are records
  a repo may keep, not agent conduct. If wanted, they belong to the docs layout (a `docs.*` rule,
  or a profile's optional folder), as a separate item.
- **[AO] kill dates for experiments:** a product decision for dev repos; fits a spec's success
  criteria, not conduct.
- **Scheduled jobs write proposals only ([GI] nightly review):** already follows from
  `approve-change`.

## Proposals

| # | Change | Version effect | Repos to re-pin |
|---|---|---|---|
| P1 | Definition of done and check in alignment (`conduct.align-done`) | MAJOR | all on the guide |
| P2 | (b) Optional authorization list (`docs.authorization-list`, new `approve-change` ID) | MAJOR | all on the guide |
| P3 | New SHOULD `conduct.handoff` | MINOR | none |
| P4 | `dev.self-review` → `dev.diff-review`, separate reviewer preferred | MINOR | none |
| P5 | Dated facts in `nest.file-every-fact` | MAJOR (nest) | `~/wenest` |
| P6 | `nest.owner-scope` reworded: suggest in the reply, never add unasked | MAJOR (nest) | `~/wenest` |
| P7 | New SHOULD `conduct.report-conflict` | MINOR | none |

Any approved MAJOR proposals ship together as one MAJOR release, so the repos on the guide
re-pin once.

## Owner decision (2026-12-10)

All seven proposals approved; P2 as option (b). Implementation is a separate step: BACKLOG T26.
