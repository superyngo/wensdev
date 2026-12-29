# Plan: repo-guides 5.10.0, work goes to the repo that owns it (T78)
Status: Shipped (2026-12-29)
Summary: Add `conduct.route-work`, narrow `conduct.sync-on-touch`, and let a repo authorize sending without asking.

Owner, 2026-12-29: the rule goes into core; asking per item is the default, and each repo may open it; this repo sends
without asking per item. Later the same day: a `nest` is exempt, because it is the owner's control center. Approved with the
push the same day; the shipped wording is in the skill, and `## Outcome` lists what the review changed.

MINOR: one new SHOULD, one relaxed MUST that keeps its ID, no template change, no migration. This plan edits this repo only.

## Text

### 1. New: `conduct.route-work` (`core/conduct.md`, after `conduct.sync-on-touch`)

SHOULD. Leaves: Living tracker, Capture queue.

> Work belongs to the repo that owns the file or system to be changed (the host index helps find it, `docs.host-index`;
> when unclear, ask the owner). Work for another repo that this session finds, and was not asked to do there, is sent
> to that repo and not kept as open work here: one line in the service inbox that repo has or reads, else one row in
> its living backlog, else the reply to the owner. It names the source repo, the date, the finding, and evidence the
> receiver can open, so it can be picked up without this conversation. Before writing there, read that repo's
> `AGENTS.md` and `CONTEXT.md` and follow them, though they never relax a core MUST; a nest receives in its inbox only. A backlog row is committed there on
> its own, with what that repo's rules require, and not pushed unless those rules say so; when that backlog has
> uncommitted changes, propose the row in the reply instead. Each item waits for approval, unless this repo's
> instruction file lists sending under `## Authorized without asking`; the reply lists every item, sent or proposed; one
> approved but not sent this turn becomes a backlog row here, one the owner declines is dropped. Work here that waits
> on a sent item keeps only a link to it, under Awaiting external. Tracked files of a public repo never name or
> describe a private one. A repo on another host is reached only under the profile's remote rule.

Why, in one line: `route-work`: a task filed in the wrong repo is never seen by the session that could do it, and one filed in
two is done twice or not at all.

### 2. Narrowed: `conduct.sync-on-touch`

Only the second half changes; it moves to `conduct.route-work`. New text in full. Leaves: Living canonical, Living tracker.

> When what a task reads anyway shows that this repo's living record of another location (repo, file store, system) is
> out of date (a reference, an index row, a tracker; never a frozen record, `docs.freeze`), update the record. Stay on
> the task: list each at the end of the reply, marked done (an in-repo kind the instruction file authorizes) or
> proposed, and never read further or poll only to sync. Each is a change under `conduct.approve-change`; one approved
> but not done this turn becomes a backlog row, one the owner declines is dropped. What that location needs from this
> session goes by `conduct.route-work`.

### 3. Relaxed: `conduct.approve-change` (MUST, same ID, pin unchanged)

> A change (files, config, systems) waits for explicit approval, with **three** exceptions: [first two unchanged]**; and an
> item sent to another repo under `conduct.route-work`, when the instruction file authorizes sending.** **No** exception
> covers a deletion, a secret, a push, or a remote connection. [rest unchanged]

### 4. `docs.authorization-list`

"each inside the repo and undone by git" becomes:

> each inside the repo and undone by git, or the sending of items to other repos (`conduct.route-work`)

With `VCS: none` the section still stays absent, so such a repo always asks.

### 5. `conduct.backup-outside-git` (MUST, same ID, pin unchanged)

"appending one approved line to a service inbox" becomes "appending one approved **or authorized** line to a service
inbox". The exact line is still shown in the reply. A backlog row needs no backup where that repo uses git; where it does not,
the backlog is backed up first.

### 6. Profiles

