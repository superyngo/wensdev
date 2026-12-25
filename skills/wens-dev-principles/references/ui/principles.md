# UI Design Principles

High-level, implementation-agnostic conventions for user-facing UIs (TUI-first roots, extended
with lessons from shipping one app across web desktop/touch, native desktop, Android, and an
editor extension). These are *principles*, not code — apply the spirit, pick the implementation
that fits the stack. Heavy detail lives in the sibling references linked per principle.

## Index

| ID | Grade | Principle |
|---|---|---|
| `ui.single-source` | MUST | Single source of truth, always, for everything |
| `ui.adapt-order` | SHOULD | Cross-platform adaptation order |
| `ui.native-surfaces` | SHOULD | Prefer native surfaces over custom chrome |
| `ui.shared-operations` | SHOULD | Shared interface for identical operations |
| `ui.focus-visible` | MUST | Focus cursor always visible, unique, unbroken |
| `ui.keys-follow-focus` | MUST | A key acts on the control that visibly has the focus |
| `ui.two-set-selection` | SHOULD | Committed + preview two-set selection model |
| `ui.sticky-cursor` | MUST | Sticky-cursor viewport scrolling |
| `ui.confirm-destructive` | MUST | Confirm destructive actions; preserve state across redraws |
| `ui.keep-work` | MUST | Failure never destroys work-in-progress |
| `ui.typed-text-survives` | MUST | Typed text is discarded only by the user |
| `ui.batch-one-edit` | MUST | An action on several items is one edit |
| `ui.late-answer` | MUST | A late answer reaches only the document that asked for it |
| `ui.error-shows-valid` | MUST | A refused input or action says what is valid |
| `ui.text-editing` | MUST | Text inputs honor full editing contract |
| `ui.overflow-scrolls` | SHOULD | Everything overflow-able scrolls, with keys |
| `ui.space-cycles` | SHOULD | Space cycles single-choice inputs |
| `ui.del-clears` | SHOULD | Del clears clearable inputs |
| `ui.global-keys` | SHOULD | Global keys consistent, with key-hint footer |
| `ui.toggle-close` | SHOULD | Click-opened surfaces toggle closed on second trigger click |
| `ui.unasked-dialog` | MUST | A dialog nobody asked for is never answered by accident |
| `ui.dialog-owns-subject` | MUST | A dialog holds the work it asks about |
| `ui.pure-render` | MUST | Render is a pure function of state |
| `ui.reorder-index` | MUST | Downward moves need index correction |
| `ui.about-panel` | SHOULD | Header/version/About checklist (Help+About panel merge: CONSIDER) |
| `ui.resize-aware` | SHOULD | Layout is resize-aware |
| `ui.panes-adjustable` | SHOULD | Side panes resize, collapse, reset and persist |
| `ui.stacked-lists` | SHOULD | Lists stacked in one pane each keep a minimum height; then the pane scrolls |
| `ui.truncate-not-push` | SHOULD | Long text truncates; it never pushes the layout |
| `ui.controls-stay-put` | CONSIDER | A control does not move when its neighbour has nothing to do |
| `ui.degrade` | SHOULD | Degrade gracefully |
| `ui.quiet-logging` | MUST | Logging never pollutes the UI |
| `ui.i18n-upfront` | SHOULD | Plan i18n upfront |
| `ui.pwa-baseline` | SHOULD | PWA is a baseline, not an afterthought |
| `ui.start-failure` | SHOULD | A failed start says so, even when the app's code never ran |

## A. Architecture

- **`ui.single-source`** **[MUST]** Single source of truth, always, for everything. State (one headless core; gesture →
   intent → snapshot → render), business rules/legality (UI asks the core, never pre-judges),
   strings (one i18n catalog), version (build-stamped from the manifest), About/info text,
   assets/styles, and the host↔core wire contract. Every duplicated copy is a future
   inconsistency bug. **Full table + why:** [references/ui/single-source-and-cross-platform.md](single-source-and-cross-platform.md).

- **`ui.adapt-order`** **[SHOULD]** Cross-platform adaptation order: shared component with per-host adaptation first; a
   dedicated shell on the same core second; additive `pointer:coarse`-style bolt-ons never.
   Lock shared field/control order across hosts; one mechanism per host per surface class.
   **Details:** same reference, §2.

