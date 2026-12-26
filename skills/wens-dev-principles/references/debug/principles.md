# Debugging Principles

How a defect is diagnosed, fixed, and pinned so it cannot come back — and so the *next* reader
can tell evidence from guesswork. Applies to any codebase; every principle below was paid for by
a shipped bug. The concrete cases are in [case-library.md](case-library.md).

## Index

| ID | Grade | Principle |
|---|---|---|
| `debug.real-repro` | MUST | Reproduce on the real artifact, before and after, with identical input |
| `debug.remeasure-cause` | MUST | Re-measure the filed cause before implementing the filed fix |
| `debug.cause-unproven` | SHOULD | "It works now" closes the symptom, not the cause |
| `debug.moving-instrument` | MUST | Choose an instrument that can move, and say what it can resolve |
| `debug.isolate-mechanism` | SHOULD | Isolate the mechanism, not the call site |
| `debug.enumerate-siblings` | SHOULD | Fix every path with the same cause, not only the reported one |
| `debug.shared-layer-fix` | MUST | Fix a divergence in the shared layer, and pin it with a parity test |
| `debug.record-not-bundle` | MUST | A defect found while fixing another is recorded, not bundled |
| `debug.extract-not-copy` | SHOULD | A bug caused by duplication is fixed by extraction, never by a second copy |
| `debug.freeze-table` | SHOULD | Freeze the measured table as a test, including the negative rows |
| `debug.snapshot-before-rule-change` | SHOULD | Before changing a rule that guesses, store its result over all real input |
| `debug.beyond-one-step` | SHOULD | Tests cover random edits and repeated do-and-undo, not one correct step |
| `debug.test-seen-failing` | MUST | A regression test has been seen failing without the fix |
| `debug.tests-off-real-files` | MUST | Tests cannot reach the developer's real config, state or data |
| `debug.flaky-is-a-finding` | SHOULD | A test that fails now and then is traced, not given more time |
| `debug.no-silent-partial` | MUST | Silent partial success is a worse bug than the failure it hides |
| `debug.diagnostic-channel` | CONSIDER | Give the app an in-session diagnostic channel, and verify it records |
| `debug.observe-ordering` | SHOULD | Never build a guard on assumed platform ordering — observe the sequence |
| `debug.every-engine` | MUST | A platform-behavior bug is verified on every engine you ship to |
| `debug.recorded-responses` | SHOULD | A response recorded from a real account keeps only what the probe wrote |
| `debug.tests-where-run` | MUST | Tests are verified where they run — unfiltered, on every CI platform, before a tag |
| `debug.ship-tested-build` | SHOULD | Ship the build that was tested, and ask the service what it serves |

## A. Evidence

- **`debug.real-repro`** **[MUST]** A fix is not complete until the original symptom has been reproduced on the **real
   artifact** and its absence confirmed on the same artifact — the built binary, the rebuilt
   wasm in a real browser, the installed extension, the APK on hardware. Same input, same
   keystrokes, both builds, before/after pasted into the commit message. Green unit tests are
   evidence about the code, not about the product; a build boundary (a wasm bundle that is
   *copied* rather than rebuilt, a cached service worker, a stale `media/` copy) sits between
   them and routinely swallows the fix.

- **`debug.remeasure-cause`** **[MUST]** Before implementing a fix recorded by an earlier audit, plan, or bug record,
   re-measure its stated cause against the current tree. A record's diagnosis is a *hypothesis
   with a date*; the code moved, and roughly half of them are wrong in a way that changes the
   fix. Verdicts to expect: already fixed, fixed differently, worse than filed, or right symptom
   with the wrong mechanism. Correct the record in the same commit — and if the premise is
   refuted, close it as refuted rather than silently doing something else.

- **`debug.cause-unproven`** **[SHOULD]** A symptom that is gone does not prove the suspected cause, least of all
   when the fix came with a restart that had always helped for a while. Before choosing a fix, ask the
   question whose answer separates the candidates ("does it ever show an error?"). If the cause stays
   unproven, close with what was seen, call the cause unknown, and leave a watch item with its trigger and
   the evidence to collect next time.

