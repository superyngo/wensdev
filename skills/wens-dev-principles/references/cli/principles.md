# CLI Principles

Conventions for command-line programs: how a command behaves when the user has not given it
enough to work with, where it is allowed to write files, how it hands the user the next step,
how it reports what it could not find out, how several copies of it share a folder or a database, and how it
surfaces what it depends on. Applies to any binary or script a user invokes from a
shell, on any platform.

## Index

| ID | Grade | Principle |
|---|---|---|
| `cli.args-degrade` | SHOULD | Missing required arguments degrade to interactive selection or full help, never a bare error |
| `cli.error-shows-valid` | MUST | An error caused by the user's input says what is valid: the options, the parameters, the next command |
| `cli.check-output-first` | SHOULD | Where the result goes is checked before the work starts |
| `cli.unknown-not-absent` | MUST | Only a definite "not there" is reported as not found |
| `cli.visible-control-chars` | MUST | Text from outside is made visible before it is printed to a terminal |
| `cli.xdg-paths` | MUST | User-level application files follow the XDG Base Directory Specification, with per-platform defaults |
| `cli.shared-database` | MUST | A local database can be opened, created and migrated by several processes at once |
| `cli.one-writer` | MUST | Commands that change the same app folder run one at a time, under one lock for the whole run |
| `cli.ambient-override` | SHOULD | Ambient config that changes output has a session-only override flag, pinned in tests |
| `cli.next-step` | SHOULD | A suggested next step is a confirm prompt when it is the tool's own command, a printed command hint when it is external |
| `cli.dependency-check` | MUST | Every tool checks its runtime dependencies and reports each missing one with an install hint — no silent failure |

## A. Argument handling

