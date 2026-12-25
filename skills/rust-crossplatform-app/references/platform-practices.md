# Per-Platform Best Practices & Gotchas

Each item below is a shipped lesson, not theory. Organized per host; the shared UI conventions
live in the `wens-dev-principles` skill — apply both.

## CLI

- The CLI and TUI share one binary and one loader path: `parse args → host reads file →
  core::from_str_as → run`. Subcommands (e.g. `convert`) call core functions directly — no
  UI-layer logic in them.
- Pure helpers like extension→format detection belong in core (no I/O); the read/write stays in
  the host.
- Integration-test the binary's happy/error paths (assert the source file is unchanged on
  failure), not just core units.

## Windows (files and scripts)

- **A file link may be a hardlink**, since symlinks need a privilege. `read_link` fails on one, and it looks like
  any plain file, so recognize it by file identity (volume and file index), and never take a plain file at the
  expected path for your link. Whatever replaces the file instead of writing into it breaks the link: a
  `git pull`, an editor's atomic save. The other name then silently keeps the old content, so note the links
  before such a step and link again after it. (The break was simulated, not seen with a real pull.)
- **No user path in the text of a batch file.** `cmd` reads the script in the console's code page, so a
  user name with non-ASCII letters is garbled, and a delete reports success and deletes nothing. Pass the path in
  an environment variable, or write it relative to the script (`%~dp0`).
- `start` runs a batch file with `cmd /K`, so its window stays open. End it on the line that deletes the
  script: `del /f /q "%~f0" & exit`.
- **An installer run by `irm … | iex` uses `throw`, never `exit`**: it runs in the user's own session, and `exit`
  closes the window before the error can be read. A native program that fails does not throw, so check
  `$LASTEXITCODE` after each one. Functions and `$ErrorActionPreference` stay in the session afterwards; run the
  body in a script block (`& { … }`) to keep them out.
- Without a Windows machine: a CI job on `windows-latest` that creates a user without administrator rights, with
  a name such as `Zoë王`, and runs the installer as that user, in Windows PowerShell 5.1 and PowerShell 7.

## TUI (ratatui)

- App struct = `Session` + a handful of host-only fields (rows cache, source path, scroll
  offsets). If a field influences behavior, it belongs in core.
- Panic-safe terminal teardown; disable raw mode if setup fails midway.
- Route modal-prompt keys *before* the general keymap; lock input during prompts.
- Verify core logic headlessly, then drive the built binary in a short pty test that ends by itself
  (`tui-components`, `references/contracts.md`). Never test through a long-lived background process.
  Hand the human a checklist for what only a real terminal shows.

## Web (wasm)

- FFI crate stays thin: constructor + `dispatch` + `snapshot` + a few queries. Logic in the
  wrapper is logic you can't test natively.
- **Rust changes don't reach the browser until wasm-pack + bundler rerun.** Make one build
  script the only path (`cf-build.sh`-style: wasm-pack → esbuild → dist) and use it for dev,
  CI, and every host that embeds the bundle.
- Dev server must send `Cache-Control: no-store` — browsers heuristically cache large wasm and
  a stale binary makes real fixes look like no-ops (even in incognito within a session). A
  build-stamped version visible in the UI is the "am I on new code?" check.
- Watch transitive wasm deps: crates pulling `getrandom` need its js/wasm feature enabled at
  the workspace level.
- File I/O: File System Access API where available, download fallback elsewhere; on iOS Safari
  fix the saved filename/extension via MIME + Web Share. `?url=` deep-link opening is cheap and
  useful.
- PWA (manifest + service worker) gives installability/offline for near-zero cost — do it
  before any store submission.
- **A service worker must not store a redirected response**: browsers refuse it for a page load, so the page
  fails offline. Hosts redirect `/page.html` to `/page` on their own. Store a plain copy,
  `new Response(body, { status, headers })`, and let the clean URL fall back to the stored file. Add a test that fails when
  a page loads a file that is not in the stored list.
- Two web hosts over one core (pointer desktop + touch) is *two orchestrators*: any behavior
  written in one of them is a bug waiting in the other. Diagnostics drains, session-swap
  resets, severity styling, and keyboard→intent maps belong in shared modules the specs assert
  both hosts import.
- CSS custom properties are per-host palettes, not a shared set: a `color-mix()` on a token
  that exists in only one stylesheet collapses silently (renders white/transparent). Verify
  with `getComputedStyle`, never a screenshot.

## Desktop (Tauri v2)

- Native menu bar: keep the root `Menu` in a **module-level variable for the page lifetime** —
  a locally-scoped menu tree gets GC'd and the native bar keeps rendering dead items.
- `PredefinedMenuItem` kinds are not uniformly bare strings (`About` is `{ item: { About: null } }`);
  one wrong shape aborts the whole menu build with zero signal. Wrap every menu handler in
  try/catch → status line (errors are silent unhandled rejections).
- Never bind `CmdOrCtrl+C/X/V/Z/Y/A` as accelerators for app-level menu items — text inputs
  need them. Plain-key hints go in the label only.
- Capabilities: `core:default` bundles are curated subsets — expect to add explicit lines
  (e.g. `core:webview:allow-set-webview-zoom`); custom plugins need their permission listed.
- **The fs scope skips dot-paths** on macOS and Linux: `**` does not match a part that starts with a dot, so a
  file under `~/.config` opens from the command line and cannot be saved. Set
  `plugins.fs.requireLiteralLeadingDot: false` in `tauri.conf.json` (the setting needs the `serde_json` dependency).
