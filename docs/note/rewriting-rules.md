# Rewriting rules documents

What goes wrong when a document of rules for agents is shortened or restructured, and how to catch it.

### 1. When a rules document is shortened or restructured, someone other than its author compares old and new text rule by rule, conditions included, before it ships.

Three skills were slimmed to between a quarter and a half of their `SKILL.md` words (T57–T59), and structure checks
passed. An independent comparison then found 14 points, five of them serious, where the shortening had dropped a
condition or made it too general. They were corrected in `ecc8039`, as three patch releases on the same day. A lost
condition leaves a sentence that still reads well, so neither the author's own reading nor a structure check shows it.
Not tested: the corrections themselves got no second comparison.

- Sent (2026-12-26) → repo-guides: extend `dev.diff-review`, so that shortening or restructuring a rules document always gets this comparison, whatever the size of the diff

## Cases

- [2026-12-25-slim-release-skills.md](../plan/2026-12-25-slim-release-skills.md) §Result: the comparison and what it found (lesson 1).