- `nest.md`, a paragraph after **Linked repos**; `nest.linked-repo` does not change:

  > **Control center.** `conduct.route-work` does not bind a nest as the sender: the owner directs work on many repos from here, so
  > following it across them is the nest's own work. An area backlog may hold an item that spans repos or that the owner
  > wants to follow, linking the repo's own record; the detail and progress stay in that repo (`docs.one-home`). Work done
  > there from here goes by `nest.linked-repo`. Other repos send to the nest's `service-inbox/`, never to an area backlog
  > (`nest.owner-decides`).
- `work.md`: the paragraph "Under `conduct.sync-on-touch`, a request for a linked repo" cites `conduct.route-work` instead. It stays
  stricter: inbox only, approved per item, `work.data-boundary`.
- `ops.md`, `dev.md`: no change. `ops.remote-gate` still gates a repo on another host.

## Files

| File | Change |
|---|---|
| `skills/repo-guides/references/core/conduct.md` | Text 1, 2, 3, 5 |
| `skills/repo-guides/references/core/docs.md` | Text 4 |
| `skills/repo-guides/references/profiles/nest.md`, `work.md` | Text 6 |
| `skills/repo-guides/references/procedures.md` | §Route a finding: first row "Work another repo owns?" → `conduct.route-work`; §Initialize and §Survey cite it for a line proposed to another repo; §Task close: one check |
| `skills/repo-guides/SKILL.md`, `CHANGELOG.md` | Router row "Find work that another repo owns"; §Layers and §Extending: a core SHOULD may except a profile that says so in its own file, a core MUST never; 5.10.0 |
| ADR 0026 and its index | Why, and the rejected alternatives below |
| `AGENTS.md` | The §This repo line is replaced by `## Authorized without asking`: "Sending work to the repo that owns it (`conduct.route-work`): the inbox line, or the backlog row and its commit there, never a push (owner 2026-12-29)" |
| `CONTEXT.md`, `AGENTS.md` marker, root `CHANGELOG.md`, backlog, this plan | 5.10.0, T78 closed |

Scripts and templates do not change.

## Rejected

- **MUST.** Every repo on the guide would become non-compliant, for a habit whose failure is recoverable.
- **Only widening `conduct.sync-on-touch`.** It would then hold two directions, and cover only what a task meets on the way.
- **One copy each in `dev` and `ops`, none in core.** The same text under two IDs; 2.0.0 merged such pairs into core.
- **Backlog before inbox.** An inbox line touches no tracked file, and the receiver decides its priority.
- **The receiving repo decides whether to ask.** The sender would have to read it before knowing its own limits; the receiver's
  rules still govern how the row is written.

## Steps

1. Edit the skill → verify: `check_structure.py` passes, 98 rules.
2. Another agent compares the old and new rules → verify: nothing lost from `conduct.sync-on-touch`, no MUST tightened.
3. Write the records and this repo's own files → verify: `check_structure.py --guide-repo .` passes, links resolve.
4. Try the text on three cases: an `ops` repo that reads another repo's inbox, a repo with only a backlog, a `work` base, and
   a nest (exempt as sender, inbox as receiver) → verify: each gives one destination and one answer on asking.
5. One local commit; ask about pushing. Other repos get it from their own `update`.

## Outcome

- `check_structure.py`: 98 rules, OK. The review found no MUST tightened and no compliant repo made non-compliant.
- It found wording with two readings, closed before the commit: the sending repo alone decides whether to ask; an item
  names its receiver; an item not sent this turn is a row under Awaiting external until it is settled, as `conduct.record-now` already
  requires; an item from a private repo to a public one says "another repo"; any file the commit would touch counts, not
  only the backlog; a fact another repo needs is covered, not only work; a lesson for a shared skill still goes by `docs.note`.
- The four cases, read against the final text:

| Case | Destination | Ask? |
|---|---|---|
| To an `ops` repo that reads another repo's inbox | One line in that inbox, naming the receiver | Yes, unless the sender lists sending |
| To a repo with only a backlog | One row there, committed, not pushed | Same |
| From a `work` base | The linked repo's own inbox, else the reply | Always |
| From a nest / to a nest | The reply, then where the owner says / its inbox only | Yes / the sender's list decides |
