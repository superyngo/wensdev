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
| `sync.bounded-reads` | SHOULD | A long read goes on from where it stopped, and a delta stays short |
| `sync.failure-per-source` | SHOULD | A copy kept from several sources records each failure by source |
| `sync.local-write-fails` | MUST | A failed write to the local copy is kept and tried again, in order |
| `sync.skip-gone` | SHOULD | A target deleted elsewhere is skipped and reported; the batch goes on |
| `sync.deadline` | MUST | Every request ends, by an answer or a deadline |
| `sync.due-while-open` | SHOULD | Periodic work runs in an app that is never restarted |
| `sync.status-visible` | SHOULD | The user sees whether a sync runs, how the last one ended, and why |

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

- **`sync.bounded-reads`** **[SHOULD]** The cost of a sync does not depend on luck or on last week's import.
  - *A long read resumes.* A lost connection or a server error keeps the job and its page; it goes on after a
    pause, or at once when the app comes to the front, the connection returns or the user asks. A read of 192
    requests that starts over at each lost one never ends on a connection that loses one in eight. The list
    can move while the job waits, so `sync.absence-is-not-deletion` applies all the more. Any other refusal
    ends the job. A read of a few requests may start over.
  - *A delta stops early.* List the latest change first and stop a fixed margin before the last sync. A filter by
    whole days returns the entire account for as long as the day of a bulk change is in range. The margin
    covers a lagging index and a wrong clock; a periodic full comparison finds what falls outside it, and that
    is written down. Unless the server documents the order, one record out of order does not end the listing.

- **`sync.failure-per-source`** **[SHOULD]** When a fetch fails and the old data is kept, record the failure for
  that source. Retry only that source, after a pause. Never show carried-over data as refreshed. A source the
  user removed is a warning, not an error. One flag for the whole cache instead makes a single dead source
  fetch everything again on every command. Test a source that always fails and one that was removed, not
  only an error that passes.

- **`sync.local-write-fails`** **[MUST]** The local copy can refuse a write too: quota, a locked database, a private
  window. If that is ignored, the next start shows the old copy, and a lagging server listing confirms it: a
  deleted item came back this way. Keep the failed write and try it again, in order, so that an older one
  never lands after a newer one. At the start, read a record that holds many entries by its ID, not
  through a search.

- **`sync.skip-gone`** **[SHOULD]** A write whose target was deleted elsewhere is skipped, reported by a message, and the
  rest of the batch goes on. Stopping there makes every retry stop at the same place. This holds for
  "gone" only; any other refusal still stops the batch and says how far it got.

## C. Time

- **`sync.deadline`** **[MUST]** Every request has a deadline that turns silence into an ordinary network error. In a
  one-at-a-time queue, one request that never settles stops all sync and all writes, with no error to
  show. A write that timed out has an unknown outcome, not a failed one: it goes through
  `sync.retry-rechecks`. The app keeps the deadline itself, because a platform's timeout can fail to settle the
  request and a phone suspends timers:
  - Store the end time as a wall-clock value beside the request. Check it on the regular tick and when the app
    comes to the front.
  - Past it, free the queue first, then abort. An answer that comes later is recognized by the request's
    identity and ignored.
  - An answer that arrived while the app was suspended gets a second to be read before the request is
    given up.

- **`sync.due-while-open`** **[SHOULD]** Work that is due once a day, or after some interval, is checked on focus, on
  reconnect and on the regular timer, not only at start. Installed apps and pinned tabs stay open for
  days. A sync asked for while one is running is either run afterwards or knowingly ignored; when
  ignored, write down how long a change can stay unseen.

- **`sync.status-visible`** **[SHOULD]** Show the state on a line of its own: running (with a percentage when the
  total is known), unfinished and why, or done and when. With only the time of the last sync on screen, running,
  failed, ignored and "done just now" look alike. An error is the state of the last attempt: it goes when
  work goes on and comes back if that fails too. A quick sync and a full comparison promise different things,
  so each has its own time. A phone layout without a status bar shows the same facts elsewhere.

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
- A "busy" flag that only the awaited request clears, so one that never settles stops all sync until a restart
  (violates `sync.deadline`).
- A full comparison that starts at page one after each lost request (violates `sync.bounded-reads`).
- One "expired" flag for a cache filled from ten sources (violates `sync.failure-per-source`).
- Ignoring the error of the local database, because the server has the data (violates `sync.local-write-fails`).
- A "Sync now" button after which nothing on the screen changes (violates `sync.status-visible`).
- A daily check scheduled in the start-up code alone (violates `sync.due-while-open`).
- A fake that behaves. A fake server has to delay, reorder, lose an answer, delete between pages, lose one
  request in eight over many pages, and hold a request open even when it is aborted; a fake browser has to refuse
  writes to its storage. Each of these showed a fault that the others did not.

## Evidence limits

One client with one owner and one backend. Most failures were reproduced against a fake server, not on a
real account. Three points come from review and were not seen in use: the lagging check in
`sync.retry-rechecks` and the waiting write in `sync.recheck-after-wait`, both reproduced only against the
fake server, and the gap between read and write in `sync.shared-record`. The lag itself was measured on
the real service, whose search was minutes behind. `sync.failure-per-source` comes from a package manager with
several sources. The fault behind the app-kept deadline was reproduced with the fake server only; its cause on the
user's device is not known.