- **`ui.native-surfaces`** **[SHOULD]** Prefer the platform's native surfaces over custom chrome. Native menu bar/title
   bar/dialogs/extension contribution points replace (not duplicate) the in-app equivalent on
   that platform; cede host-owned concerns (file I/O, dirty state, undo in an editor host) to
   the host. The custom control should exist only where no native home exists. **Details:**
   same reference, §3.

- **`ui.shared-operations`** **[SHOULD]** Shared interface for identical operations. The same logical action (move, select,
   confirm, delete, search) is one shared component/interface reused everywhere; divergent
   one-off implementations drift and force per-screen relearning.

## B. Focus, selection, feedback

- **`ui.focus-visible`** **[MUST]** The focus cursor is always visible, unique, and unbroken. Exactly one row/control gets
   the strong focus treatment (inverse video / solid fill); multi-selection and path/ancestor
   hints use a *distinct, weaker* highlight so they never masquerade as the cursor. No state —
   paste mode, error, filter, prompt — may make the cursor visually disappear or blend in: the
   user must locate the current focus in one glance at all times. Report errors in a status
   line/toast, not by dimming or recoloring rows (row-dim "validity" cues were tried and
   removed — they read as lost focus). One exception: after the user explicitly clears a list
   whose detail panel follows the cursor, "no row" is a valid state, as long as one arrow key
   brings the cursor back and row keys do nothing meanwhile
   ([list-selection-model.md](list-selection-model.md) §4).

- **`ui.keys-follow-focus`** **[MUST]** A key acts on what visibly has the focus. Look at the focused control first and
   only then at the pane or list that was last active. Otherwise Del or Enter reaches an item the
   user is not looking at: a list key acts on a row while another control has the focus, or Enter on
   a button reached by Tab opens the row under the cursor. A button clicked with the mouse is not
   where the user is looking, so the list keys go on belonging to the list. On the web, remember whether
   Tab or the pointer moved the focus: `:focus-visible` turns on at the next key and cannot tell.

- **`ui.two-set-selection`** **[SHOULD]** Selection uses a committed + preview two-set model for toggle-select plus range-select.
   Shift-drag writes only the preview overlay; it merges on commit. **Full state model:**
   [references/ui/list-selection-model.md](list-selection-model.md).

- **`ui.sticky-cursor`** **[MUST]** Selection lists use sticky-cursor scrolling. Cursor moves within the viewport first;
   scroll offset moves only at the edges. Keep `selected_index` (data) and `scroll_offset`
   (screen) separate; derive the screen row. **Full spec:**
   [references/ui/scrollable-list-viewport.md](scrollable-list-viewport.md).

- **`ui.confirm-destructive`** **[MUST]** Confirm destructive actions; preserve state across redraws. Explicit confirmation before
   delete/overwrite; on any redraw/reload/edit, preserve cursor, selection, scroll, and expanded
   state (restore by identity, not index) — never silently reset.

- **`ui.keep-work`** **[MUST]** Failure never destroys work-in-progress. Failed paste keeps the clipboard; cancelled add
   rolls back; mutations are atomic. The user can always retry without redoing setup. What happens to
   a remote write that failed is the `sync` domain ([principles](../sync/principles.md)). Text lost
   without any failure is `ui.typed-text-survives`.

- **`ui.typed-text-survives`** **[MUST]** Unsaved typed text is discarded only by the user, by an explicit cancel or by
   answering a question. A form closes when the operation is accepted, not before it runs. One guard
   sits where every move passes, not one per gesture. A draft belongs to one record and is saved to
   that record. Text waiting for a debounce counts as typed. **Full contract + tests:**
   [references/ui/typed-text.md](typed-text.md).

- **`ui.batch-one-edit`** **[MUST]** An action on several selected items is one edit, not a loop of single ones.
   Find every target in the unchanged data, apply all changes at once in their original order, and record one
   undo step. In a loop, each step shifts the positions of the rest, so later steps hit the wrong items, and a
   failure halfway leaves changes that undo does not know. As one edit, a failure changes nothing, and it is
   far faster: 200 of 8,000 rows went from 210 s to 0.03 s. The index shift alone is `ui.reorder-index`; a
   batch sent to a server follows `sync.skip-gone`.