- **`cli.args-degrade`** **[SHOULD]** A command invoked without its required arguments does not print a one-line
   usage error and exit. It degrades along one of two paths, chosen by the shape of what is
   missing:

   - **Enumerable choice** — the missing argument is one value from a list the program already
     knows (a subcommand, a profile name, a detected target, a file in the working directory).
     Present an interactive menu with arrow-key selection (`inquirer`, `fzf`, `dialoguer`, or
     the stack's equivalent) and let the user pick.
   - **Not enumerable** — the missing argument is free-form text, a nested structure, or a
     mixture of types the program cannot offer a closed list for. Print the full `--help`
     output, exactly as `-h`/`--help` would.

   Two constraints on the interactive path. It is only reachable when stdin is an interactive
   terminal — when the program is being piped, redirected, or run in CI, fall back to the help
   text and a non-zero exit so scripts fail loudly instead of blocking on a prompt no one can
   answer. And it never invents a default: an interactive menu is a way to *ask*, not a way to
   guess.

- **`cli.error-shows-valid`** **[MUST]** When the user's input or action is refused, the same message says how to do
  it right. "Invalid value" alone leaves them guessing or searching the docs. The message holds:

  - **What was refused**: the input as given, and which argument, option or setting it was for.
  - **What is valid**, by the kind of mistake:
    - One of a known set (subcommand, option, enum value, profile, resource name) → list the
      choices. If there are too many to read, give the closest matches, the total, and the command
      that lists them all.
    - A format or a range → state the rule and one example that works.
    - A missing parameter or a conflicting combination → name the parameters needed, or which ones
      cannot go together, with the usage line.
    - Not allowed in the current state → name the state and what has to happen first.
  - **What to run next**, as a complete command, when there is one (`cli.next-step`).

  Build the choices from the definition the parser or validator itself uses, never from a second
  list typed into the message, which goes stale. When the program cannot know what is valid, say
  where to look it up; do not invent choices. Suggest a correction, never run it unasked. Leave out
  secrets and names the user has no right to see. An interactive menu of the choices
  (`cli.args-degrade`) also meets this. The message goes to stderr with a non-zero exit;
  a machine-readable mode carries the choices as a field. Test each refusal by asserting that its
  message holds the valid choices, not only that it failed.

- **`cli.check-output-first`** **[SHOULD]** A command that works for a while, or changes something, and then writes a
  result checks the output first: the format is known, the folder exists, the path is not itself a folder. A dry
  run checks the same. Otherwise a typo in `--out` shows only after the remote work has run, and the result
  is lost.

- **`cli.unknown-not-absent`** **[MUST]** Say "not found" only when the source said so: a 404, a file that does not
  exist. A rate limit, a server error, a refused permission or a timeout is reported as what it is. Do not
  fill the gap with a guess, and do not act as if the thing were absent: a checksum file that answered 403
  counted as "no checksum published". Every caller of the lookup needs three
  outcomes: there, not there, not known.

- **`cli.visible-control-chars`** **[MUST]** File content, file names and messages from outside can carry
  escape sequences that set the terminal's title or write its clipboard. A program that prints directly maps the
  control characters (C0, DEL, C1) to visible symbols of the same width at every point that prints, and
  leaves the stored bytes alone. Newline and tab keep their meaning where the output is text. Output
  into a pipe or a file stays raw when it is the data itself. A TUI library may do this already (`ratatui` 0.30
  drops control characters from drawn text); check, since its direct prints do not.

## B. File placement

- **`cli.xdg-paths`** **[MUST]** User-level application files go where the platform expects them, resolved in this
   order: (1) the XDG environment variable, if set; (2) the platform default below; (3) a
   legacy path the application previously used, read-only, migrated forward on first write.
   Never scatter dotfiles or state directories directly in `$HOME` on any platform, and never
   hardcode `~/.config` on Windows. On macOS a terminal tool may use the Linux column on purpose, as
   many do: its users look for `~/.config/<app>` and keep it with their dotfiles. A GUI app uses the macOS
   column. Choose once per app and use one column for all kinds.

   | Kind | XDG variable | Linux/BSD default | macOS default | Windows default |
   |---|---|---|---|---|
   | Config | `XDG_CONFIG_HOME` | `~/.config/<app>` | `~/Library/Application Support/<app>` | `%APPDATA%\<app>` |
   | Data | `XDG_DATA_HOME` | `~/.local/share/<app>` | `~/Library/Application Support/<app>` | `%APPDATA%\<app>` |
   | State | `XDG_STATE_HOME` | `~/.local/state/<app>` | `~/Library/Application Support/<app>` | `%LOCALAPPDATA%\<app>` |
   | Cache | `XDG_CACHE_HOME` | `~/.cache/<app>` | `~/Library/Caches/<app>` | `%LOCALAPPDATA%\<app>\cache` |
   | Runtime | `XDG_RUNTIME_DIR` | that dir, or a `0700` temp dir | temp dir | `%TEMP%` |

   The distinction that gets collapsed most often: **config** is user-authored and worth backing
   up; **data** is application-authored and worth backing up; **state** is application-authored
   and disposable but should survive a reboot (logs, history, window geometry); **cache** is
   disposable at any moment. Deleting the cache directory must never lose anything. Prefer a
   maintained library (`directories`/`dirs` in Rust, `platformdirs` in Python) over
   re-deriving this table by hand.

- **`cli.shared-database`** **[MUST]** Users and scripts start a command several times at once, also on the first run
   and right after an update. For SQLite, two separate steps are needed, and a busy timeout alone gives neither:

   - *Switching to WAL* can fail with "database is locked" in spite of the timeout. Retry it until a deadline.
   - *A migration* takes the write lock first (`BEGIN IMMEDIATE`) and then reads the schema version again inside it.
     A version read before the lock is stale, and the second process fails with "duplicate column name".

   Test with several real processes that open a new and an old database together, over many rounds.

- **`cli.one-writer`** **[MUST]** Two commands that are each correct alone can destroy each other's work in the app's own
   folder: a `repair` during an install removed 670 of 4000 files, and the install still reported success.

   - *One lock for the whole run.* Every command that changes the folder takes the same lock at its start, not one per
     step. Commands that only read do not take it. One that has to wait says so.
   - *A lock of the operating system* (`flock`, `LockFileEx`, the standard library's file locks), never "the lock file
     exists": it ends with the process, however that ends, so a leftover file blocks nobody.
   - *Unlock explicitly, then close.* On Unix a child process being started shares an `flock` until it runs its
     program, so after a close alone the next attempt can be refused, at random.
   - *Deleting the whole folder:* wait for the lock, then release it before deleting, because Windows cannot delete an
     open file.
   - *Where locking does not work* (no write access, some network file systems), warn and run unlocked.

   Test with real processes: while the lock is held, each changing command waits and a reading one finishes.
   A database has its own lock and needs `cli.shared-database` instead.

## C. Reproducible output

- **`cli.ambient-override`** **[SHOULD]** Anything ambient that can change what the program prints — language/locale from
   a user config file, timezone, color support, terminal width, editor, home directory — gets a
   session-only override flag (`--lang en`, `--no-color`, `--width`), and **every test that
   asserts user-visible text passes that flag**. Without it the assertion silently depends on
   the machine: an English expectation passes in CI and on the author's laptop, then fails on a
   contributor's zh-TW machine, and the failure looks like a bug in the feature rather than in
   the test. The override is session-only — it never writes back to the user's config.

## D. Follow-ups and dependencies

- **`cli.next-step`** **[SHOULD]** When a command detects that the user must do something else first or next, the
   form of the hand-off depends on who owns that action:

   - **The tool's own command** (`<app> init` when the config is missing, `<app> login` when the
     token expired) — ask, then run it in place: a yes/no confirm prompt (`dialoguer::Confirm`,
     `inquirer`, `read -p`) defaulting to yes, and on yes, call the command's function directly
     and continue the original command. The user gets one keystroke instead of copy, paste,
     rerun.
   - **An external command** (`winget install Git.Git`, `brew install git`, `sudo apt install
     …`) — print the exact command as a hint and let the user run it. The tool states what is
     needed and how to get it; installing software, elevating privileges, or touching the
     system package manager is the user's call.

   The prompt obeys `cli.args-degrade`'s TTY rule: with no interactive terminal, or when the user
   declines, fall back to the original error message naming the command to run, with a
   non-zero exit.

- **`cli.dependency-check`** **[MUST]** Any tool — binary, script, or task runner — that shells out to another program or
   needs a system runtime checks for it and says so when it is missing. A dependency that is
   absent must never produce a silent failure: a skipped step, an empty result, an exit 0, or
   a bare `os error 2` / `command not found` the user has to decode.

   - **Probe cheaply and explicitly**: `<cmd> --version` with output discarded, `command -v` in
     shell, a known file for system runtimes (Windows VC++ Redistributable →
     `C:\Windows\System32\vcruntime140.dll`).
   - **Report only what is missing**, one line each: name, what needs it, and a
     platform-specific install hint (`cli.next-step`'s external-command form — `winget` on Windows,
     `brew` on macOS, the distro package manager on Linux). Keep detection and hints behind the
     platform boundary, not as `cfg`/`if os` checks scattered through callers.
   - **Run the check where the user will see it**: the setup command (`init`) and the bare
     entry point at minimum, plus right before the operation that needs the dependency. A
     separate `doctor` subcommand alone is not enough — nobody runs it until something is
     already broken.
   - **Errors at the call site still name the dependency**: wrap a spawn failure as "`git` not
     found — install: …", not the raw OS error.

## Common Mistakes

- Exiting with `error: missing argument <TARGET>` when `<TARGET>` is one of four known values
  the program could have offered as a menu (violates `cli.args-degrade`).
- `error: invalid value 'jsn'` with no list of the accepted formats, or `unknown profile 'wrok'`
  without the profiles that exist (violates `cli.error-shows-valid`).
- A list of choices typed into the error text, missing the option added last month (violates
  `cli.error-shows-valid`).
- Blocking on an interactive prompt inside CI because the TTY check was never written
  (violates `cli.args-degrade`).
- Hardcoding `~/.config/<app>` on Windows, using it in a macOS GUI app, or dropping `~/.<app>rc` into `$HOME`
  (violates `cli.xdg-paths`).
- "Version not found" after a rate limit (violates `cli.unknown-not-absent`).
- Printing a file name as it is, so that listing a folder runs the escape sequence in it (violates
  `cli.visible-control-chars`).
- A lock taken around each step, so another command cleans up between two of them (violates `cli.one-writer`).
- Writing logs and history into the cache directory, so clearing the cache destroys them
  (violates `cli.xdg-paths`).
- An integration test asserting a message in English with no `--lang` flag, so it reads the
  developer's own config file and fails on a machine set to another language (violates `cli.ambient-override`).
- Config missing → `error: run '<app> init' first` and exit, when the program could have asked
  and run its own `init` in place (violates `cli.next-step`).
- Running `winget`/`apt` on the user's behalf instead of printing the command (violates `cli.next-step`).
- `git` absent → `os error 2`, or a sync step that silently does nothing (violates `cli.dependency-check`).