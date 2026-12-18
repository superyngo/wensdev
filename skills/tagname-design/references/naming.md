# Naming

What a name stands for. Spelling is in [format.md](format.md); where names are kept is in
[vocabulary.md](vocabulary.md).

## `name.one-concept` (MUST)

One concept has exactly one name. Every other spelling, short form, plural, translation or old name
is an **alias** in the vocabulary and resolves to the name when typed, imported or proposed. Two
tags on one resource that mean the same thing are one finding.

| Variants found | Name | Aliases |
|---|---|---|
| `Windows`, `windows`, `Win` | `windows` | `win` |
| `MacOS`, `Mac`, `osx` | `macos` | `mac`, `osx` |
| `GitHub`, `Github`, `github` | `github` | — (case only: folded, no alias needed) |
| `App`, `apps` | `app` | `apps` |

Case and separator variants fold away by [format](format.md); they need no alias entry. Real
synonyms (`tv` / `television`) and abbreviations do.

## `name.no-dimension` (MUST)

A name is bare. It carries no dimension, namespace or category prefix: `windows`, not `os:windows`,
`os/windows`, `topic-windows` or `sys/windows`. Dimensions live in the vocabulary
([dimensions.md](dimensions.md)). An organizer may still place a tag in a tree; the name stays the
same wherever it is placed.

Why: a prefix splits one concept into as many tags as there are questions it answers (`os:windows`,
`topic:windows`, `platform:windows`), and every tagger must first decide which question applies.

## `name.self-explaining` (SHOULD)

A name is read without context, so it must say which concept it is. When a second sense of an
existing name appears:

1. Decide which sense is common in this vocabulary. It keeps the bare name.
2. The rarer or newer sense gets a qualified name: the bare word plus the shortest word that
   separates it (`go-lang` beside `go` the game; `apple-fruit` beside `apple` the company).
3. Record both entries' descriptions so the split is explicit.

Qualify only the rarer sense. A bare name that already serves two senses in use is split the same
way, and its members are re-tagged.

The same word under two parents in a folder tree (`garden/tools`, `kitchen/tools`) is a homonym
suspect: either the two are one concept (`tool`), or they need two self-explaining names
(`garden-tool`, `kitchen-utensil`).

## `name.atomic` (SHOULD)

A name names one concept. Meaning comes from combining tags: `windows` + `server`, `recipe` +
`vegetarian`. Use a multi-concept name only when the combination is a thing with its own identity,
known by that name: `windows-server` (a product line), `unit-testing` (a practice).

Test: if a resource could carry either part alone, and the combination means just "both parts",
keep the parts. Folder names that list several concepts (`recipes travel photos`, `tax & insurance`)
become several atomic names.

## `name.no-relation` (MUST)

A name states a concept, never the resource's relation to it. `windows` means "has to do with
Windows". Whether the resource is about Windows, runs on Windows or is installed on a Windows
machine comes from the other tags on the same resource (`tutorial`, `app`, `installed`).

Known limit: a set of tags cannot pair facts. "Installed on the laptop, wanted for the phone"
carried as `installed`, `wishlist`, `laptop`, `phone` loses which state goes with which device. When
such pairings matter, they belong in the application's data (a per-device field), not in names.

## `name.proper-noun` (SHOULD)

Brands, products, projects, people and places keep their official name, folded by
[format](format.md): `macOS` → `macos`, `Proxmox VE` → `proxmox-ve`, `Taipei` → `taipei`. The
official spelling is the label or the description when folding loses it.

## `name.no-noise` (MUST)

A name carries only its concept. Leave out:

- ordering prefixes (`00_`, `99_`, `01-`): sort order belongs to the organizer;
- copy and import artifacts (`Copy of …`, `(1)`, `New folder`);
- dates and archive markers (`(archived 2019-01-01)`): a state tag or the resource's own date
  carries them;
- folder roles (`misc`, `my stuff`, `temp`, `bookmarks-bar`).

## `name.version` (CONSIDER)

A version gets its own name only when the owner treats it as a distinct thing: `windows-xp` when
XP-era material is collected for itself. Otherwise tag the base name and leave the version to the
title. A version name keeps the base name first (`windows-xp`, `python-2`).

## `name.state` (SHOULD)

Personal, time-bound states are ordinary tags: `installed`, `wishlist`, `purchased`, `archived`,
`to-read`, `done`. Write them as adjectives or participles, or a short `to-` phrase for intentions,
so they read as states, not topics. List them under a state dimension
([dimensions.md](dimensions.md)). Expect them to go stale: the owner's tooling may set or clear
them from a source of truth (a store library, a device inventory).