- **`ui.late-answer`** **[MUST]** An answer that arrives late (a load, a save, a lookup) applies only to the document
   or session that asked. Tie the request to it, and drop the answer when it is gone. Otherwise a save that
   finishes after another file was opened marks that file as saved, and a schema for the last file changes the
   new one. An answer never refills a form that is open.

- **`ui.error-shows-valid`** **[MUST]** A refused input or action never shows only that it failed. The same message
   says what was refused, what is valid (the choices, the format with an example, the missing
   value, or the condition that must hold first), and offers the next step as a control where there
   is one. What to say for each kind of mistake, and where the choices come from, is
   `cli.error-shows-valid` ([principles](../cli/principles.md)). On a UI also:
   - Put it at the field or control it is about, and keep what was typed (`ui.keep-work`).
   - Show the rule or the choices before the mistake where there is room: a hint under the field,
     a picker instead of free text for a known set.
   - A disabled control says why it is disabled and what enables it, without hover on touch.
   - Do not let it expire before it can be read when the user must act on it.

## C. Keyboard & input contracts

- **`ui.text-editing`** **[MUST]** Text inputs honor the full editing contract: move + select + edit + clipboard. Beyond
    arrows + Home/End (and PgUp/PgDn for multi-line), every text field supports Shift+move
    selection, word/line jumps, delete char/word, cut/copy/paste, and undo/redo — using the
    platform-correct modifier (Cmd on macOS, Ctrl on Win/Linux, Emacs-style `Ctrl+A/E/K/U/W/Y`
    in a TUI line input; a full-screen TUI editor may use Shift+arrows and Ctrl+C/X/V, with a
    fallback for terminals that drop them). Cut is
    atomic (copy-first, delete-on-success); failed paste preserves the field; undo restores the
    caret, not just the text. **Full key tables, TUI fallbacks, and the `Ctrl+A`/`Ctrl+C`
    conflicts:** [references/ui/text-editing-contract.md](text-editing-contract.md).

- **`ui.overflow-scrolls`** **[SHOULD]** Everything that can overflow, scrolls — with keys. Lists, logs, detail popups, help
    overlays, info panels, inline editors: all support line-wise (arrows), page-wise
    (PgUp/PgDn), and jump (Home/End) navigation, and long lines wrap or scroll rather than
    clip. Never require a mouse to reach content.

- **`ui.space-cycles`** **[SHOULD]** Space cycles single-choice inputs. Any control picking one value from a small closed
    set (bool, enum, tri-state) advances on Space; Space also closes toggle-opened info popups.

- **`ui.del-clears`** **[SHOULD]** Del clears clearable inputs. Any input whose value may legitimately be empty clears on
    Del as one keystroke.

- **`ui.global-keys`** **[SHOULD]** Global keys are consistent, with a key-hint footer. Esc = cancel/back (peeling ONE
    layer at a time), Enter = confirm, same keys everywhere; surface currently-available keys
    persistently. Exception: a dialog the user did not open (`ui.unasked-dialog`).

## D. Popups, menus, re-renders (pointer UIs)

- **`ui.toggle-close`** **[SHOULD]** Every click-opened surface toggles closed on a second trigger click. Wire it when the
    trigger is born, not when someone complains. **This plus the rest of the popup/re-render/
    event contract** — geometry-before-dispatch, responsive size caps, mode-peel-on-dismiss,
    scroll restore, `stopPropagation` on panel inputs, attribute escaping, manual dblclick,
    wheel-nudge — **is specified in:**
    [references/ui/pointer-ui-gotchas.md](pointer-ui-gotchas.md).

- **`ui.unasked-dialog`** **[MUST]** A dialog opened by something other than the user's own action (a failure in the
    background, a finished job) can arrive in the middle of typing. A key meant for something else
    must never answer it, with yes or with no: Enter on a focused primary button confirms, Space on a
    focused cancel button drops the work. One way that works: the dialog box itself takes the focus,
    no button does, and Tab reaches the buttons. Esc may close it only when closing loses nothing.
    After an answer, the focus does not carry over into the next dialog. Where a toast or a status
    line is enough, open no dialog.

- **`ui.dialog-owns-subject`** **[MUST]** Each question holds the work it asks about, by value or ID, never through one
    shared "current problem" slot. With a shared slot, a second failure replaces the first, both
    dialogs act on the second, and the first is lost. A condition that is checked again and again has
    at most one open question.