- **`debug.moving-instrument`** **[MUST]** Pick an instrument whose reading can actually move with the change, and state its
   resolution alongside the number. Process RSS cannot see a 200-entry cap (allocator retention
   dominates); a screenshot cannot see `background: transparent`; "it looks fine" is not a
   reading. When the obvious instrument is too coarse, measure the proxy that is exact —
   `getComputedStyle`, a captured console, a byte comparison of the saved file, an explicit
   counter — and say in the record why the coarse one was rejected.

- **`debug.isolate-mechanism`** **[SHOULD]** When two runs of the *same* code differ, the bug is in the context, not the call
   site. Isolate by running the identical operation in both contexts and reporting both numbers
   (the same tree walk: 5.6 ms alone, 97 ms with a live index alive). Counting call sites is
   pattern-matching; a mechanism is what lets you predict which other call sites are affected —
   and which are not.

## B. Shape of the fix

- **`debug.enumerate-siblings`** **[SHOULD]** Before planning a fix, list every path to the same wrong outcome and check each one.
   The report names the path someone met: "two forms lose the text" were five, and one way to a
   blank start page was three. Paths with the same cause are one fix. A path with a different cause
   is another defect and is recorded (`debug.record-not-bundle`). A wider diagnosis does not widen the
   approved work: report the new scope before fixing it.

- **`debug.shared-layer-fix`** **[MUST]** When N hosts, backends, or platforms disagree about one behavior, fix it once in
   the layer they share (the core guard, not each host's; the shared rule, not each backend's),
   and pin it with a **parity test that iterates every implementation in one loop**. Per-format
   fixtures are selected by an exhaustive match so a new implementation cannot compile until its
   expectations exist. A test that loops over two implementations and handles the third in a
   block below the loop is the gap, not the guard.

- **`debug.record-not-bundle`** **[MUST]** A defect discovered while fixing another one is *recorded, not bundled*: filed
   with its evidence into the backlog record, and fixed in its own commit. Bundling hides a
   second bug's verification inside the first one's, and the second one is the one that ships
   unverified. "Found while measuring, recorded not fixed:" is a normal and healthy line in a
   commit message.

- **`debug.extract-not-copy`** **[SHOULD]** If the bug exists because behavior was written per host and one copy was
   forgotten, the fix is to extract the behavior into a shared module — not to paste the missing
   copy. Pasting reproduces the exact condition that caused the bug and doubles the cost of the
   next rule added to it. Retarget the test at the shared module and assert every host wires it
   up.

- **`debug.freeze-table`** **[SHOULD]** Whatever table you measured to understand the bug becomes the regression test —
   all of it, including the rows that were already correct. Those negative rows are what stop the
   fix from over-reaching (the guard that keeps a *trailing* comment's space out of a span, the
   spellings that must stay untouched). A fix pinned only by its own happy row will be widened
   by the next person.

- **`debug.snapshot-before-rule-change`** **[SHOULD]** A rule that sorts real input by guesswork (file names, formats,
   languages) breaks cases nobody reported. Before the change, store its result over all real input at hand.
   Change one rule at a time, read the whole diff of each step, and stop when something is lost that was right.
   Also check what the old rule already produced: installed items the new rule no longer offers would have
   made every update fail. The snapshot cannot show errors it already holds. For a parser that splits files, the
   format's own read-only checker can (`bash -n` on every piece): a byte-exact round trip proves only that nothing
   was lost. A piece that passes can still be too large.

- **`debug.beyond-one-step`** **[SHOULD]** Commands that are each correct can fail when repeated or combined, and tests of
   one step on a fixture do not show it. Two kinds of test do:

   - *Random edits on generated documents*, for anything that edits a user's data. After each edit, assert that
     everything outside the edited place is unchanged, and compare the values with a parser the project did not
     write. The generator limits what is found, so widen it when a fault came from a shape it never made.
   - *A command and its inverse, over several cycles.* Do, undo, do again, and assert that every cycle ends in
     the same state. Link and unlink each worked, and three cycles turned one item into 15.

