# Reference

Current behavior only. Anything historical — a superseded design, a shipped plan, a resolved
investigation — lives in `../spec/`, `../plan/`, `../debug/`, or `../audit/`, not here.

- **[glossary.md](glossary.md)** — canonical vocabulary; read first.
- **[skill-anatomy.md](skill-anatomy.md)** — the required shape of a skill in this repo.
- **[skill-notes.md](skill-notes.md)** — standing content decisions per skill; read a skill's
  section before editing it.
- **[sources.md](sources.md)** — outside sources the skills were adapted from, consulted, or
  processed with.
- **[instruction-file-loading.md](instruction-file-loading.md)** — which `AGENTS.md`, `CLAUDE.md`,
  and project skills each agent tool loads, as tested per version.
- **[changelog/](changelog/README.md)** — root `CHANGELOG.md` days older than 90 days, by year.

Machine-checked: `skill-anatomy.md`'s structural rules by
[`../../scripts/check_structure.py`](../../scripts/check_structure.py)
(`uv run --no-python-downloads scripts/check_structure.py`). The frozen original stays in
`../audit/2026-09-09-skills-consolidation/` as that audit's repro.

## Windows hosts for checks

When a check needs a real Windows host, one of the owner's two may do (owner, 2026-12-29): **smbnfs** (32-bit) or
**ezpad** (64-bit), over SSH. Both do other work, so ask the owner before a check that writes or installs anything there.
How to reach them and what is allowed: the node inventory of the ops repo, found through the host index
(`~/.config/repo-guides/index.md`).

See also [`../adr/`](../adr/README.md) for decision records.
