# Plan: wens-dev-principles 2.2.0 — a `sync` domain (T43)

Status: Shipped (2026-12-23)
Summary: A new `sync` domain with nine principles for clients that keep a local copy of remote
data, taken from one local-first client's draft with five changes.

Backlog row: T43. Source: a ready draft from one local-first client (one owner, one backend),
evaluated 2026-12-23. Its nine IDs and grades are kept. Four principles were taken from the draft
as written: `sync.changed-fields`, `sync.absence-is-not-deletion`, `sync.skip-gone`,
`sync.due-while-open`.

## Changes to the draft

| Principle | Problem in the draft | Change |
|---|---|---|
| `sync.retry-rechecks` (MUST) | "Sync, then judge" trusts a listing, yet `sync.never-older` says listings lag behind the client's own write: a create that landed looks absent and is sent twice | Check by ID or another read that does not lag. Where the server takes an idempotency key or a conditional write, use it. Where neither exists and the check cannot settle it, ask the user instead of resending |
| `sync.shared-record` (MUST) | Another device can write between the read and the write | Write conditionally (version, ETag) where the server allows it; otherwise keep read and write adjacent and state the remaining gap |
| `sync.never-older` (MUST) | Names only an update time; the equal-time clause can be read as "equal never wins", which hides real changes when the server's clock is coarse | Prefer a version or revision, else the server's update time, never the client's clock. An equal value loses only for records with an own write whose new time is not known yet |
| `sync.complete-before-write` (MUST) | Forbids every edit until all is loaded, which is wrong for clients that hold a part on purpose (mail, large sets) | Narrow the MUST to operations that depend on the whole set: bulk edits, counts, "delete everywhere", duplicate checks. Blocking all edits is named as the simple way to comply when a full copy is the design |
| `sync.deadline` (MUST) | Says a timeout is an ordinary network error, without the consequence for a write | Add: a write that timed out has an unknown outcome and goes through `sync.retry-rechecks` |

The first two gaps come from review, not from a failure seen in use. The file says so.

## Tasks

1. `skills/wens-dev-principles/references/sync/principles.md` (new): the intro, index, sections
   A Writing, B Reading, C Time, and Common Mistakes, in the form of the other domains. An
   §Evidence limits section, anonymous: one client, one backend, mostly a fake server.
2. `SKILL.md`: version 2.2.0; Domains row "9 principles (7 MUST / 2 SHOULD)"; §Audit step 1, "a
   client that caches or edits remote data → `sync`"; description gains "clients that sync a local
   copy of remote data" (limit 550 characters).
3. `ui.keep-work` gets a pointer to `sync` for what happens to the write itself. No rule change.
4. Skill `CHANGELOG.md`; `docs/reference/glossary.md` **Domain** entry; `README.md` and
   `CONTEXT.md` skill rows; root `CHANGELOG.md`; T43 to Done.

Out of scope: the other pending lessons (typed text, pointer events, dialogs, verification), and
any code or fake server to test against.

## Checks

- `uv run --no-python-downloads scripts/check_structure.py` passes.
- The nine IDs appear in the index, the body and the Common Mistakes with equal grades; the counts
  in `SKILL.md` match.
- The skill names no private repo, backend or backlog ID.
- Read-only audit of the source client against the new domain: each principle either holds or gives a
  finding with file and symbol. This shows whether the wording can be checked. Findings are reported, not
  fixed.

## Decisions

Owner, 2026-12-23: all five changes as recommended, `sync.complete-before-write` narrowed.

## Outcome

The read-only audit of the source client, done by reading its core and running three tests in a
scratch copy of it against its fake server, with listings made to lag:

| Principle | Result |
|---|---|
| `sync.retry-rechecks` | Finding: the batch's recheck trusts a listing. With a lagging one, a create whose answer was lost was sent again (two copies), and a delete was sent twice, which removed the record for good instead of leaving it in the trash |
| `sync.never-older` | Finding: the full listing does not apply the equal-time exception that the delta applies, so an old copy undid a bulk edit. The set of records it protects is also lost on reload (read, not run) |
| `sync.shared-record` | Finding, documentation only: read and write are adjacent, but the remaining gap is not written down |
| The other six | Hold |

That the real backend's listings lag is not measured. The findings are reported to the owner, not fixed.
