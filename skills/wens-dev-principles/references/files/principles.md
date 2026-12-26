# Files Principles

For a program that reads, saves, links, moves or deletes files that belong to the user: an editor, a
settings screen, a tool that manages dotfiles. A fault here destroys work, often without any message. Where the
program's own files go is `cli.xdg-paths`; text typed into a field and not saved yet is
`ui.typed-text-survives`.

## Index

| ID | Grade | Principle |
|---|---|---|
| `files.prove-before-destroy` | MUST | Delete or replace only what is proven safe to lose; unknown means keep |
| `files.save-contract` | MUST | A save writes only what was changed, keeps what others changed, and leaves the file whole |
| `files.unsaved-from-disk` | MUST | Whether something is unsaved is worked out against the disk, never stored in the undo history |
| `files.copy-keeps-time` | MUST | Where the time decides which copy is newer, a copy carries the time of its source |
| `files.valid-on-open` | MUST | A condition that edits rely on is checked when the file opens |
| `files.broken-config` | SHOULD | A broken setting falls back alone; the file is left as it is |
| `files.backup-elsewhere` | SHOULD | A program keeps its backups in its own folder, not beside the original |
| `files.named-encoding` | SHOULD | An encoding the user names beats detection, and a tool can reopen what it wrote |
| `files.relative-links` | SHOULD | Relative links are handled before a directory moves |

## A. Destroying

- **`files.prove-before-destroy`** **[MUST]** Delete or overwrite a user's file only after proving that it is
  empty, an identical copy, or the tool's own. A read that failed, a comparison that failed and an owner that
  is not known all mean the same: keep the file, or back it up first. The usual way in is a default for an
  error: with `read(..).unwrap_or_default()`, a file that is not UTF-8 counts as blank and is deleted. A link is
  the tool's own only when it leads to where the tool put it. The same rule for lookups is
  `cli.unknown-not-absent`, for listings `sync.absence-is-not-deletion`.

## B. Saving

- **`files.save-contract`** **[MUST]** Each line below was a separate way to lose data:

  - **Saved means written.** Only the text that was actually written counts as saved. What was typed during
    the write stays unsaved, and saves of one file run one after another.
  - **Look before overwriting.** Compare the file's content, not its modification time, with what was last read
    or written. A document that changed outside: ask. A setting: no question is needed; read the file
    again, apply only the changed setting, and write that.
  - **Never write over a file that does not parse** from a copy held in memory.
  - **Resolve a symlink first.** Otherwise the rename replaces the link, such as a dotfile, with a plain file.
  - **Write whole or not at all:** a temp file beside the real one, then a rename. The temp file is
    created exclusively, under a random name, readable by the owner only until it gets the target's mode. A
    predictable name can be planted as a symlink. Remove only a temp file that this save created.
  - **A rename makes a new file.** Copy mode, owner and group. When that is refused, or the directory is
    read-only, write into the existing file instead, and accept that this is not crash-safe. A file the
    user may not write is refused, not replaced. On Windows the attributes are lost instead: a rename drops
    Hidden and System, so set them again. A direct write into a hidden file, and a rename over a read-only one,
    are refused by the system.

  A rename still drops extended attributes and access lists, and breaks a hardlink; say so if it matters. Test
  with a symlinked file, a private file, a file owned by someone else, an outside change, and typing during a
  slow save.

- **`files.unsaved-from-disk`** **[MUST]** Compare the content with the bytes last read or written. An undo
  snapshot that carries its own "unsaved" flag is wrong after a save: edit, save, undo showed the old value,
  reported nothing to save, and quit without asking. When the file changed outside and is read again, clear the
  history: an undo back past that point, then a save, erased the line added outside. Test edit, save, undo,
  quit, and the same with an outside edit before the undo.

- **`files.copy-keeps-time`** **[MUST]** In a sync or copy that keeps the newer file, set the copy's
  modification time to that of its source. Stamped with the time of the transfer, an old copy looks newer than a
  later edit elsewhere, and the next run overwrites that edit.

- **`files.backup-elsewhere`** **[SHOULD]** Some folders are loaded whole, such as `~/.bashrc.d`, and a
  `<name>.bak` in there is loaded too: a deleted alias stayed defined. A program that keeps backups puts them
  in its own state folder (`cli.xdg-paths`) under the file's full path, in folders only the owner can open, since
  they can hold secrets. Beside the original is fine only where nothing loads or lists the folder.

- **`files.named-encoding`** **[SHOULD]** Read by byte-order mark first, then by the encoding the user named, then
  by detection, and save with the encoding that was actually read. Detection cannot be trusted over the
  user: UTF-16 text without a mark can be valid UTF-8, and saving it as such doubled the file. The general
  rule: an explicit input option wins over a guess, and a test opens what the tool itself wrote.

## C. Reading

- **`files.valid-on-open`** **[MUST]** If edits are correct only for a file without repeated keys (or any
  other condition), check that at open, not after the first edit. Otherwise the edit goes to the wrong place:
  deleting the second of two equal keys removed the first. Refuse such a file with the place named, or, where
  the format allows it, give each item an address of its own. Then refuse an edit only when it adds a
  violation; one that was there before must not block every other edit.

- **`files.broken-config`** **[SHOULD]** A config file with an error does not stop the program, least of all the
  commands that would repair it. Fall back setting by setting, say which one and where, and leave the file
  untouched. A setting that says where files are is kept whenever its own line is valid: with defaults for
  everything, a tool wrote its files to the default place instead of the user's.

## D. Moving

- **`files.relative-links`** **[SHOULD]** A relative symlink resolves from where it stands, so moving it breaks it.
  Before moving a directory check three cases: the item is itself a link; it holds links that lead out of
  it; items link to each other. Link a target outside by its absolute path and never move it. Copy a target
  that moves too, before anything moves.

## Common Mistakes

- An unreadable file treated as empty, then replaced (violates `files.prove-before-destroy`).
- Deleting "our" link without checking where it leads (violates `files.prove-before-destroy`).
- An atomic save that turns a symlinked config into a plain file, or `sudo` that changes the owner (violates
  `files.save-contract`).
- A settings screen that writes back the whole config it read an hour ago (violates `files.save-contract`).
- Marking the document as saved when the write ends, although the user typed meanwhile (violates
  `files.save-contract`).
- Saving the "unsaved" flag inside each undo step (violates `files.unsaved-from-disk`).
- Comparing modification times to find an outside change (violates `files.save-contract`).
- A parse error that stops every command, `config` included (violates `files.broken-config`).
- Moving a folder of links and reporting success while they dangle (violates `files.relative-links`).

## Evidence limits

Six command-line and desktop tools of one owner, most faults reproduced on macOS or in a Linux container; the
Windows attributes on Windows 10. Not covered: two programs saving at the same moment, and backup paths for
Windows drives. The saved-file loss through a hardlink was only simulated.
