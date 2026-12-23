# Sync Principles

For a client that keeps a local copy of data owned by a server, shows it at once and writes changes
back, while other devices change the same data. The failures here are quiet: the screen looks right
and the data is wrong. How a dialog or a form behaves when a write fails belongs to the `ui` domain
(`ui.keep-work`).

## Index

| ID | Grade | Principle |
|---|---|---|
| `sync.changed-fields` | MUST | Send only what the user changed |
| `sync.retry-rechecks` | MUST | A retry checks the current state first; it never just resends |
| `sync.recheck-after-wait` | MUST | A write that had to wait checks again before it goes out |
| `sync.shared-record` | MUST | A record holding many entries is read, merged and written, never overwritten |
| `sync.absence-is-not-deletion` | MUST | A record missing from a listing is asked for before it is dropped |
| `sync.never-older` | MUST | An older copy never replaces a newer one |
| `sync.complete-before-write` | MUST | An operation that depends on the whole set waits for the whole set |
| `sync.skip-gone` | SHOULD | A target deleted elsewhere is skipped and reported; the batch goes on |
| `sync.deadline` | MUST | Every request ends, by an answer or a deadline |
| `sync.due-while-open` | SHOULD | Periodic work runs in an app that is never restarted |

## A. Writing

- **`sync.changed-fields`** **[MUST]** Send only the fields the user changed, on the first try and on every retry. A
  form that sends all its fields writes back old values over what another device changed since the
  form opened. Compare with the value the form was opened with, after the same normalization
  (trimming, line breaks), or an untouched field counts as changed. For a set, such as tags, carry
  the additions and removals, not the whole set, as far as the server's API allows.

- **`sync.retry-rechecks`** **[MUST]** After a network error or a timeout the request may have landed and only its
  answer been lost. A blind resend creates a second copy, repeats a delete that may mean something
  stronger the second time (trash, then permanent), or overwrites newer data. Before a retry, judge
  each remaining write again: already in place → drop it; the record changed since → apply only the
  user's own difference to the current value; otherwise send it.
  - Check with a read that does not lag, such as the record by its ID. A listing or a search index
    can lag behind the write (`sync.never-older`), so a create that landed can look absent there.
  - Where the server takes an idempotency key or a conditional write, use it.
  - Where neither exists and the check cannot settle it, ask the user instead of resending.
  - Until the check is done, say that it is *not certain* whether it was written, never that nothing
    was.

- **`sync.recheck-after-wait`** **[MUST]** A check is good only for a write that goes out right after it. When the write
  has to wait (a rate limit, a lost connection, a computer that slept, the client's own queue or
  limiter), another device can change the record meanwhile, and the write goes out on an old answer:
  it drops the other change, or deletes for good what was just moved to the trash. After any wait,
  read again and then write. Ordinary pacing between two requests need not count: set a limit of a
  second or two, count everything longer as a wait, and write the limit down. Look for the wait in every layer between the check and the network; a
  limiter outside the sync code is easy to miss. The one round trip that remains is
  `sync.shared-record`'s gap: close it with a conditional write where the server has one.

- **`sync.shared-record`** **[MUST]** When one remote record holds many entries (settings, a catalog, an index), a
  write reads the current record, changes only its own entries and writes the result. Keys this
  version does not know stay as they are. Another device can write between the read and the write:
  make the write conditional (version, ETag) where the server allows it; otherwise keep the two
  adjacent and write down the gap that remains. If the record is gone, keep the local copy, look
  first for a replacement another device has made, and rebuild only once and only after the user
  agrees.

## B. Reading

- **`sync.absence-is-not-deletion`** **[MUST]** A record that a full listing did not return is not proven deleted. With
  offset paging, a delete between two pages shifts the rest, and a live record falls through. Ask
  for each missing record by ID; drop it only when the server says it is gone or in the trash. Any
  other answer keeps it.

- **`sync.never-older`** **[MUST]** Before a listed record replaces a cached one, compare them and ignore an older
  copy: listings and search indexes can lag behind the client's own write. Compare a version or
  revision where there is one, else the server's update time, never the client's clock. The answer to
  the client's own write always applies.
  - An equal value normally applies: a coarse server clock gives two real changes the same time.
  - The exception is a record the client wrote without learning its new version or time (a bulk call
    that returns no records). Its cached value is from before the write, so an equal one is the old
    copy: ignore it until a newer one arrives.

- **`sync.complete-before-write`** **[MUST]** An operation whose result depends on the whole set (a bulk edit, a count, a
  duplicate check, "delete everywhere") waits until the whole set is loaded, or runs on the server. On
  a partial copy it misses what has not arrived. Where the design is a full local copy, blocking every
  edit until the first load is complete is the simple way to comply; a client that holds a part on
  purpose may edit single records it has. An interrupted load goes on from where it stopped, by itself.
  Keep the gate for user edits separate from the one that lets requests out, or the load waits for
  itself.

- **`sync.skip-gone`** **[SHOULD]** A write whose target was deleted elsewhere is skipped, reported by a message, and the
  rest of the batch goes on. Stopping there makes every retry stop at the same place. This holds for
  "gone" only; any other refusal still stops the batch and says how far it got.

## C. Time

- **`sync.deadline`** **[MUST]** Every request has a deadline that turns silence into an ordinary network error. In a
  one-at-a-time queue, one request that never settles stops all sync and all writes, with no error to
  show. A write that timed out has an unknown outcome, not a failed one: it goes through
  `sync.retry-rechecks`.

- **`sync.due-while-open`** **[SHOULD]** Work that is due once a day, or after some interval, is checked on focus, on
  reconnect and on the regular timer, not only at start. Installed apps and pinned tabs stay open for
  days. A sync asked for while one is running is either run afterwards or knowingly ignored; when
  ignored, write down how long a change can stay unseen.

## Common Mistakes

- A title edit that sends the whole form and erases a note written on another device (violates `sync.changed-fields`).
- Resending a create after a lost answer, leaving two copies (violates `sync.retry-rechecks`).
- Looking for the lost create in a search index that has not caught up, then sending it again
  (violates `sync.retry-rechecks`).
- "Nothing was written" shown after a network error that hid a success (violates `sync.retry-rechecks`).
- Checking that a record is not in the trash, waiting a minute for the rate limit, then deleting it
  (violates `sync.recheck-after-wait`).
- Offering to rebuild a lost catalog at every sync, and creating one per answer (violates `sync.shared-record`).
- Removing every cached ID the last full listing did not contain (violates `sync.absence-is-not-deletion`).
- Upserting whatever a listing returns (violates `sync.never-older`).
- Allowing "delete this tag everywhere" when half of the records have loaded (violates `sync.complete-before-write`).
- A batch that fails at the same deleted record on each retry (violates `sync.skip-gone`).
- Testing only answers and errors, never a server that stays silent (violates `sync.deadline`).
- A daily check scheduled in the start-up code alone (violates `sync.due-while-open`).
- A fake server that never delays, reorders, loses an answer or deletes between pages: it cannot show any of these.

## Evidence limits

One client with one owner and one backend. Most failures were reproduced against a fake server, not on a
real account. Three points come from review and were not seen in use: the lagging check in
`sync.retry-rechecks` and the waiting write in `sync.recheck-after-wait`, both reproduced only against the
fake server, and the gap between read and write in `sync.shared-record`. The lag itself was measured on
the real service, whose search was minutes behind.
