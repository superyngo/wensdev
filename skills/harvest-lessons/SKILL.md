---
name: harvest-lessons
description: Turn a project's recent development experience into lessons in its own notes, and send a pointer to a skill repo's inbox, each lesson once.
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash, Edit, Write
metadata:
  version: "1.2.0"
  capabilities: "workflow"
---

# Harvest Lessons

Run in the project where the experience was gained. The **lesson** stays there, in `docs/note/`; the
repo that owns the skills gets one **pointer** line in its inbox and decides what to absorb. Two
records prevent a second delivery: each lesson's **state**, and the project's **scan point**, the last
commit already judged. The inbox proves nothing about the past, because triage removes its lines.

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `workflow` | The user invokes `harvest-lessons` in a project | §Procedure |

## Procedure

Steps 1–4 only read. Step 5 ends the turn. When the project's `CONTEXT.md` has a `Guide: repo-guides`
line, §In a repo-guides repo applies as well.

### 1. Locate

Read the §Harvest block in the project's `docs/note/README.md`. If there is none, ask for the inbox and
the date to start from (suggest 30 days back). Then read the inbox's own README, if it has one: its line
format and approval rule win over the defaults here.

Find the **target skills**: the skills in the repo that holds the inbox. If it holds none, ask which
skills the lessons are for. Note the current `HEAD`; it becomes the new scan point.

### 2. Survey

List every commit from the scan point to that `HEAD`: `git log --reverse <commit>..HEAD`. On a first run,
or when the scan commit is no longer an ancestor of `HEAD`, go by date: `git log --reverse
--since='YYYY-MM-DD 00:00'` (without the time, git starts at the current time of day and misses commits).
Then read what the changelog, backlog, plan, debug and audit records say about that range. Open a diff
only for a promising entry.

Look for work that surprised someone: a fix after a fix, a reverted choice, a wrong diagnosis, a platform
that behaved unlike its documentation, a rule of a skill that was followed and still failed.

Done when every commit in the range belongs to a candidate or to a group judged to hold none.

### 3. Select

Keep a candidate that passes all three:

- **General:** it holds in a project that shares none of this one's code. A trap of a platform or tool
  counts.
- **Evidenced:** a commit or a record shows what happened. State what was not tested.
- **Changes a skill:** a target skill would gain a rule, a correction, or a missing case, and an agent
  that had read it would have avoided real rework. A small fault seen once does not pass: every lesson
  costs the skill's owner a review.

### 4. Dedupe

Check each candidate against, in this order:

1. The project's lessons in `docs/note/`, in any state. Same rule: drop the candidate. New evidence for
   a lesson that is still `Proposed` or `Sent` is added to that lesson.
2. The inbox lines, which may come from another project; open the note a line cites when its topic is
   close. Same rule: drop it and name that line.
3. The current text of the target skills: search all of them for the topic, then read the rule and
   references that match. Already covered: drop it. Covered in part: keep only the missing part, if that
   alone passes step 3. Contradicted: keep it, as a correction that names the rule.

Then check the lessons already in `docs/note/` that are still `Proposed`. A state may stand at the top of a
note for all of it; where a lesson carries several, the furthest one counts.

- **Its line is in the inbox:** it was sent. Step 6 sets it to `Sent`, dated as that line.
- **No line:** it was never sent, or was triaged without its state being updated. The user settles it.
  Before it is sent, make its text meet the limits in §Lesson; show the change at step 5.

### 5. Approve

Show, then stop until the user chooses:

- The candidates, numbered: the rule in one sentence, the evidence, the target skill.
- How many commits were surveyed, and the lesson ideas dropped at steps 3 and 4: a count and one line per
  reason.
- The note file each candidate goes to, and the exact inbox lines.
- The scan point's move, the `Proposed` lessons to set to `Sent` or to settle, and new evidence for
  lessons already written.

No candidate is a valid result; then only the scan point moves, still after approval. When the range holds
nothing but commits of earlier harvests, report that nothing is new and leave the scan point.

### 6. Write and send

In this order, so an interrupted run leaves traces that step 4 finds:

1. Write the approved lessons, state `Proposed`, to a note named after their topic (§Lesson). Extend an
   existing note on that topic; add a new one to the notes README.
2. Read the inbox again, since another project may have written to it, then add one inbox line per target
   skill.
3. Set those lessons, and the ones step 4 found in the inbox, to `Sent`.
4. Update the §Harvest block to the `HEAD` noted at step 1.
5. Commit by the project's own rules. The inbox may be untracked; read its line back instead.

The scan point moves past every candidate, so account for the ones not approved:

- **Rejected:** record it as `Declined`, with the user's reason, only when later work is likely to raise
  it again. Otherwise the scan point is enough.
- **Undecided or postponed:** write it as `Proposed` and send no line. The next run lists it to settle.

## In a repo-guides repo

These add to the steps above:

- **Records (step 2):** take their places from the folder table in `CONTEXT.md`; besides the backlog, plans,
  debug and audit records it may list event logs.
- **`VCS: none` (steps 1, 2, 6):** there is no commit to scan from. Survey the changelog days from the scan
  point on, that day included, and the records dated in that range. The block then reads
  `- Surveyed through: changelog YYYY-MM-DD`, the last changelog day surveyed. That day is read again next
  time, so a candidate from it that the user rejects is always recorded as `Declined`. Close by
  the repo's rule for a task without git.
- **Lessons already `Proposed` (step 4):** the guide has them written when they are learned, so one with no
  inbox line is normally waiting to be sent. Put it through step 3 and the inbox and skill checks of step 4,
  then list it at step 5 with the new candidates.
- **Inbox (step 6):** its path stands only in the §Harvest block. In `CONTEXT.md` it would make every session
  here triage it. An approved line appended to it needs no backup; any other change to it does.
- **`Profile: work` (steps 1, 5, 6):** before proposing a line, check that `docs/reference/security.md` allows
  the inbox's location. If it does not, or does not say, send nothing: write the approved lessons as
  `Proposed`, and the block reads `- Inbox: none — not allowed by security.md`. Later runs then propose no
  line and do not ask again. In every case lessons and lines hold no company data: no client name, figure,
  or confidential detail.

## Lesson

```markdown
### <n>. <the rule, as a sentence>

<What happened, with its commit or record ID. Why the rule follows. What was not tested.>

- Proposed → <target skill>: <the rule or section it adds, extends or corrects>
```

Numbers run per note and are never reused: inbox lines cite them. The last line carries the state:

| State | Line | Set by |
|---|---|---|
| Proposed | `- Proposed → <target skill>: <change>` | step 6.1 |
| Sent | `- Sent (YYYY-MM-DD) → <target skill>: <change>` | step 6.3 |
| Absorbed | `- Absorbed (YYYY-MM-DD): <skill> <version> <rule ID>` | the skill repo's triage, with the user's approval |
| Declined | `- Declined (YYYY-MM-DD): <reason>` | the same, or step 6 |

The note ends with `## Cases`, linking the records where the lessons were learned. Lessons and inbox
lines hold no secret: name where a credential lives, never its value.

They hold no concrete detail of a local environment either (host, user or account names, machine paths,
addresses), and no name of another private repo: say it generically, "a Windows host". Names of public
repos, made-up examples, and commit and record IDs may stay. So may what finds a file: the project name
and note path of an inbox line, and the inbox path in the Harvest block.

Default inbox line, in the inbox folder's `SERVICE-INBOX.md`:

```
- YYYY-MM-DD [<project>] <note path> lessons <1, 3–6> → <target skill>: <what it asks>
```

The note path is one the inbox's reader can open: from `~`, never relative to the project. For lessons in
several notes, repeat `<note path> lessons <numbers>`, separated by `;`.

## Harvest

The block in the project's `docs/note/README.md`. Create that file if it is missing. Write paths under the
home directory with `~`, since the project may be public.

```markdown
<!-- harvest-lessons template harvest-state v1 -->
## Harvest

- Inbox: `<path to the inbox folder>`
- Surveyed through: `<commit>` (YYYY-MM-DD)
```

The date is the commit's own. When writing the block, stamp the marker with this skill's
`metadata.version`: `harvest-state v1 @<version> -->`.
