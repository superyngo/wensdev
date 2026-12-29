# 0026 — Work goes to the repo that owns it

Date: 2026-12-29

## Context

`repo-guides` said where a fact another repo owns lives (`docs.one-home`), but not where work it owns goes.
`conduct.sync-on-touch` covered only what a task met on the way, and fell back to the owner when the other repo had no
inbox, which is nearly every repo: most have a backlog and no inbox. Work was therefore left open in the repo that
found it, where no session able to do it would look. The owner asked for the rule in core (T78).

## Decision

1. **`conduct.route-work` (SHOULD): work goes to the repo that owns it**, to the inbox that repo has or reads, else its
   backlog, else the reply. `conduct.sync-on-touch` keeps only this repo's own records.
2. **Asking per item is the default; the sending repo may open it** under `## Authorized without asking`. The receiving
   repo's rules govern how the item is written, not whether to ask. A deletion, a secret, a push, and a remote connection
   still always wait.
3. **A `nest` is exempt as the sender.** It is the owner's control center, so following work across repos is its own
   work. It still receives, in its inbox only.
4. **A profile may exempt itself from a core SHOULD**, in its own file, never from a MUST. Core held only rules true for
   every profile until now.
5. **`work` is not exempt**: it sends to an inbox only, approved per item, because company data has a boundary.

## Alternatives rejected

- **A MUST.** Every repo on the guide would become non-compliant, for a habit whose failure is recoverable.
- **Only widening `conduct.sync-on-touch`.** It would hold two directions, and cover only what a task meets on the way.
- **One copy each in `dev` and `ops`, none in core.** The same text under two IDs; 2.0.0 merged such pairs into core.
- **Backlog before inbox.** An inbox line touches no tracked file, and the receiver decides its priority.
- **The receiving repo decides whether to ask.** The sender would have to read it before knowing its own limits.

## Consequences

- `repo-guides` 5.10.0; other repos get it from their own `update`, and ask per item until they list sending.
- A repo with `VCS: none` has no such list, so it always asks.
- A session may commit one backlog row in another repo; that commit waits there, unpushed, unless that repo's rules push.
