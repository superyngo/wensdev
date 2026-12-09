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
| `service-inbox/` | Capture queue | The one intake (`docs.service-inbox`): messages from services, and the owner's unfiled lines (`scripts/inbox-add owner …`); gitignored except `README.md` |
| `areas/<area>/README.md` | Living canonical | The area's current state: what, where, who, constraints |
| `areas/<area>/BACKLOG.md` | Living tracker | Open, Awaiting external, Watching, Done; columns `Due`, `Item`, `Notes` |
| `areas/<area>/log/YYYY-MM-DD-kebab.md` | Event log | A visit, call, quote, evaluation, or check, written after the fact |
| `areas/<area>/decisions/NNNN-kebab.md` | Decision | A life choice expensive to reverse |
| `areas/<area>/files/` | Outside git | Attachments, backed up elsewhere |
| `incubator/<name>/` | Living canonical | A project not yet its own repo: `README.md` (what, current state, next step), drafts, small prototypes |
| `docs/reference/glossary.md` | Living canonical | People, vendors, places, terms, each with `_Avoid_:` |

Areas are kebab-case nouns, time-boxed ones with the year. A check touching no area gets an area
made for it. Systems another repo owns get an index area linking that repo (`docs.one-home`).
`CONTEXT.md` keeps a path index to stores outside git. Attachments go to the area's `files/`;
for a secret, only where it is kept is written (`conduct.no-secrets`). Tools live in `scripts/`
(`docs.tools`), routines in `.agents/skills/` (`docs.repo-skills`).

**Fledging.** `incubator/README.md` holds the criteria for leaving the base (code with
dependencies, a service, its own decisions, sessions of its own). When one holds, propose it; the
owner decides. On approval: create the repo with `repo-guides init` (dev or ops) seeded from the
folder, its first commit naming the origin; add a row to the matching index area; move
`incubator/<name>/` to the OS trash. Its history stays in this repo's git log.

## Conduct

| ID | Grade | Rule | Leaves | Tightens |
|---|---|---|---|---|
| `nest.owner-scope` | MUST | The owner decides scope; do not pre-plan or add items unasked | none | — |
| `nest.file-every-fact` | MUST | Every new fact, date, decision, or contact is written to its area file, log, decision, or glossary in the same turn; one that cannot be filed yet goes to the service inbox | Living canonical, Living tracker, Event log, Decision, Capture queue | `conduct.record-now` |
| `nest.service-inbox` | MUST | At session start, before other work: if `service-inbox/` holds anything besides its `README.md`, list it to the owner, file each item into the owning repo's backlog or debug record or into an area, merge repeats, and remove each once filed | Living canonical, Living tracker, Event log | — |
| `nest.memo-extract` | SHOULD | When the owner says "memo", write it to `memo/` as given, then extract the actionable facts into the area | Human-owned, Living canonical | — |
| `nest.reply-language` | SHOULD | Reply in the owner's language; documents follow the repo's recorded content language | none | — |

## Cadences

- Session start, before other work: the service inbox (`nest.service-inbox`); then the weekly
  rewrite if `NOW.md`'s `Week of` is over 7 days old.
- Weekly rewrite: rewrite `NOW.md`, re-check waiting rows, resolve passed key dates into their
  areas, check each `incubator/` project against the fledge criteria.
- tmp sweep: at the first weekly rewrite of each month.

## Decision scope

- **Never a decision:** schedules, contact details, quotes, shopping lists (log, glossary, backlog).
- **Area `decisions/`:** a hire, contract, purchase, where to live, once decided.
- **`docs/adr/`:** the base itself: layout, content language, privacy and backup, agent autonomy.

## Changelog & commits

`## [Unreleased]` with `### YYYY-MM-DD` days. Prefixes name the area: `docs(<area>):`, `docs:`
for base-wide changes.
