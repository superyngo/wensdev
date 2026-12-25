# Init mode

Run the checks of `SKILL.md` first; the project type comes from its table.

## I.1 Collect inputs

Ask for the **repository description** (used for `gh repo create --description` and the README)
and **visibility** (Public default / Private).

## I.2 Generate skeleton files

Confirm which to generate; pre-select by project type and skip any that already exist. The
`docs/` layout (`CONTEXT.md`, glossary, folder indexes, `BACKLOG.md`) is owned by
`repo-guides`, §Initialize (`repo-guides init`); lay it down in the same init.

**README.md** — H1 project name, description, Usage, License. Include an Installation section
only for binary projects.

**CHANGELOG.md**:

```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]
```

Keep the heading exactly `## [Unreleased]` — [release.md](release.md) step R.5.3 converts it, and
`create-release-workflow`'s `verify-versions` gate greps for the `## [vX.Y.Z]` it becomes.

**LICENSE** — MIT by default, current year. Resolve the copyright holder in this order:
`git config user.name` → `gh api user --jq .login` → ask. Never substitute a literal name; a
wrong copyright line is a legal defect that survives every later commit.

**.gitignore** — by project type: Rust `/target/`, `**/*.rs.bk`; Node `node_modules/`, `dist/`,
`.env`; Python `__pycache__/`, `*.pyc`, `.venv/`, `dist/`, `*.egg-info/`; Go `*.exe`, `*.exe~`,
`*.test`, `vendor/`; generic OS noise (`.DS_Store`, `Thumbs.db`).

**PRIVACY.md** — only for an app that ships to users, and never from a template sentence: it is a public
statement, and a false one misleads the users. Search the code first for network calls, telemetry, crash reports,
accounts, logs that leave the machine, and SDKs that do any of these. Then write what was found: what is stored
where, what is sent to whom and why. "This application does not collect or transmit personal data" is
right only when the search found nothing; for a new project with no code yet, skip the file. Show the text and
the findings to the user before writing it. End with `Last updated: YYYY-MM-DD`.

## I.3 Release workflow for binary projects

A project that produces binaries needs `.github/workflows/release.yml`. Do not write that YAML here: the
`create-release-workflow` skill owns it. Ask whether to generate it now; if the user defers, note it in the
completion summary. A platform store is a separate follow-up: `publishing-platform-stores`.

## I.4 Create the repo and push

```bash
PROJECT_NAME=$(basename "$PWD")

git status --short -uall      # show the list; stop on a secret, build output or anything unexpected
git add -- <paths> && git commit -m "chore: initial commit"
gh repo create "$PROJECT_NAME" \
  --public \
  --description "<description>" \
  --source=. --remote=origin --push
```

`--private` instead of `--public` if chosen. If the name is taken, ask for another one, or set the existing repo as
the remote. Display the repo URL afterwards.
