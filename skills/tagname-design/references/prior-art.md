# Prior art

**Evidence**, checked 2026-12-18 against primary sources (a W3C Recommendation, a NISO standard's
publication page, a paper's preprint, Stack Overflow's help center) and one labeled secondary
source (an encyclopedia entry). Notes, not rules: the rules live in
[SKILL.md](../SKILL.md) §Rules. Re-check a source when a product's tagging help changes.

## Controlled vocabularies: one preferred label, many alternatives

SKOS, the W3C model for thesauri and taxonomies, gives each concept a preferred label
(`skos:prefLabel`) plus alternative labels (`skos:altLabel`) and hidden labels (`skos:hiddenLabel`,
for misspellings kept only for lookup). Its integrity conditions say the three label properties are
pairwise disjoint (S13), and a resource has no more than one `prefLabel` per language tag (S14)
([SKOS Reference §5](https://www.w3.org/TR/skos-reference/#labels)).

Bears on: `name.one-concept` (one name, aliases resolve to it), `form.label` (one display label per
language, beside the name), `vocab.entry` (a string is never both a name and an alias).

ANSI/NISO Z39.19 is the US standard for building and managing monolingual controlled vocabularies:
lists, synonym rings, taxonomies and thesauri
([NISO publication page](https://www.niso.org/publications/ansiniso-z3919-2005-r2010)).

Bears on: `vocab.entry`, `vocab.lifecycle` (managing a vocabulary over time, not only building it).

## Faceted classification: parallel questions

Secondary source: the ISKO Encyclopedia of Knowledge Organization entry on facet analysis
([Facet analysis](https://www.isko.org/cyclo/facet_analysis)) traces the method to Ranganathan and
the Classification Research Group, and quotes Vickery: facet analysis sorts the terms of a field
into homogeneous, mutually exclusive facets, each derived from a single characteristic of
division.

Bears on: `dim.parallel` and `dim.card` (each dimension is one question, a single characteristic,
side by side with the others). This skill departs on one point: a facet scheme files each term in
one facet, while here one name may answer several dimensions, because dimensions guide tagging and
never enter the name.

## Folksonomies: synonymy, polysemy, plurals

Golder and Huberman's study of Delicious bookmarks
([The Structure of Collaborative Tagging Systems, arXiv cs/0508082](https://arxiv.org/abs/cs/0508082))
names three tagging problems: polysemy, synonymy and basic-level variation. Synonymy is the worse
one, because inconsistent terms (`television` / `tv`) make it impossible to know what a query
missed; homonyms can mostly be ruled out by adding a term the unwanted sense would not appear with.
Plurals, parts of speech and spelling (`cat` / `cats`) split results the same way.

Bears on: `name.one-concept`, `form.singular-full`, `name.self-explaining` (qualifying a homonym is
the naming-side fix; an organizer may also narrow by exclusion).

The same paper lists functions tags perform: identifying what it is about, what it is, who owns it,
refining categories, qualities or characteristics, self reference (`mystuff`), and task organizing
(`toread`). The first four are shared across taggers; the last three are relative to the tagger.

Bears on: `dim.card` and the starter set in [dimensions.md](dimensions.md) (`subject`, `kind`,
`source`, `quality`, `state`), and `name.state` (task-organizing tags as ordinary state names).

## Stack Overflow: format and synonyms at scale

Stack Overflow's tagging help asks for lowercase tags, hyphens instead of spaces for multi-word
tags (`unit-testing`), no punctuation, and the name people search for, usually the full name but
the abbreviation when that is how the subject is known (`css` over `cascading-style-sheets`). It
also rejects meta-tags: a tag that cannot work as the only tag on a question, or means different
things to different people ([What are tags](https://stackoverflow.com/help/tagging)).

Tag synonyms map wrong or duplicate tags to one master tag; a tag entered as an active synonym is
changed automatically to the tag it points to
([Create tag synonyms](https://stackoverflow.com/help/privileges/suggest-tag-synonyms)).

Bears on: `form.ascii-kebab`, `form.singular-full` (the common-short-form exception),
`name.atomic` (a multi-word tag for one known thing), `vocab.lifecycle` (deprecated names resolve
to a successor), `name.no-noise` (folder-role names behave like meta-tags).