- **`debug.test-seen-failing`** **[MUST]** A regression test for a fixed defect counts only after it has been seen failing
   without the fix, for the reason that was reported. Run it against the build from before the fix. If
   that build cannot run it, take the fix out of the current tree, watch the test fail and put the fix
   back. A test that passes both ways guards nothing. To check a whole suite, remove handlers one at a
   time; each removal has to turn a test red.

- **`debug.tests-off-real-files`** **[MUST]** Tests get a temporary folder, and the one function that finds the
   default folder fails when a test calls it. A new test that forgets the folder then turns red instead of
   writing to the developer's real config, as two did. In Rust, `cfg!(test)` in that function covers unit tests only: an
   integration test runs the normal binary, so give the program its own override (`<APP>_HOME`) and set it in the
   harness.

- **`debug.flaky-is-a-finding`** **[SHOULD]** A test that fails now and then is an open finding until its cause is known.
   Reproduce it under load, trace the failing run, and then wait for the condition the assertion
   depends on, never for a fixed time. A longer timeout hides the cause, which can be in the product: a
   test that failed in 3 of 264 runs showed that the app ignored a sync asked for during another one.
   A fixed wait also breaks without any defect: 250 ms was enough until the app rightly made two more
   requests. A test that nothing happens has no condition to wait for: let a later event prove that the
   chance has passed, or keep the fixed time and know that it can miss a late failure.

- **`debug.no-silent-partial`** **[MUST]** An operation that silently accepts input and applies part of it is a data-loss bug
   of higher severity than an outright rejection, and is fixed at the point of acceptance:
   validate that the parsed fragment covers the whole input, or fail atomically with a message.
   The same applies to an error taxonomy — if hosts branch on the error variant, the same
   situation must yield the same variant everywhere, or one typo produces two different user
   experiences depending on an unrelated attribute of the file.

- **`debug.diagnostic-channel`** **[CONSIDER]** A UI app benefits from an in-session diagnostic ring (bounded, monotonic
    sequence, viewable from inside the app) far more than from log files it cannot write.
    Two failure modes to check the day you build it: does the channel record *everything*, or
    only the events that were already displayed? And does the viewer window the **tail** of the
    ring rather than its head — a `min(len, N)` box fed a full oldest-first vector clips exactly
    the recent activity it exists to show.
    A fault that a restart cures, seen only on the user's device, needs the record to survive the restart:
    stored on the device, bounded, copied with one tap together with the version. Write a request when it goes
    out, so one that never ends is visible; record start, front and background, and connection changes too;
    merge repeats. Keep out tokens, search text and content, and only the name of an error, whose message
    can repeat a header.

- **`debug.observe-ordering`** **[SHOULD]** Never build a diagnosis — or a guard — on *assumed* platform ordering. If the
    hypothesis is "A happens before B", observe the sequence with an explicit in-process log
    before acting on it: a DOM `blur` fired by a re-render the element itself triggered arrives
    while the element is still attached, the reverse of the externally-removed case everyone
    reasons from. Where two independent triggers can drive the same transition, the fix is an
    intent flag owned by whichever fires first, never a state read taken after the fact.

## C. Evidence across engines

- **`debug.every-engine`** **[MUST]** When the defect lives in platform behavior — focus, caret, scroll anchoring, input
    method, clipboard — a pass on one engine is not evidence, no matter how thorough. One
    reported Firefox scroll jump survived a full Chromium sweep (headless *and* windowed, real
    wheel, real clicks) because only Gecko scrolls a focused caret into view. Build the harness
    headed, with real input events, and run it on **all** engines you ship to (Chromium, the
    Chromium-derived browsers you claim, Gecko, WebKit) — plus the pre-fix build, which must fail
    exactly the reported checks and nothing else. Keep the harness in the record: the next
    platform-behavior bug is cheaper with it than without. First check what the test driver really
    sends: one that turns Enter or an arrow key into an editing command, or that cannot drag, proves nothing
    about keys or drags on that engine. Start it so that it cannot attach to the user's own browser.

- **`debug.recorded-responses`** **[SHOULD]** Fixtures recorded from a real account keep a value only when it matches
    what the probe itself wrote, such as its own link and title prefixes. Replace every ID, and keep the
    type of a dropped field so parsers still see the shape. A filter by a word lets owner data through that
    happens to contain the word, and a list of ID fields misses the ones nobody listed. Check run logs as well
    as fixtures.

