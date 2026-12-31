# Hosted backends

For a client built on a service that knows only resources, each with a flat list of tag strings.
The strings carry the kind (`path.kind`): `/lang/rust` and `rust`. Check once that the service keeps a
leading `/`, when a resource is saved and when a tag is renamed in bulk; some clean up tag names. The model stays in the client ([model.md](model.md)): it keeps the trie and the node IDs
(`op.node-ids`), and reads and writes strings. **Guidance, not rules**: what counts is that the
pool after an edit is what the `op.*` rules say. Two things need care: edits become calls, and some
of the model has no string to live in.

Retries, stale reads and two devices writing at once are not specific to tags; see
`wens-dev-principles`, domain `sync`.

## Edits as calls

A rename of a node is one change in the model and many strings on the backend: `/x/a` to `/x/c` also
changes `/x/a/b` to `/x/c/b`. A keyword rename (`op.rename-keyword`) is one such list over the whole
pool, and a resource with two of the strings must end with both changed. Many services offer a bulk call, "replace this tag by that one
everywhere". Two ways it goes wrong, both reported as success:

**A later call catches what an earlier one wrote.** Take three resources tagged `/x/a`, `/x/a/b` and
`/x/a/a/b`, and move the node `/x/a` up onto `/x` (`op.folder-merge`). The strings to change:

| Call | From | To |
|---|---|---|
| 1 | `/x/a` | `/x` |
| 2 | `/x/a/b` | `/x/b` |
| 3 | `/x/a/a/b` | `/x/a/b` |

In the order 1, 2, 3 the result is right. With 3 before 2, call 2 also catches the resource call 3
just wrote, and both end at `/x/b`. So before sending anything:

1. Simulate the calls on the strings, in order, and compare the result with the model after the
   edit.
2. When a call writes a string another call reads, send the reading call first.
3. When no order works (two tags that swap names), write those resources one by one, each with its
   full new tag list.

**A bulk call matches resources the edit does not cover.** Use one only when every resource it
matches is part of the edit, comparing strings as the backend compares them: a service that ignores
case replaces `Rust` along with `rust`. Otherwise write per resource.

After a batch that stopped halfway, plan again from the strings the backend holds now. Sending the
old plan again repeats the first failure: call 2, repeated after call 3, moves the wrong resource.

An undo from a snapshot (`op.undo`) is a plan like any other and gets the same check.

Test it with random edits on a tiny vocabulary with repeated names (`a`, `b`; paths such as
`/a/a/b`, and the plain `a`), comparing the simulated strings with the model. Varied names almost never collide, so
they do not find this. Look resources up by string in an index; the simulation runs on every edit.

## A home for what tags cannot hold

Empty tags (`pool.empty-tags`), descriptions (`agent.descriptions`) and saved queries
(`view.saved-query`) have no resource to sit on. Such a service usually leaves one place: the text
field of one reserved resource, here called the catalog.

- **It is not in the pool.** It shows in no list, query, count, untagged inbox, duplicate check,
  health check, form or agent call, and no edit or selection can reach it.
- **It is keyed by the tag string**, since the backend has no node IDs, so `rust` and `/rust` are two
  entries. Every tag edit that changes a string also changes the catalog's entries at and below it, in the same undo step. A merge that meets
  two descriptions keeps one by a rule the interface states.
- **It has a size limit.** Check the new text against it before the first call of the edit, and
  refuse the edit whole; a refusal after the tags changed leaves half an edit.
- **It can be deleted or changed from outside.** How to write it, find it and rebuild it is
  `sync.shared-record` in `wens-dev-principles`. The loss costs empty tags, descriptions and saved
  queries only: every tag with a member is rebuilt from the resources.
