---
name: ui-design
description: Use when designing new UI or changing the look of existing UI before writing app code for it, when working in a static design system (design/system, design/pages, TSX + Tailwind mock-ups), when adding design tokens or components, or when handing an approved design to app code (GPUI, React, native). Also when setting up such a design system in a new repo.
allowed-tools: Read, Grep, Glob, Edit, Write, Bash
metadata:
  version: "1.3.0"
  capabilities: "init update workflow guide"
---

# UI Design

A shared visual language between the human and the agent: UI is designed as static TSX +
Tailwind mock-ups, reviewed as rendered pages, and only then implemented in app code. Based on
ideas from the `ui-design` skill of [`waterblower/opencut`](https://github.com/waterblower/opencut);
the code and text here are written independently.

Paths below assume the default layout (`design/system/` source, `design/pages/` build output);
a repo may relocate them — read its `CONTEXT.md` first.

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `init` | A repo with no design system | [scripts/scaffold/](scripts/scaffold/README.md) |
| `update` | `/ui-design update` in a repo whose `design/` came from the scaffold | §Update |
| `workflow` | Designing or changing UI: design, build, review, hand off | §Hard rules 1 and 8; [review.md](references/review.md), [handoff.md](references/handoff.md) |
| `guide` | Choosing tokens, layout, or types for a mock-up | §Which reference |

## Hard rules

1. **Design first.** UI that does not exist in code is designed first; changes to existing UI
   start in the design pages. No app code until the user has reviewed the rendered page.
2. **Static only.** Ship zero JavaScript in the output; the build enforces this. Draw every
   interaction state (hover, selected, disabled, editing, error, empty, loading) as its own
   static mock-up next to the others, never as behaviour.
3. **Tokens, not literals.** Inside mock-ups: no `[#hex]`, no `[Npx]` text sizes or radii, no
   hex strings in props. Missing value → add a token to `theme.ts` in the same change.
4. **Mappable subset.** Mock-ups use only CSS the target app framework can reproduce. Anything
   else is flagged in a margin note. Page chrome (the sheet around mock-ups) may use any CSS.
5. **Typed and checked.** `deno task check` (type check + lint + fmt) passes before `build`.
6. **One owner per value.** A component, colour or state set exists once; repeated parts are
   extracted, never copied. `design/system/components/` is the source; the `00-design-system`
   page only *shows* it.
7. **Show each fact once.** Add no hint, label or button that was not requested. Put notes in
   the page margin, because any words inside a mock-up are read as part of the interface.
8. **Stop and review.** After each design step: build, screenshot, inspect, then report the page
   as a clickable link and wait. Options are drawn side by side, each with a one-line note.

## Which reference

| Task | Reference |
|---|---|
| Laying out a design page: sheet vs mock-up, sections, aligned comparison rows | [references/page-layout.md](references/page-layout.md) |
| Choosing colours, sizes, radii, spacing; Tailwind usage; why not another CSS framework | [references/tokens-and-css.md](references/tokens-and-css.md) |
| Writing components and pages in TypeScript; state and variant types | [references/typescript.md](references/typescript.md) |
| Build, screenshot and self-review before reporting | [references/review.md](references/review.md) |
| Handing an approved design to app code; Tailwind → GPUI / React mapping | [references/handoff.md](references/handoff.md) |
| Setting up the design system in a repo that has none | [scripts/scaffold/](scripts/scaffold/README.md) |

## Update

The scaffold files that carry `// ui-design template <artifact> v<N> @<version>` on line 1
(`deno.json`, `build.ts`, `shot.ts`, `jsx/jsx-runtime.ts`, `components/page.tsx`) are copied
templates. The example tokens, styles, component, and page are the repo's own; `update` never
touches them.

1. Find the markers under the design root (`design/` unless the repo's `CONTEXT.md` says
   otherwise). A scaffold file without one is v0: the template as it was before markers.
2. Read [CHANGELOG.md](CHANGELOG.md) from the oldest `@` version onward (the whole file if
   unknown). MAJOR steps crossed follow `references/migrations/` first.
3. For each file behind, take the template's change since its `v<N>`, from the parent of the
   commit that introduced `v<N+1>` to now:

   ```sh
   d="$(dirname "$(realpath <skill>/SKILL.md)")"; f=scripts/scaffold/<path>
   c="$(git -C "$d" log --format=%H -S 'ui-design template <artifact> v<N+1>' -- "$f" | tail -1)"
   git -C "$d" diff "$c^" HEAD -- "$f"
   ```

   A v0 file works the same way with `N = 0`. No git history: use the `### Artifacts` lines.
   A hunk that no longer fits the file is shown with the repo's lines, for the owner to merge.
4. Show each change as a hunk the owner accepts or skips. Owner edits outside the hunks survive.
5. Restamp each reviewed marker `v<N> @<version>`, run `deno task build`, and commit once with
   explicit paths, naming skipped hunks in the body.

## Related skills

- `wens-dev-principles` (`ui` domain) owns interaction behaviour — focus, keyboard, popups,
  selection. This skill owns how UI *looks* and how that look is agreed before code.
- `tui-components` owns terminal UI; this design system targets pixel UIs.
- `taganize-design` owns the data model behind tree and tag views (path tags, implied ancestors,
  filters, edits); this skill owns how those views look.