- **`ui.pure-render`** **[MUST]** Render is a pure function of state. A wrong highlight means a wrong snapshot — fix the
    state layer, never patch the renderer to compensate.

## E. Reorderable lists

- **`ui.reorder-index`** **[MUST]** Downward moves need index correction. After delete-then-reinsert, subtract every source
    (including attached decorations/comments) removed *above* the target index — for both the
    landing slot and the follow-up selection. Upward moves passing proves nothing. **Spec +
    test checklist:** [references/ui/reorder-index-offsets.md](reorder-index-offsets.md).

## F. Chrome, layout, plumbing

- **`ui.about-panel`** **[SHOULD]** Header shows app name + version; About has a fixed content checklist; Help and About may
    share one panel. Version is build-stamped (`ui.single-source`); a version visible in sample/demo
    content doubles as a stale-cache check. About content is single-sourced and complete: app
    description, version, author, project URL, privacy policy, license — copyright and
    third-party notices only when applicable. Help and About fit naturally as **one switchable
    panel** (tabs/sections) since both are infrequent, short-lived info surfaces — **[CONSIDER]** recommended,
    not mandatory. **Full checklist + panel pattern:**
    [references/ui/single-source-and-cross-platform.md](single-source-and-cross-platform.md) §4.

- **`ui.resize-aware`** **[SHOULD]** Layout is resize-aware. Recompute layout/viewport on every resize; never hardcode
    dimensions. Popups obey the responsive size caps (`ui.toggle-close`'s reference, item 2).

- **`ui.panes-adjustable`** **[SHOULD]** Where a layout has side panes (tree, detail, inspector),
    each one resizes and collapses. A key and a visible control hide or show it; dragging its
    border resizes it within bounds, and a double-click on the border resets the default width.
    The main content keeps a minimum width, whatever the panes do. The layout persists per device.
    Fixed pane widths fail both ways: long paths need a wider tree, focused reading a narrower one.
    **[CONSIDER]** Draw the control as a panel, on the side of its pane and filled while the pane is
    open; an arrow is taken for back and forward.
    Terminal implementation: `tui-components` split-panes §Collapse, reset, persistence.

- **`ui.stacked-lists`** **[SHOULD]** In a pane with several lists, each open one keeps a minimum height (three rows,
    or all it has); when the minimums do not fit, the whole pane scrolls. With one flexible list and
    fixed neighbours, the flexible one, often the most important, shrinks to nothing. Rows keep a fixed
    height, or a flex column squashes them instead of scrolling. Browser zoom is a smaller window: test at
    125, 150 and 175 % with full lists. **[CONSIDER]** Make the lists folding sections with a divider to drag
    between open neighbours, a double-click to reset it, the state kept per device, and a folded section
    skipped by the arrow keys.

- **`ui.truncate-not-push`** **[SHOULD]** Long text truncates; it never pushes the layout. Text the
    user controls (names, paths, chips, crumbs, dialog fields) ends in … inside its box and shows
    the full text on hover or focus; it never scrolls a panel sideways or wraps a header. In a row,
    the primary text (title) keeps a minimum width, and secondary items (tags, badges, URLs) are
    capped and truncate first. CSS mechanics: [pointer-ui-gotchas](pointer-ui-gotchas.md) item 19.

- **`ui.controls-stay-put`** **[CONSIDER]** A control keeps its place when a neighbour has nothing to act on, such as a sort
    button beside a switch on an empty list. Show the neighbour disabled, with its reason
    (`ui.error-shows-valid`), rather than removing it; hide it only when it stands alone.

- **`ui.degrade`** **[SHOULD]** Degrade gracefully. Honor `NO_COLOR`; ASCII fallback for narrow/limited terminals;
    consistent color semantics (red danger, green success, yellow warning).

- **`ui.quiet-logging`** **[MUST]** Logging never pollutes the UI. In a TUI, stdout/stderr are the drawing surface — route
    logs to a file/pane; one consistent scheme app-wide.

- **`ui.i18n-upfront`** **[SHOULD]** Plan i18n upfront. Externalize all user-facing strings from day one; tolerate variable
    text length, CJK width, RTL. Retrofitting is far costlier.

## G. Web (PWA)

- **`ui.pwa-baseline`** **[SHOULD]** On the web, PWA is a baseline, not an afterthought. Ship installable from day one:
    one web manifest sourced from the same app metadata as the version/About panel (`ui.single-source`,
    `ui.about-panel`), a service worker for offline-first shell loading, and standalone display + theme
    color so the installed app sheds browser chrome. Retrofitting a service worker into a
    stateful server-rendered app post-launch is a rewrite — plan it upfront like i18n
    (`ui.i18n-upfront`).

- **`ui.start-failure`** **[SHOULD]** A start that fails shows a message and a reload control instead of a blank page. An error
    handler inside the app cannot report that the app never loaded, so both live in the HTML page
    itself and the app removes them once it runs. Test each cause: a missing script, a wasm error, a
    refused database.

## Common Mistakes

- Duplicating rules/strings/version per host instead of deriving from one source (violates `ui.single-source`).
- Bolting touch affordances onto desktop chrome behind media queries (violates `ui.adapt-order` — was tried, fully reverted).
- Building a custom menu/header on a platform that offers a native one (violates `ui.native-surfaces`).
- Error/paste states that dim rows or recolor the cursor until focus is unfindable (violates `ui.focus-visible`).
- Storing the cursor's screen position instead of deriving it (violates `ui.sticky-cursor`).
- Resetting selection/scroll/expanded state on reload or re-render (violates `ui.confirm-destructive`; see `ui.toggle-close`'s reference).
- `Ctrl+C` that quits a TUI editor with unsaved text, or `Shift+arrow` as the only way to select there
  (violates `ui.text-editing` — some terminals keep `Shift+arrow` for themselves).
- Cursor moving by byte/codepoint in CJK or emoji text, or landing mid-surrogate (violates `ui.text-editing`).
- Cut that deletes before the clipboard copy succeeds, losing the text on a locked clipboard
  (violates `ui.keep-work`, `ui.text-editing`).
- A dropdown trigger that reopens instead of closing on the second click (violates `ui.toggle-close`).
- Testing list moves only upward and shipping the downward off-by-one — twice (violates `ui.reorder-index`).
- `print` debugging inside an active TUI screen (violates `ui.quiet-logging`).
- "Invalid input" or "Operation failed" as the whole message, when the app knows the accepted values
  or the missing condition (violates `ui.error-shows-valid`).
- Hardcoded English strings needing later extraction (violates `ui.i18n-upfront`).
- About panel missing license/privacy policy, or forking the privacy/project URL per host
  (violates `ui.about-panel`).
- Treating PWA as a post-launch enhancement, then retrofitting a service worker into a
  stateful server-rendered flow (violates `ui.pwa-baseline`).
- Forking app name/version/theme color between the web manifest and the About panel
  (violates `ui.single-source`, `ui.about-panel`, `ui.pwa-baseline`).
- Deciding "was this already handled?" inside a `blur` handler by checking whether the element is
  still in the document, when the commit path itself caused the blur (violates `ui.pure-render` — own the
  transition with a flag; `ui.toggle-close`'s reference item 18).
- Reusing a truncating cell's `overflow:hidden` + `min-width:0` for the live control swapped into
  it, then blaming the control for the clipped edge (violates `ui.resize-aware`; `ui.toggle-close`'s reference item 19).
- Fixed-width side panes with no collapse, so a deep tree clips and reading has no room
  (violates `ui.panes-adjustable`).
- A tag column with no cap beside a title that may shrink to zero, so many tags hide the title;
  a long chip running past a dialog edge (violates `ui.truncate-not-push`).
- Deleting the selected rows one by one, by position (violates `ui.batch-one-edit`).
- "Saved" shown on the file that was opened while the last one was being written (violates `ui.late-answer`).
- A tree that is 0 px high at 150 % zoom because the lists below it do not shrink (violates `ui.stacked-lists`).
- Closing a form and then running its operation, or guarding unsaved text in each click handler
  (violates `ui.typed-text-survives`).
- Saving a field to "the current row" after a refresh has moved it (violates `ui.typed-text-survives`).
- Del or Enter sent to the last active list while a button or another pane has the focus
  (violates `ui.keys-follow-focus`).
- Focusing "Later" as the safe default in a background dialog, so a typed space drops the work
  (violates `ui.unasked-dialog`).
- One `stopped_batch` variable behind every "try again?" dialog (violates `ui.dialog-owns-subject`).
- A global error handler in the bundle as the only report of a failed start (violates `ui.start-failure`).
