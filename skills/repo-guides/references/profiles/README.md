# Profiles

A profile is a repo's primary kind of work. A repo declares exactly one on its `Profile:` line;
mixed content is handled by that profile's layout, never by stacking profiles.

| Profile | Applies when | File |
|---|---|---|
| `dev` | The repo ships software: code, a build, releases or versions | [dev.md](dev.md) |
| `ops` | The repo runs existing systems: hosts, services, accounts, patches, compliance; no releases | [ops.md](ops.md) |
| `nest` | The repo is a person's base, organized by subject, with an agent as assistant | [nest.md](nest.md) |
| `work` | The repo is a person's base for project work on an employer's machine, under company security policy | [work.md](work.md) |

## File contract

Required sections, in this order:

1. `## Applies when`: how to recognize the domain.
2. `## Layout`: folder or file → lifecycle class → what it holds. Unmapped core folders keep
   their core meaning.
3. `## Conduct`: a rule table `ID | Grade | Rule | Leaves | Tightens` (Tightens may be `—`).

Optional, after those; an absent section means core applies:
`## Cadences`, `## Decision scope`, `## Changelog & commits`, `## Mistakes`, `## Open`
(design points not yet settled; nothing in it binds a repo).

A profile may change what a folder holds and when things happen. It never changes a lifecycle
rule; `reference/`, `adr/`, `tmp/`, `memo/`, and `note/` are never mapped away.

## Adding a profile

State what is not yet proven by a real repo in its `## Open`. Write `<name>.md` to the contract, add a row above, use
`<name>.*` as its rule namespace, and add a changelog entry. Adding a profile is a MINOR version bump.
