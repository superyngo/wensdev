# Profile: nest

## Applies when

The repo is a person's base: home, family, money, work, exams, plus indexes into the person's
other repos and file stores. No code, no releases. The agent is an assistant for details and
follow-through; **the owner decides scope**. Work is organized by subject, facts arrive in
conversation, and content is usually in the owner's language.

## Layout

| Path | Class | Holds |
|---|---|---|
| `NOW.md` | Living tracker | This week's focus (≤ 10 rows linking area backlog rows), a `Week of YYYY-MM-DD` line, key dates ahead |
| `service-inbox/` | Capture queue | The one intake (`docs.service-inbox`): messages from services, and the owner's unfiled lines (`scripts/inbox-add owner …`); gitignored except `README.md` where VCS is git |
| `areas/<area>/README.md` | Living canonical | The area's current state: what, where, who, constraints |
| `areas/<area>/BACKLOG.md` | Living tracker | Open, Awaiting external, Watching, Done; columns `Due`, `Item`, `Notes` |
| `areas/<area>/log/YYYY-MM-DD-kebab.md` | Event log | A visit, call, quote, check, or evaluation of a purchase, vendor, or service, written after the fact; never a project idea (`incubator/`) |
| `areas/<area>/decisions/NNNN-kebab.md` | Decision | A life choice expensive to reverse |
| `areas/<area>/files/` | Outside git | Attachments, backed up elsewhere |
| `incubator/<name>/` | Living canonical | A project not yet its own repo, from its first note (evaluation included): `README.md` (what, current state, next step), drafts, small prototypes |
| `docs/reference/glossary.md` | Living canonical | People, vendors, places, terms, each with `_Avoid_:` |

Areas are kebab-case nouns, time-boxed ones with the year. A check touching no area gets an area
made for it. Systems another repo owns get an index area linking that repo (`docs.one-home`); its
rows hold stable facts only (what, path, link), never progress, which is read from that repo and
kept current by `conduct.sync-on-touch`.
`CONTEXT.md` keeps a path index to stores outside git. Attachments go to the area's `files/`;
for a secret, only where it is kept is written (`conduct.no-secrets`). Tools live in `scripts/`
(`docs.tools`), routines in `.agents/skills/` (`docs.repo-skills`).

**Incubating.** A new project idea starts in `incubator/<name>/` from its first note — an
evaluation, a comparison, a sketch — never in an area's `log/`. Work on a project that already
has its own repo is recorded in that repo; the base keeps only its index-area row.

**Fledging.** `incubator/README.md` holds the criteria for leaving the base (code with
dependencies, a service, its own decisions, sessions of its own). When one holds, propose it; the
owner decides. On approval, follow [procedures §Fledge](../procedures.md#fledge): `repo-guides init`
(dev or ops) first, then the folder's content seeded into the new layout, the first commit naming
the origin; then an index-area row here and `incubator/<name>/` to the OS trash. Its history stays
in this repo's git log.

## Conduct

| ID | Grade | Rule | Leaves | Tightens |
|---|---|---|---|---|
| `nest.owner-decides` | MUST | The owner decides scope: never add items or plans to the owner's files unasked; a suggestion goes in the reply, once | none | — |
| `nest.file-dated-fact` | MUST | Every new fact, date, decision, or contact is written, with the date it was learned (a dated log entry already carries it), to its area file, log, decision, or glossary in the same turn; one that cannot be filed yet goes to the service inbox | Living canonical, Living tracker, Event log, Decision, Capture queue | `conduct.record-now` |
| `nest.memo-extract` | SHOULD | When the owner says "memo", write it to `memo/` as given, then extract the actionable facts into the area | Human-owned, Living canonical | — |
| `nest.reply-language` | SHOULD | Reply in the owner's language; documents follow the repo's recorded content language | none | — |
| `nest.no-remote` | SHOULD | No git remote is added; history stays on the host, backed up per `docs.backup-destination` | none | — |

## Cadences

- Session start, before other work: the service inbox (`conduct.service-inbox`); then the weekly
  rewrite if `NOW.md`'s `Week of` is over 7 days old.
- Weekly rewrite: rewrite `NOW.md`, re-check waiting rows, resolve passed key dates into their
  areas, check each `incubator/` project against the fledge criteria, and check each index-area
  row with local reads only, a cadence task rather than a poll under `conduct.sync-on-touch`: the
  path still exists and the row's link resolves.
- tmp sweep: at the first weekly rewrite of each month.

## Decision scope

- **Never a decision:** schedules, contact details, quotes, shopping lists (log, glossary, backlog).
- **Area `decisions/`:** a hire, contract, purchase, where to live, once decided.
- **`docs/adr/`:** the base itself: layout, content language, privacy and backup, agent autonomy.

## Changelog & commits

`## [Unreleased]` with `### YYYY-MM-DD` days. Prefixes name the area: `docs(<area>):`, `docs:`
for base-wide changes.
