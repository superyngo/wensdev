# Plan: replace the copied parts of `ui-design` (T71)

Status: Shipped (2026-12-26)
Summary: `ui-design` ships code and some text from `waterblower/opencut`, which has no license. This plan
replaces them with independently written versions that behave the same, as `ui-design` 1.3.0.

## Finding

Compared with upstream `b6739f30f0`, over the whole skill rather than the two files T71 first named.
"Lines" counts distinct lines longer than 12 characters; "runs" counts shared sequences of 8 words.

| File | Shared lines | Shared runs | What is shared | Action |
|---|---|---|---|---|
| `system/jsx/jsx-runtime.ts` | 31 of 46 | 169 | Most of the file | Rewrite |
| `system/build.ts` | 26 of 48 | 114 | Most of the file | Rewrite |
| `references/page-layout.md` | 0 of 30 | 20 | Opening paragraph and §Sections and rows, near verbatim | Rewrite those parts |
| `SKILL.md` | 1 of 69 | 5 | Phrases in hard rules 2 and 7 | Reword |
| `system/theme.ts` | 6 of 40 | 4 | Example colours, two shadows, the font stack | New example values |
| `deno.json` | 5 of 11 | 12 | Compiler options, import map, Tailwind pin | Keep (decision 3) |
| `shot.ts`, `page.tsx`, `button.tsx`, the example page | 1–2 each | 1–2 | Import lines, one URL constant | Keep |
| Other references, `styles.css`, scaffold `README.md` | 0 | 0 | Nothing | Keep |

Ideas (static mock-ups, tokens in one file, aligned rows) are kept, and stay credited.

## Decisions

1. **An author who has not seen the source.** The session that made the comparison has read both versions, so it
   does not write the code. A fresh subagent gets only §Behaviour and the files that stay. It is told not to open
   the old files, their git history, or upstream. This lowers the chance of copying; it is not legal advice.
2. **No library for the JSX runtime.** Preact with `preact-render-to-string` is MIT and would replace the file, but
   it changes the `Markup` type that every page imports, and loses the type errors on `on*` and `className`.
3. **`deno.json` stays.** What it shares is settings that Deno and Tailwind prescribe, and the module name
   `@design/jsx`, which existing pages import.
4. **History is not rewritten.** Old commits still contain the copied code. Removing it would need a force push and
   break `update`, which reads that history. The owner can still choose it later.
   Confirmed by the owner on 2026-12-26, knowing that this repo is public: the author allows sharing and fair use
   in a YouTube video (the owner's report; link not recorded).
5. **Version 1.3.0.** `update` can carry the change (ADR 0009, MINOR). Markers: `build` v2, `jsx-runtime` v2.

## Behaviour

The specification handed to the author.

`jsx-runtime.ts`

- Exports `Markup` (its `html` property holds the text), `Child`, `jsx`, `jsxs`, `Fragment`, `raw`, and the `JSX`
  namespace that Deno's `react-jsx` mode needs.
- A string tag gives an element; a function tag is called with its props. HTML void elements have no end tag.
- Attributes: `true` gives the bare name; `false`, `null` and `undefined` give nothing; anything else is escaped text.
- Children: arrays are flattened; booleans, `null` and `undefined` give nothing; `0` is shown; `Markup` is inserted
  as is; all other text is escaped (`&`, `<`, `>`, `"`). `raw` inserts a string unescaped.
- Type errors: any `on…` attribute, and `className`.

`build.ts`

- Reads every `system/pages/*.tsx` in name order, calls its default export, and writes `pages/<name>.html`.
- Turns each `theme.ts` group into Tailwind 4 `@theme` variables with kebab-case names: `--color-*`, `--text-*` with
  its `--line-height`, `--radius-*`, `--shadow-*`, `--font-*`.
- Compiles Tailwind's theme, preflight, `styles.css` and the utilities used on that page into one inline `<style>`.
  Classes that contain escaped characters, such as `[&>svg]:size-4`, still work.
- The page is a complete HTML document with the `bg-sheet` background, no external files and no JavaScript. The build
  fails, naming the page, if a script element, an `on…` attribute or a `javascript:` URL appears.

## Steps

| # | Step | Verify |
|---|---|---|
| 1 | Save the output of the current scaffold: the example page, plus a test page covering every case in §Behaviour | Both pages build with the current code |
| 2 | The subagent writes `jsx-runtime.ts` and `build.ts` | `deno task build` passes: types, lint, format |
| 3 | Compare old and new output with the same theme | Same HTML after parsing, same screenshots |
| 4 | Try the failures: `onclick`, `className`, a `<script>` through `raw`, a `javascript:` URL | The first two fail the type check, the last two fail the build |
| 5 | Another subagent rewrites the text parts from a list of the rules; new example values in `theme.ts` | Every rule is still there; text contrast at least 4.5:1, except `dim` (disabled only) |
| 6 | Repeat the comparison with upstream | No shared run of 8 words in the rewritten parts, apart from syntax that the APIs prescribe; each remaining match is read and listed |
| 7 | Try the new runtime and build on a scratch copy of `wenmarks`, with its dark theme lines merged in | All of its pages build and look the same |
| 8 | Version 1.3.0, markers, skill changelog, credit ("based on ideas from"), `sources.md` row to Reference, T71 to Done, root changelog, one commit | `check_structure.py` OK |

## Not in this plan

- `wenmarks` holds a copy of both files. It is private, so nothing is published there; `/ui-design update` in that
  repo is a separate task.
- Asking upstream for a license.

## Result

- Approved by the owner on 2026-12-26: this scope, history kept, push when done.
- Two subagents wrote the code and the text; both reported opening none of the excluded files.
- Same HTML body and same screenshots, old against new: the example page, the test page, and all 26 `wenmarks` pages.
  The old build never generated `bg-sheet`, so pages were white; the reference build had that one class added.
- `onclick` and `className` fail the type check; a script element, a `javascript:` URL and an `onclick` through `raw`
  fail the build; the same words as plain text pass.
- §Behaviour missed one rule, added during the work: utilities stay outside any cascade layer, after `styles.css`.
- Upstream comparison: no shared run of 8 words in the rewritten text or `theme.ts`. In `build.ts` 19 runs remain (the
  HTML head, import lines, reading `styles.css`, a common kebab-case expression) and in `jsx-runtime.ts` 14 (the list
  of HTML void elements, and the exports that pages and Deno require).
