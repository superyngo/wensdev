# Windows: Files, Scripts and Shells

For a program that places files or scripts on Windows, or runs commands on a Windows host. Each item is a shipped
lesson.

## Files and scripts

- **A file link may be a hardlink**, since symlinks need a privilege. `read_link` fails on one, and it looks like
  any plain file, so recognize it by file identity (volume and file index), and never take a plain file at the
  expected path for your link. Whatever replaces the file instead of writing into it breaks the link: a
  `git pull`, an editor's atomic save. The other name then silently keeps the old content, so note the links
  before such a step and link again after it. (The break was simulated, not seen with a real pull.)
- **No user path in the text of a batch file.** `cmd` reads the script in the console's code page, so a
  user name with non-ASCII letters is garbled, and a delete reports success and deletes nothing. Pass the path in
  an environment variable, or write it relative to the script (`%~dp0`).
  - **A target on another drive has no relative path.** A path library then returns the absolute one, and `"%~dp0C:\..."`
    fails with a path syntax error. Write the absolute path alone, and let the code that recognizes your own launchers
    accept that form too. If this path has non-ASCII letters, it can still be garbled (not tested).
  - Double every `%` in a path you write into the file, relative or absolute.
- `start` runs a batch file with `cmd /K`, so its window stays open. End it on the line that deletes the
  script: `del /f /q "%~f0" & exit`.
- **An installer run by `irm … | iex` uses `throw`, never `exit`**: it runs in the user's own session, and `exit`
  closes the window before the error can be read. A native program that fails does not throw, so check
  `$LASTEXITCODE` after each one. Functions and `$ErrorActionPreference` stay in the session afterwards; run the
  body in a script block (`& { … }`) to keep them out.
- Without a Windows machine: a CI job on `windows-latest` that creates a user without administrator rights, with
  a name such as `Zoë王`, and runs the installer as that user, in Windows PowerShell 5.1 and PowerShell 7.

## Driving Windows from another program

For commands that your program generates and sends to PowerShell or `cmd`, locally or over SSH.

- **Output is in the console's code page, not UTF-8.** For PowerShell, start the command with
  `[Console]::OutputEncoding=[Text.Encoding]::UTF8;`; programs it starts may then print in English. For `cmd`, do not
  send `chcp 65001`: `findstr` with a Chinese pattern stopped matching. Leave the command alone, ask `chcp` once, and
  decode output that is not valid UTF-8 by that page.
- **PowerShell also takes U+2018 to U+201B (`‘ ’ ‚ ‛`) as a single quote**, in 5.1 and 7. Inside a `'…'` string double
  every one of them, not only `'`; otherwise a file name can end the string and run as a command.
- **Paths:** `[ ]` is a wildcard unless the path goes to `-LiteralPath`. `Get-ChildItem` skips hidden files without `-Force`.
- **Exit codes:** PowerShell reports 1 for any native program that failed. End the command with `; exit $LASTEXITCODE`, in
  every PowerShell of a nested call: with an SSH server whose default shell is PowerShell, that is the outer command too. It
  covers native programs only: after a cmdlet that failed, the exit code becomes 0, so give cmdlets
  `-ErrorAction Stop`.
- **Read values, not localized text.** Take sizes and dates from PowerShell objects instead of parsing `dir`; run `sh`
  probes with `LC_ALL=C`. `wmic` may be missing, so have a second way to ask. A value that could not be parsed is
  unknown, not healthy (`wens-dev-principles cli.unknown-not-absent`).

Checked on one zh-TW Windows 10 host with code page 950. Not tried: a host whose default shell is `cmd`.
