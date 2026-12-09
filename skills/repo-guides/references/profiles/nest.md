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
| `INBOX.md` | Capture queue | Anything not yet filed; each line is filed into an area and removed |
| `areas/<area>/README.md` | Living canonical | The area's current state: what, where, who, constraints |
| `areas/<area>/BACKLOG.md` | Living tracker | Open, Awaiting external, Watching, Done; columns `Due`, `Item`, `Notes` |
| `areas/<area>/log/YYYY-MM-DD-kebab.md` | Event log | A visit, call, quote, evaluation, or check, written after the fact |
| `areas/<area>/decisions/NNNN-kebab.md` | Decision | A life choice expensive to reverse |
| `areas/<area>/files/` | Outside git | Attachments, backed up elsewhere |
| `incubator/` | Working record | Ideas being shaped toward a project; layout settled in `## Open` |
| `docs/reference/glossary.md` | Living canonical | People, vendors, places, terms, each with `_Avoid_:` |

Areas are kebab-case nouns, time-boxed ones with the year. A check touching no area gets an area
made for it. Systems another repo owns get an index area linking that repo. `CONTEXT.md` keeps a
path index to stores outside git.

## Conduct

| ID | Grade | Rule | Leaves | Tightens |
|---|---|---|---|---|
| `nest.owner-scope` | MUST | The owner decides scope; do not pre-plan or add items unasked | none | — |
| `nest.file-every-fact` | MUST | Every new fact, date, decision, or contact is written to its area file, log, decision, glossary, or `INBOX.md` in the same turn | Living canonical, Living tracker, Event log, Decision, Capture queue | `conduct.record-now` |
| `nest.no-secrets` | MUST | No ID, account, or card numbers and no passwords in the repo; name where they are kept; attachments go to `files/` | Outside git | — |
| `nest.memo-extract` | SHOULD | When the owner says "memo", write it to `memo/` as given, then extract the actionable facts into the area | Human-owned, Living canonical | — |
| `nest.reply-language` | SHOULD | Reply in the owner's language; documents follow the repo's recorded content language | none | — |

## Cadences

- First session of a week whose `Week of` is over 7 days old: rewrite `NOW.md`, empty
  `INBOX.md`, re-check waiting rows. Passed key dates are resolved into their areas.
- tmp sweep: at the first NOW rewrite of each month.

## Decision scope

- **Never a decision:** schedules, contact details, quotes, shopping lists (log, glossary, backlog).
- **Area `decisions/`:** a hire, contract, purchase, where to live, once decided.
- **`docs/adr/`:** the base itself: layout, content language, privacy and backup, agent autonomy.

## Changelog & commits

`## [Unreleased]` with `### YYYY-MM-DD` days. Prefixes name the area: `docs(<area>):`, `docs:`
for base-wide changes.

## Open

Settled by wensdev BACKLOG T10; nothing here binds a repo yet.

1. Machine-written intake (a service inbox): nest-only or core? Tracked or outside git?
2. Session-start and cross-repo triggers beside the calendar cadences.
3. Whether Capture queue states tracked vs outside git.
4. Duplication between the machine intake and `INBOX.md`.
5. `incubator/` lifecycle and how an idea graduates to its own repo.
6. Migration of the existing base from the `repo-docs` `life` profile.
