# Format

How a name is spelled and shown. What a name stands for is in [naming.md](naming.md).

## `form.ascii-kebab` (SHOULD)

- Lowercase ASCII letters `a-z` and digits `0-9`.
- Words joined by a single `-`; no spaces, underscores, dots or other punctuation; no leading or
  trailing `-`.
- Folding an incoming spelling: lowercase it, turn spaces, `_` and `.` into `-`, collapse repeated
  `-`, drop other punctuation, or spell it out when dropping loses meaning. `Proxmox VE` → `proxmox-ve`,
  `C++` → `cpp` (alias `c++`), `Node.js` → `node-js`.

Two spellings that fold to the same string are one name with no alias needed. (The audit script
groups variants by a looser detection key that drops separators entirely, so `nodejs` and
`node-js` show up together; that key finds candidates and is not the fold above.)

## `form.label` (SHOULD)

Names are English. Every name also has a display label in the owner's language, kept in the vocabulary entry
([vocabulary.md](vocabulary.md)). The label is shown to people; the name is what resources carry.
A label is never a second tag.

| Name | Label (zh-TW) |
|---|---|
| `windows` | Windows |
| `recipe` | 食譜 |
| `deed-tax` | 契稅 |

A concept with no good English word gets a descriptive English name and keeps the original in its
label (`deed-tax` / 契稅). A transliteration (`qishui`) is a fallback only when no description fits.
One label per language; other spellings in that language are aliases.

## `form.singular-full` (SHOULD)

- Singular nouns: `app`, `recipe`, `game`; mass nouns stay as they are (`music`, `hardware`).
- The full word is the name and the short form an alias: `kubernetes` ← `k8s`, `television` ←
  `tv`.
- Exception: when the short form is how the concept is commonly known and searched, the short form
  is the name and the full form the alias: `ai`, `dns`, `css`, `vpn`.