## Common Mistakes

- Closing a bug on green unit tests without running the built product (violates `debug.real-repro`).
- Verifying a test run by grepping its output for `test result`/`FAILED` only, so a *compile
  error* in the test counts as "green" (violates `debug.tests-where-run`).
- Writing a test on one platform and tagging a release before any CI platform where the tested
  semantics differ (symlink privilege, drive-less absolute paths) has executed it (violates `debug.tests-where-run`).
- Implementing an audit's recommended rewrite before checking whether its root cause still
  holds — then optimizing the wrong axis at the cost of a public trait (violates `debug.remeasure-cause`).
- Reporting "no visible change" from an instrument that could not have shown one (violates `debug.moving-instrument`).
- Counting call sites and calling it a mechanism, so the "same shape" fix lands in a backend
  that never had the problem (violates `debug.isolate-mechanism`).
- Fixing the read-only guard in the one host that reported it, leaving three hosts unguarded
  (violates `debug.shared-layer-fix`).
- Bundling three fixes into one commit whose verification covers one of them (violates `debug.record-not-bundle`).
- Copying the missing drain into the second host instead of extracting it (violates `debug.extract-not-copy`).
- Pinning only the row that was broken, so the next widening breaks the rows nobody wrote down
  (violates `debug.freeze-table`).
- Treating "the parser accepted it" as success when it dropped everything after the first node
  (violates `debug.no-silent-partial`).
- Guarding a handler with "is this element still in the document?" instead of an owned flag, on
  an event-order assumption nobody logged (violates `debug.observe-ordering`).
- Declaring a rendering/input bug fixed after a thorough sweep on the one engine that never had
  it (violates `debug.every-engine`).
- Fixing the one form in the report while four others lose text the same way (violates
  `debug.enumerate-siblings`).
- Writing the regression test after the fix and only ever seeing it pass (violates `debug.test-seen-failing`).
- Isolating integration tests with `HOME=<tmpdir>`: on Windows, `dirs::home_dir()` uses the Known Folder API and
  ignores `HOME`, so the tests run against the real home (violates `debug.tests-off-real-files`).
- Closing a report as fixed because the deploy, and its restart, made the symptom go away (violates
  `debug.cause-unproven`).
- Testing link once and unlink once, never link, unlink, link (violates `debug.beyond-one-step`).
- Tightening a file-name rule with a test for the reported name only (violates
  `debug.snapshot-before-rule-change`).
- Raising a timeout until the red run goes away (violates `debug.flaky-is-a-finding`).
- Building again for the deploy after the tests ran, or calling a deploy done when the copy finished
  (violates `debug.ship-tested-build`).

## D. Evidence across machines

- **`debug.tests-where-run`** **[MUST]** A test is evidence only where it has actually run. A suite written and passed on
    one platform can fail to *compile* or encode one-platform semantics (symlink privilege,
    drive-less absolute paths, path separators) on every other CI target — and a release tag
    turns that into a failed release. Two disciplines: (a) check the full `cargo test` output
    unfiltered — a build failure never prints `test result: FAILED`, so narrow greps count a
    compile error as green; (b) never cut the release tag until the release workflow has passed
    at least once on every platform you ship, or gate the platform-dependent assertions
    explicitly (`platform::links_can_dangle()`, `if cfg!(unix)`) with a comment naming the
    fallback behavior they hide. Verified on a real case: four re-tagged releases in a row
    failed Windows-only — unresolved module path, `Component`/`&str` type mismatch, Windows
    path semantics, and an e2e symlink assertion — each invisible to the filtered local run.

- **`debug.ship-tested-build`** **[SHOULD]** What is deployed is the same build the checks ran on, not a second build of the same
    source. The deploy stops on uncommitted or untracked files (`git describe --dirty` does not see
    untracked ones), runs the checks, stops if the tree changed meanwhile, ships that build, and is done
    only when the running service answers with its version. The tested build also carries what
    production adds around it: with the security policy (CSP) in the page under test and every violation
    failing the test, the policy cannot fall behind the code; one test that injects a script, a handler
    and a request shows that the policy blocks them.
