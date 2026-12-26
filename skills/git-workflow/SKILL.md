---
name: git-workflow
description: Use when initializing a GitHub repository or Gist for the current directory, or when committing, pushing, and cutting a tagged release with changelog and version bumps. Covers git init, skeleton files, remote creation, branch/remote sync, quality gates, semver bump, tagging, and GitHub Release creation.
argument-hint: "[init|gist|release] [version]"
allowed-tools: Read, Write, Edit, Bash, Grep, Glob, AskUserQuestion
metadata:
  version: "1.3.2"
  capabilities: "init workflow"
---

# Git / GitHub Repository Workflow

Without an argument, pick by the request and the state: only a commit or a push asked for → §Commit; no git repo or
no `origin` remote → init; otherwise → release. Still ambiguous → ask. Open only the file of the chosen mode.

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `init` | `/git-workflow init`, or a directory with no `origin` remote | [references/init.md](references/init.md) |
| `workflow` | `/git-workflow release [version]`; `/git-workflow gist`; a commit or push | [references/release.md](references/release.md); §Gist; §Commit |

## Checks for every mode

```bash
git status; git remote -v; git config user.name; git config user.email
gh auth status      # not needed for a plain commit
```

- **`gh` missing or not signed in** → tell the user to run `brew install gh` or `gh auth login`. Stop.
- **No git identity** → ask for name and email, and set them before any commit.
- **No repository, or no remote** → `git init` if needed, `git branch -M main`, then init. A plain commit needs no
  remote: leave the branch alone and commit.
- **Remote exists, init requested** → say so, offer only the missing skeleton files, then stop.
- **A git or `gh` command fails** → show the error and stop.

## Project type

Init and release both use this table. Check the marker files in order:

| Marker file | Type | Format / lint / test |
|---|---|---|
| `Cargo.toml` | Rust | `cargo fmt` / `cargo clippy` / `cargo test` |
| `package.json` | Node.js | project scripts; `tsc --noEmit` if TS |
| `pyproject.toml` / `setup.py` / `requirements.txt` | Python | `ruff format` / `ruff` / `pytest` |
| `go.mod` | Go | `gofmt` / `go vet` / `go test` |

The project **produces binaries** when it has `src/main.rs` or `[[bin]]` (Rust), a `main` package (Go), or a
`bin` field in `package.json` (Node.js). Such a project needs a release workflow.

## Commit

```bash
git status --short -uall && git diff --stat
```

Summarize the changes, name the files that go in, and propose a commit message. When the user has
confirmed or edited it: `git add -- <paths> && git commit -m "<message>"`. Never `git add -A` here: it also takes
in untracked files, other people's or agents' unfinished work, and a secret nobody looked for. Changes
that do not belong to this commit stay out, and the user decides about them before a release.

Then run `git status --short` again. If something left over belongs to this change, add it before any push: checks run on
the working tree, so they pass while the commit itself is incomplete.

To push only: `git fetch origin`; if the branch is behind, show the remote commits and ask before
`git pull --rebase=merges origin <branch>`; then `git push origin <branch>`. A protected `main` may refuse a direct
push: then it needs a pull request.

## Gist

Show the files (`ls -la`). Ask which ones (default: all non-hidden), a description, and public or secret.
Then `gh gist create <files> --desc "<description>" --public` (without `--public` for secret), and show the URL.

## Companion skills

- `create-release-workflow`: writes and diagnoses `.github/workflows/release.yml`.
- `publishing-platform-stores`: store submissions that follow that release.
- `repo-guides`: the `docs/` layout and `CONTEXT.md`.
