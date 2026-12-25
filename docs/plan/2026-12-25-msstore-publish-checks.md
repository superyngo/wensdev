# Checks before a Microsoft Store upload (T61)

Status: Shipped (2026-12-25)

## Goal

`publish-msstore` v4 sends a package only when its version belongs to `tag`, and can stop before the submission. The
text and the example of the console alias agree.

## Facts

- v3 takes `tag` and never uses it. A wrong `run_id` sends the package of another release, or the `0.0.0.0` of a dry run.
- `pack-msix` v1 turns tag `v1.2.3` into package version `1.2.3.0`. The version is in `AppxManifest.xml`, in the root of the
  `.msix`, which is a zip file. `windows-latest` can read it with PowerShell alone.
- `publish-gate` sends only `tag` and `run_id`, so a new optional input does not change the gate.
- `msstore publish --noCommit` is no dry run: it leaves a draft with the old package. `msstore apps get <productId>` reads
  the app's record and changes nothing (Microsoft's command reference).
- `uap11:Subsystem` is optional, and Microsoft says to leave the default in most cases. The verified example works
  without it.
- The publish job has no `environment:`, so secrets stored in an environment arrive empty. The reference does not say so.

## Changes

All in `skills/publishing-platform-stores/`.

| File | Change |
|---|---|
| `references/desktop-microsoft-store.md` | Template v4: the three changes below. Say that the secrets are **repository** secrets. A gotcha line on the version check. Remove the blank line that splits the setup list before step 6 |
| `references/desktop-msix-cli-alias.md` | Remove the `uap11:Subsystem` remark |
| `references/audit-and-update.md` | The version check also applies to an artifact store whose package carries the version |
| `SKILL.md`, `CHANGELOG.md` | 1.6.0, with an `### Artifacts` line for `publish-msstore` v4 |

Template v4:

1. New input `dry_run`, boolean, default `false`.
2. New step after the download and before any secret is used, in PowerShell: `tag` must be `vX.Y.Z`; read
   `Identity/@Version` from the package; stop unless it is `X.Y.Z.0`. `tag` reaches the script through `env`.
3. After sign-in, `msstore apps get` runs only in a dry run and shows that the credentials and the app ID work. The submit
   step is skipped then.

## Checks

- [x] `actionlint` on the template; `check_structure.py`.
- [x] The check step, taken from the reference, run on ezpad with the real confy v1.4.1 package from its release run: tag
      `v1.4.1` passes; `v1.4.0`, `v1.4.1-rc.1` and `main` stop it. A package of version `0.0.0.0` and a missing file stop it.
- Not covered: sign-in, `msstore apps get` and the submission need the Store secrets. They join the T60 row under
      Pending verification.

Cleaning up on ezpad: over SSH, `SendToRecycleBin` deletes for good. Move test files to a folder the owner empties.

## Not included

- confy's own workflow: another repo. It has the same gap.
- The gate: no `dry_run` there.

## Tasks

- [x] **T61** Apply the changes, run the checks, close the backlog row, one commit.

## Result

On ezpad, with the real confy v1.4.1 package: `v1.4.1` passed; `v1.4.0`, `v1.4.1-rc.1`, `main` and `V1.4.1` stopped it. A
`0.0.0.0` package and a missing file stopped it too. The dry run's sign-in and `msstore apps get` have not run.
