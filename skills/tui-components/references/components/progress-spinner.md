# Progress Bar and Spinner

Feedback for work that takes time. A **spinner** says "still working" when the amount of work
is unknown; a **progress bar** (gauge) says how far along it is once the total is known. Web
terms covered: Progress bar, Spinner, Loading indicator, Activity indicator.

**Build or buy:** built-in `Gauge` (block bar with a centered label) or `LineGauge` (thin
line) for the bar. The spinner is a one-cell frame table; `throbber-widgets-tui` adds styles
but no behavior you need. The job state machine below is the part to get right.

## State

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq, Default)]
pub enum JobState { #[default] Idle, Running, Paused, Done, Cancelled }

pub struct Job {
    pub state: JobState,
    /// Ticks spent running; paused time does not count. Drives the spinner frame.
    pub ticks: u32,
}

impl Job {
    /// Steps done, once the total is known; None while the size is unknown.
    pub fn done(&self) -> Option<u32>;
    pub fn ratio(&self) -> Option<f64>; // done / total
    /// Advance one tick; true exactly once, on the tick the job finishes.
    pub fn tick(&mut self) -> bool;
}
```

| From | Toggle (`↵`) | Cancel (`x`) | Tick |
|---|---|---|---|
| Idle / Done / Cancelled | Running, counters reset to 0 | — (not valid) | — |
| Running | Paused | Cancelled | Advance; Done when complete |
| Paused | Running (resume) | Cancelled | — |

- **Size unknown means spinner, not bar.** Never show a bar at 0% or an invented percentage
  while the total is unknown. The bar appears when the total becomes known.
- **Frames come from state.** The spinner frame is `FRAMES[ticks % FRAMES.len()]`, so render
  stays pure (`ui.pure-render`) and a paused job's spinner is still.
- **Ticks only while running.** A paused, cancelled or finished job asks the loop for no ticks.
- **Work is not decoration.** The job keeps running when its view is off screen. Report the
  finish once, e.g. as a [toast](toast.md).

## Geometry

Two rows plus the controls, all one line high:

```text
⠼ copying  12/40                       state row: glyph, word, count (count once known)
███████████▍            30%            gauge: only once the total is known
 pause (↵)   cancel (x)                controls; invalid ones muted
```

- The gauge takes the full row width. Its percentage label shows only when the row is at least
  10 columns and the label + 2 fits. Narrower, the label goes first and the bar stays.
- A row that cannot be placed (area too short) is not drawn; never draw a partial box.

## Render

| State | Glyph | Word | Bar |
|---|---|---|---|
| Running, size unknown | spinner frame (`⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏`) | `preparing` | none |
| Running, size known | spinner frame | `copying` (the task's verb) | `accent` |
| Paused | `‖` | `paused` | `muted`, kept where it stopped |
| Cancelled | `×` | `cancelled` | `muted`, kept where it stopped |
| Done | `✓` | `done` | `accent`, 100% |
| Idle | `·` | `idle` | none |

- Glyph in `accent` (C8). The glyph and word carry the state without color.
- `Gauge::default().ratio(r).use_unicode(true)` for sub-cell precision; set `.label("")`
  when the label is dropped (the default label is the percentage).
- ASCII fallback for the spinner (`| / - \`) and the bar (`#`) where the terminal lacks
  braille or block glyphs (`wens-dev-principles ui.degrade`).
- A control that is not valid now (`cancel` when idle or done) is drawn `muted` and is not in
  the hit map. Its key hint is absent ([key-hint-bar](key-hint-bar.md)).

## Input

| Event | Effect |
|---|---|
| `↵` / click the toggle | Start, pause, resume (label follows the state) |
| `x` / click cancel | Cancel, only while running or paused |
| Tick (100 ms, no input) | Advance a running job and its spinner |

## Edge cases

- Finishing while off screen: the finish is reported once, and the view shows `✓ done 100%`
  when the user comes back.
- Restart after cancel or done starts from zero; it does not resume the old counters.
- Very short jobs: skip the spinner if the work ends within a frame or two, or it only
  flickers.
- Several jobs: one state row each in a list, or one aggregate bar plus the count of running
  jobs. Never several spinners out of phase on one row.

## Acceptance

- [ ] While the size is unknown the job shows a spinner and the word, and no bar.
- [ ] Once the size is known the gauge shows with its percentage, and the state row shows
      the count.
- [ ] The spinner moves one frame per tick; a paused job's row does not change on ticks, and
      paused or cancelled jobs ask for no ticks.
- [ ] Cancel is clickable and hinted only while the job runs or is paused.
- [ ] Finishing reports once (one toast), even off screen; start then runs again from zero.
- [ ] Below 10 columns the gauge drops its label and keeps the bar.
- [ ] Tiny and zero-size screens render without panicking.

Lab ([wens-tui-lab](https://github.com/superyngo/wens-tui-lab)): `src/progress.rs` (`Job`, `JobState`, `FRAMES`, `gauge_label`),
the gallery progress page (`src/gallery.rs` `render_job`, `controls`), ticks in
`src/mobile.rs` `wants_tick` / `tick`. Tests: in `src/progress.rs`
`toggle_starts_pauses_resumes_and_restarts_from_zero`, `size_is_unknown_while_preparing_then_known`,
`finishing_reports_once_and_stops_ticking`, `paused_and_cancelled_jobs_do_not_advance_or_animate`,
`spinner_frames_cycle_one_per_tick`, `the_label_drops_before_the_bar_when_narrow`; in
`src/tests.rs` `an_unknown_size_shows_a_spinner_and_no_bar`,
`a_known_size_shows_a_gauge_with_its_percentage`, `the_spinner_moves_one_frame_per_tick_and_stops_when_paused`,
`cancel_is_valid_only_while_the_job_runs_or_is_paused`,
`finishing_raises_one_toast_and_start_runs_again_from_zero`, `the_progress_page_survives_tiny_screens`;
`scripts/pty/s7.json`. The lab draws braille only (no ASCII fallback).

## Reference

ratatui `Gauge`, `LineGauge`. Crate: `throbber-widgets-tui`.
