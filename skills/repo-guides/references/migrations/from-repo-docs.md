# Migrating from repo-docs

A `repo-docs` repo already has the layout; moving adds the `Guide:` line, pins conduct, and
re-cites rules by ID. Frozen records keep their `repo-docs <n>` citations (they stay valid in the
frozen `repo-docs` skill); new documents cite IDs.

## Steps

1. `CONTEXT.md`: add `Guide: repo-guides <version>` (this skill's `metadata.version`); keep exactly one `Profile:` (life → `nest`).
2. Rewrite the instruction file as an index in `AGENTS.md` ([templates.md](../templates.md)):
   pin every MUST conduct rule; map each existing line to a rule ID, an `Overrides:` line, or a
   repo rule. Facts it restates move to `docs/reference/`. `CLAUDE.md` becomes the line
   `@AGENTS.md` (`docs.instruction-file`).
3. A standing deviation (e.g. documents not in English) becomes `Overrides: <id> — reason`.
4. Living documents citing `repo-docs <n>` are updated to the ID below when next edited.
5. Changelog entry and one commit.

## Principle → ID

| repo-docs | ID | repo-docs | ID |
|---|---|---|---|
| 1 | `docs.entry` | 14 | `docs.audit` |
| 2 | `docs.folder-set` | 15 | `docs.deviation-adr` |
| 3 | `docs.instruction-index` | 16 | `docs.adr-scope` |
| 4 | `docs.language` | 17 | `docs.adr-index` |
| 5 | `docs.reference-current` | 18 | `docs.changelog` |
| 6 | `docs.glossary` | 19 | `docs.backlog` |
| 7 | `docs.reference-split` | 20 | `docs.cite-symbol` |
| 8 | `docs.freeze` | 21 | `docs.periodic-audit` |
| 9 | `docs.status-line` | 22 | `docs.memo` |
| 10 | `docs.filename-lifecycle` | 23 | `docs.note` |
| 11 | `docs.record-dir` | 24 | `docs.route-finding` |
| 12 | `docs.index-in-progress` | 25 | `docs.profile` |
| 13 | `docs.tmp` | | |

Changed meaning on the way: `docs.instruction-index` is MUST and pins MUST conduct (3 was SHOULD);
`docs.profile` is MUST with exactly one profile plus the `Guide:` line (25 allowed several).

## Profiles

| repo-docs | repo-guides |
|---|---|
| `dev` | `dev` |
| `ops` | `ops` |
| `life` | `nest` (layout carried over, except `INBOX.md`: its lines go to `service-inbox/`, see [v1-to-v2.md](v1-to-v2.md) step 7) |
