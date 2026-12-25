# Typed Text Survives

Text the user has typed and not yet saved is work. `ui.keep-work` covers an operation that fails;
this contract covers everything else that can take the text away: closing, moving, redrawing,
syncing, leaving (`ui.typed-text-survives`). Only the user discards it, by an explicit cancel or by
answering a question. Every case below was a shipped bug.

## 1. A form closes when the operation is accepted

Run the operation first and close on acceptance. A form that closes and then runs loses the text at
the first refusal (offline, too long, invalid).

- Accepted means that the app's own rules took it and it is applied or queued. It does not mean that
  a server has confirmed it; do not hold the form open for a round trip.
- Refused: the form stays open with the text, the focus and the reason (`ui.error-shows-valid`).
- What happens to an accepted write that fails later belongs to the `sync` domain.

## 2. One guard, where every move passes

Put the check for unsaved text at the single place where intents are dispatched, not in each gesture.
A guard per gesture leaves a hole for each gesture added later: another row, a right-click, a search,
a tree key, a view switch. The guard saves the text or asks; it never drops it.

Some causes are not gestures and need their own answer:

| Cause | Answer |
|---|---|
| A layout or language change that rebuilds the page | Wait until the edit ends, or carry the text over |
| The connection is lost | Leave the field as it is; refuse the save, not the text |
| The tab or window closes or reloads | Ask first, also while a batch of writes runs. Some browsers (iOS Safari) cannot ask: there, keep a local draft if the text is long |

An app that edits whole files has the same rule for the document. Every route that drops it asks one shared
question: open, open recent, new, close the window, quit. Quitting from the system (a dock or taskbar menu,
logging out) is a route too, and often does not pass the window's close event. How the save itself
works is `files.save-contract`.

## 3. A draft belongs to one record

- The field carries the ID of the record it was opened for, and saving goes to that ID, never to "the
  current row". A refresh can move the cursor while the user types.
- The record changes elsewhere: keep the typed text and say that the record changed. It is deleted
  elsewhere: keep the text and say that.
- The client's own save coming back is not a change from elsewhere. Compare it with what was last
  sent, after the same normalization (trimming, line breaks).

## 4. Text waiting for a debounce is state

- A redraw leaves the field alone; it does not write back the last value that was processed.
- Every action that reads or changes the value (save this query, open a result, switch the view) runs
  the waiting text first.
- Esc and the clear button discard the waiting text together with its timer.

## Tests to write

1. Refuse the operation (offline, invalid): the form is open, with the same text and focus.
2. With unsaved text, try every way to move: the text is saved, still there, or asked about. Drive the
   list from the registry of intents, so a new one is included.
3. Change, then delete, the record from another client while its field is open.
4. Save, and let the client's own change come back: no message about a change from elsewhere.
5. Type and press another control before the debounce is over.