- **The predefined Quit item ends the process without a close event**, so a guard for unsaved work never runs. Use a
  custom item that closes the window, with `core:window:allow-close` and `core:window:allow-destroy`. Quitting
  from the macOS Dock still does not ask.
- Hide the in-app toolbar header on desktop; use the native title bar + menus
  (`wens-dev-principles ui.native-surfaces`).
- Platform-specific config via `tauri.<platform>.conf.json` auto-merge — e.g. Windows override
  empties `beforeBuildCommand` (bash/git don't run under its build shell); Android carries the
  `fileAssociations` so macOS Finder doesn't register handlers you don't implement.
- `beforeBuildCommand` cwd is the **workspace root**, not the crate dir — anchor script paths
  with `$(git rev-parse --show-toplevel)`.
- Plain `cargo build -p <shell> --release` needs `--features custom-protocol` or the exe loads
  the dev URL ("localhost refused"); `cargo tauri build` adds it automatically.
- Aggressive workspace release profiles (lto, codegen-units=1, opt-level z) make release
  bundles slow — use `--debug` bundles for local verification.
- File open at startup: a `startup_file` command for CLI-arg opens; macOS/iOS/Android get
  `RunEvent::Opened` — **cfg-gate it**, it doesn't exist on Windows and breaks the build.
- `dragDropEnabled: false` on the main window if the app uses HTML5 drag and drop. Tauri v2
  defaults it to `true`, and that OS-level file-drop handler swallows the whole drag session
  before the webview sees it (greyed rows, forbidden cursor, no `dragover`/`drop`) on Windows
  and macOS alike.
- Set `security.csp` (Tauri's default is `null`). Once set it forbids inline `<script>`, so
  every HTML entry's boot script must be an external file listed in the dist-assembly step —
  a new inline script is a blank window with a console error nobody sees in CI.

## Mobile (Tauri v2, Android-first)

- The crate body must live in `lib.rs` with `#[cfg_attr(mobile, tauri::mobile_entry_point)]
  pub fn run()`; `main.rs` is a thin desktop-only bin.
- Android file access = SAF `content://` URIs, opaque and persistent-permission-based:
  `ACTION_OPEN_DOCUMENT` + `FLAG_GRANT_*` + `takePersistableUriPermission`, then resolve the
  display name via ContentResolver `DISPLAY_NAME` (with a **null projection** — some providers
  reject narrow ones). Wrap the URI in the same handle shape the web/desktop hosts use.
- **Mobile-plugin responses deserialize through a typed Rust struct — every field the
  Kotlin/Swift side returns must be declared in `models.rs`, or serde silently drops it.**
  (Bug class: the native side computed a value correctly for weeks; Rust never forwarded it.)
- Scope down what mobile can't do (e.g. no Save-As picker) and show a translated hint instead
  of a broken picker; write-in-place on an open handle still works.
- "Open with" file associations: declare in the platform config (several MIME strings per
  extension — `.toml`/`.yaml` have no IANA type and file managers guess differently); cold
  start drains queued URLs via a command, warm start listens for an "opened" event.
- Hand-edited files inside generated projects (`gen/android`: themes.xml edge-to-edge opt-out,
  adaptive-icon removal) **must be documented as reapply-after-regen** — the generator will
  clobber them.
- Launcher icons: a source PNG with no alpha makes Android adaptive icons render as a flat
  block — either design with margin+alpha or ship plain per-density mipmaps.
- Acceptance = manual checklist on real hardware with a sideloaded debug APK (auto-signed, no
  keystore needed).

## VS Code extension

- Use `CustomTextEditorProvider` and **let VS Code's `TextDocument` own content, dirty state,
  undo, save, revert, and hot-exit.** The webview session is a view: apply user edits via
  `WorkspaceEdit`, reload the tree on text-change events (with expanded/cursor state restored
  by identity). Running a parallel dirty/undo protocol was tried and retired.
- **An edit from the webview carries the text it started from.** Changes reach the webview late, so an edit
  applied as a whole undoes what was typed beside it. The host merges it into the newer document; when both
  changed the same place, the file stays and the user is offered the other version. A textual merge can still
  add the same key twice, so check the result.
- Share the protocol as one `.ts` file imported by relative path from both webview and
  extension host — drift becomes a compile error.
- **A webview `keydown` listener cannot reliably beat a matching VS Code keybinding** — the
  workbench claims the keystroke first. Rebind via `contributes.keybindings` with a `when`
  clause (`activeCustomEditorId == '<your.editor>'`); JS `preventDefault()` is not a fix.
- Hide the app's own toolbar in the webview (`body.host-vscode` gate); surface commands through
  the editor title bar and its "…" menu (`contributes.submenus` for pickers like language).
- Opt-in editor priority (`"option"`); leave default-per-glob to users' own
  `workbench.editorAssociations`.
- Tab swapping (custom ⇄ text editor, in place, to the side) has dedicated commands — implement
  real in-place swaps, not open-beside-and-leave-both.
- `media/` is a build-time copy of `web/dist` (gitignored) — the extension ships no forked web
  source.

## Browser extension (MV3)

- Reuse the same built web bundle; the delta is manifest + thin adapter (like the Tauri/VS Code
  adapters).
- wasm requires `"wasm-unsafe-eval"` in the extension CSP; everything must be bundled —
  no remote code (store policy) — which the self-contained esbuild output already satisfies.
- Don't run core/wasm in the MV3 service worker (aggressively killed, no DOM); run it in the
  page (action popup, options page, offscreen document, or content-script-injected UI).
- Storage: `chrome.storage` replaces localStorage in extension contexts — put that behind the
  same host-adapter seam as the other hosts' persistence.
