# Plan: slim the three release skills (T57–T59)

Status: Shipped (2026-12-25)
Summary: Turns `git-workflow`, `create-release-workflow` and `publishing-platform-stores` into routers that
load only the branch in use, removes what is said more than once, and corrects six faults the review found.

Basis: the consolidation rule in [`service-inbox/README.md`](../../service-inbox/README.md) and
[`skill-anatomy.md`](../reference/skill-anatomy.md) §Body. Word counts are `wc -w`; targets are estimates.

## Finding

Each `SKILL.md` holds every branch of its work, so each use pays for all of them.

| Skill | Now | What one use needs | Target for `SKILL.md` | Loaded in a typical use |
|---|---|---|---|---|
| `git-workflow` | 2,235 | A plain commit needs about 90 words of R.3 | 600 | commit 600; init 1,150; release 1,600 |
| `create-release-workflow` | 2,159 | A failed run needs the 412 words of §Diagnosing | 900 | debug 1,300; audit or update 1,350 |
| `publishing-platform-stores` | 2,106 | Wiring one store needs neither §Audit nor §Update | 900 | one store 1,350 plus its reference |

## No new skill

Splitting into more skills is not proposed. Every description is loaded in every session, and the parts share
their checks and their artifacts. A reference costs nothing until it is opened. The three also stay separate from each
other: they start from different requests, and already name each other.

## Faults to correct

| # | Fault | Evidence | Correction |
|---|---|---|---|
| F1 | `git-workflow` R.1 merges the feature branch into `main` before it fetches, then recommends a rebase | Reproduced in a throwaway repo: the merge commit disappears, and `git branch -d` of R.6 then refuses the branch as not merged | Fetch and bring `main` up to date first, then merge |
| F2 | `create-release-workflow` §Diagnosing tags again without a commit ID | Read: it contradicts `git-workflow` R.5.5, which exists because a tag once landed on the wrong commit | Same steps: commit, read the ID, check it, tag that ID |
| F3 | Nothing says that the release workflow has a manual dry run, or that publishing must not run in one | Read: `version-gate.md` assumes dry runs, §Release Metadata lists only the tag trigger. confy and wedi both guard the publish job | `workflow_dispatch` as a trigger, and a tag condition on the publish job |
| F4 | `virustotal-scan.md` shows the publish job with `needs: [build]` | Read: it contradicts the rule that publishing needs the tests | Show the steps only, not the job header |
| F5 | `publish-gate.yml` is an artifact with a marker but has no template, only prose in three places; the `actions: write` it needs is not mentioned | Read; confy's and wenget's gates both set it | One complete template, based on confy's gate |
| F6 | Stores pin actions "to a specific tag", the release skill to a commit | Read: a tag can be moved, and these jobs hold the store secrets | Commit pins in both (decision 1) |

## Retire

| Skill | Goes | Why |
|---|---|---|
| `git-workflow` | "CI caching" column and the sentence on CI action versions | No step of the skill writes a CI workflow |
| | §Usage, §Notes, most of §Error Handling | Repeat the mode table and R.4, or say what an agent does anyway |
| | The list of what `create-release-workflow` contains (I.3) | One link; a copy of the list goes stale |
| `create-release-workflow` | §Overview, §VirusTotal, §Version Consistency Gate as sections | Each repeats its reference; one line in the requirements stays |
| | The repeated "publishing needs every job" (four places) | One rule, one home |
| `publishing-platform-stores` | §Common Mistakes, except asynchronous review and version drift | The rest repeats §Core Pattern, §Checklist or a store reference |
| | "The first listing is manual" said twice | One home |

## Target layout

```
git-workflow/
  SKILL.md                      mode choice, tool checks, project type, the commit rules, companions
  references/init.md            skeleton files, creating the repo
  references/release.md         R.1, R.2, R.4–R.6
create-release-workflow/
  SKILL.md                      inputs, targets, the requirement list, output, routes
  references/build-legs.md      optimization, cross, apt retry, strip, line endings, bundled frontend
  references/diagnosing.md      a failed run, retagging, wrong release text
  references/audit-and-update.md
  (four existing references stay)
publishing-platform-stores/
  SKILL.md                      core pattern, store table, checklist, routes
  references/publish-gate.md    the gate template, selective publishing, dispatching again
  references/audit-and-update.md
  references/desktop-msix-cli-alias.md   out of desktop-microsoft-store.md (about 500 of 1,184 words):
                                only for an app that also ships a console binary
  (the other references stay)
```

Gist mode is 41 words and stays in the `git-workflow` router. Descriptions lose their lists of generated files but keep
every trigger.

## Tasks

One commit each, in this order.

- [x] **T57 `git-workflow` 1.3.0:** layout, retirements, F1.
- [x] **T58 `create-release-workflow` 1.5.0:** layout, retirements, F2–F4; artifact `release` v5 for F3.
- [x] **T59 `publishing-platform-stores` 1.4.0:** layout, retirements, F5, F6; artifact `publish-gate` v2; the link in
  `rust-crossplatform-app`'s `packaging-release.md` to the alias section follows it (PATCH).

## Checks

1. Every rule of the old text is listed with its new home or its reason for going; nothing leaves silently.
2. F1: the same throwaway repo keeps the merge commit, and the branch can be deleted.
3. `actionlint` on the gate template, and on the release skeleton with F3.
4. A fresh agent gets one request per branch (commit, release, failed run, audit, one store) and opens only the
   files that branch needs, without missing a rule.
5. `wc -w` before and after, and `check_structure.py`.

Not covered: a real release or store upload. T52 and T53 stay in Pending verification and then check the new versions.

## Decisions for the owner

1. **Commit pins for the store workflows (F6).** Recommended: yes, as one rule applied when a workflow is written;
   the eleven templates keep readable versions. Alternative: allow tags there and say why.
2. **No new skill.** Recommended, for the reason above.

Answered 2026-12-25: both as recommended.

## Result

`SKILL.md` words, before → after: `git-workflow` 2,235 → 580; `create-release-workflow` 2,159 → 686;
`publishing-platform-stores` 2,106 → 938.

- An independent comparison of old and new text found 14 points, five of them serious: conditions that the
  shortening had dropped or made too general. All were corrected in 1.3.1, 1.5.1 and 1.4.1. The corrections themselves were checked
  by reading, `actionlint` and `check_structure.py`, not by a second comparison.
- A fresh agent walked through six requests and opened only the files each one needed. It also found a gap older than
  this plan: no skill says how to build an MSIX package (T60).
- F1: the new order keeps the merge commit in a throwaway repo, and the branch can be deleted.
