# Changelog — tagname-design

## [1.1.2] - 2026-12-31

- vocabulary.md: paths seeded for `taganize-design` 4.0.0 start with `/`; a name without a root suits a
  plain tag. No rule changes.

## [1.1.1] - 2026-12-30

- The 1.1.0 entry no longer names a private repo. No rule changes.

## [1.1.0] - 2026-12-19

- New `vocab.roots` (CONSIDER): the vocabulary stays flat, and an optional root map beside it
  (`{"root": …, "members": […]}`) lists the most abstract names and the names under them; many to
  many, two levels, active names only, a hint for the organizer. `scripts/tagname.py audit
  --roots` checks it; selftest 31 cases. Owner decision 2026-12-19, from a tag migration in a private repo.

## [1.0.0] - 2026-12-18

- First release: `guide` and `audit`. 18 rule IDs (`name.*`, `form.*`, `dim.*`, `vocab.*`) from the
  tag-name concept D1–D14; references for naming, format, dimensions, vocabulary, audit, and an
  evidence reference (SKOS labels, ANSI/NISO Z39.19, facet analysis, folksonomy studies, Stack Overflow tagging); `scripts/tagname.py`
  `audit` and `selftest`.
