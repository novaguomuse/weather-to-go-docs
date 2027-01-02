# Weather To Go latency optimization plan and spec

Status: approved by Christopher Jan 1, 2027 7:23 PM PST. Highest priority because latency and lag directly affect user experience. Approved target, not live. Implementation, simulator proof, and Forerunner 970 device proof owed.

Design owns this spec and all documentation. Implementation owns code, tests, simulator/device proof, and exact behavior reports. Implementation must not edit documentation.

## 1. Goal

Weather To Go screen-to-screen movement must feel instant, comparable to Christopher's installed Weather Pro widget on his Forerunner 970. Finger drag remains finger-following. Button navigation must not feel delayed by computation or by an unnecessarily long animation.

The architecture rule is simple:

1. Prepare screens before interaction.
2. During drag, settle, swipe, UP, DOWN, and horizontal table motion, only move prepared content.
3. Never rebuild page content in a motion frame.
4. Prove it with exact counters and device timing, not screenshots or simulator milliseconds alone.

## 2. Verified current gap

Current code inspected Jan 1, 2027 evening, HEAD `c8fa99a` plus uncommitted 1.0.14 work:

- Rest snapshot freezes data/settings, page list, footers, scene colors, and some table rows.
- Motion still redraws and rebuilds current plus adjacent pages.
- Now recomputes smart lines in draw.
- Custom recomputes fields in draw.
- Today/Tomorrow rerun ranking and best-window work in draw.
- Alerts rescan rules and forecast in draw.
- Trend recomputes domain, bars, points, and labels in draw.
- Hourly/Daily still fit and measure cells and parse wind strings per frame.
- `Scene.fitText()` measures fonts and ellipsis substrings in draw; callers allocate font arrays per frame.
- Button settle is intentionally 180 ms.
- Drag redraw coalescing can wait for 2 px or 16 ms.
- Gradient tile is 16 px wide, about 29 bitmap draws across 454 px; fallback is 48 motion bands or 96 rest bands; tile step-building can occur near interaction.
- `frameP95Ms()` returns histogram bucket bounds, not exact p95.
- Simulator seed evidence inspected Jan 1, 2027 showed frames over 33 ms, snapshot and table preparation cost, and increasing property/text-measure counters during drawing. Simulator numbers are relative evidence only, not Forerunner 970 timing.
- Full precompute contract is not yet met. Do not claim instant or precomputed until the gates below pass.

## 3. Non-negotiable motion-frame contract

After warm-up, every drag CONTINUE, settle, swipe, UP, DOWN, and horizontal table frame must have zero:

- storage reads or writes
- property reads
- provider calls or HTTP requests
- page-list or config computation
- layout computation
- text measurement
- text, time, or number formatting
- smart-line computation
- ranking or best-window computation
- alert-rule or forecast rescans
- timezone conversion
- scene or color derivation
- table anchoring or wind-string parsing
- graph or Air geometry recompute
- icon resource loading
- snapshot builds
- generation swaps
- gradient tile building

Allowed motion-frame work only:

- read gesture offset, velocity, phase, and generation identity
- select prepared current, previous, and next content
- set Layer location, or translate prepared draw-list primitives
- compute seam and clip bands
- skip primitives outside the visible band before any string, font, color, or icon work
- issue prepared draw calls
- update fixed-size timing and counter records without logging or allocation-heavy work

Any nonzero forbidden counter in motion is a failure, even if the screen looks correct.

## 4. Implementation order

Implementation must follow this order. Do not skip instrumentation and do not start with micro-optimizations.

### Phase 0: exact instrumentation first

Replace bucket-only timing with exact measurement.

Required:

- Fixed-size ring buffers, separated by phase:
  - rest
  - snapshot build
  - gradient build
  - button settle
  - finger drag
  - table drag
  - axis lock
- Exact p50, p95, and max for each phase. No histogram bucket returned as p95.
- Input timestamp, first update request, first `onUpdate`, first visible-motion marker, settle start, settle end.
- Drag event count, update requests, drawn frames, coalesced events, offset error at draw time.
- Primitive executed and skipped counts.
- Text draw, icon draw, gradient bitmap, and gradient rectangle counts.
- Memory before and after snapshot build, Layer creation, settle, and adjacent recycle.
- Layer or BufferedBitmap purge, null DC, allocation failure, and fallback counts.
- Forbidden-work counters listed in section 3, reset per phase and asserted in tests.
- Log once after a benchmark run. Never `System.println()` per frame during timing runs.

Acceptance for Phase 0:

- Tests prove exact percentile calculation on known samples.
- A deliberately injected forbidden operation in a test motion frame makes the gate fail.
- Capture log has no unexplained nonzero test exit. `MONKEYDO_TEST_EXIT=1` beside a PASSED summary must be explained and fixed or the gate is not clean.

### Phase 1: Layer current, previous, next experiment

Test `WatchUi.Layer` first because Garmin documents that a Layer is drawn by bitblit by the system during screen update and animation playback if supported, and `setY()` sets its absolute draw offset:

- https://developer.garmin.com/connect-iq/api-docs/Toybox/WatchUi/Layer.html

Design:

- Pre-render current, previous, and next pages at rest into three Layers.
- During vertical drag or button settle, only set Layer Y offsets and request update.
- Recycle the leaving Layer after settle completes, then render the new adjacent page at rest.
- Never render an adjacent page at axis lock, button press, or first drag CONTINUE.
- Keep fixed background separate. First test transparent content Layers over the fixed gradient. Do not bake a moving gradient into each page unless transparency fails and Christopher approves the visual result.
- Footer and dots belong to each page Layer.
- Wrap, custom order, exclusions, Free, trial, paid Pro, and Unlock page must all work.
- Data, settings, tier, page-list, provider, location, timezone, unit, color, footer, table-anchor, or time-bucket change creates a pending generation. Swap only at rest or after settle. Motion finishes on the frozen generation.
- If page list becomes invalid mid-motion, cancel safely to a valid anchor, then swap.

Layer risks and disqualifiers:

- Garmin graphics docs state BufferedBitmap contents are not restored after graphics-pool purge; locking with `get()` prevents purge but can exhaust the pool:
  - https://developer.garmin.com/connect-iq/articles/core-topics/Graphics.html
- Derived raw size for one 454x454 page at 16 bpp is 412,232 bytes before overhead. Two pages are 824,464 bytes before overhead. Three full pages are 1,236,696 bytes before overhead. Graphics-pool capacity on fr970 is unverified.
- Do not pre-render all 9 Pro pages as full-screen bitmaps or Layers.
- Any purge, null DC, black flash, seam, transparency failure, unacceptable banding, memory failure, watchdog, or stale page disqualifies the Layer path for that configuration.
- Simulator success does not prove graphics-pool behavior on Christopher's 970.

Required Layer proof:

- Device A/B against current renderer on Christopher's 970.
- Transparency and seam test over Free black, every dynamic mood, preset, rainbow, custom, Snow light, and high contrast.
- Rapid UP/DOWN, reverse across zero, wrap both directions, slow hold, fast swipe, cancel, commit.
- Cold open then immediate DOWN before warm-up completes.
- Minute rollover, data refresh completion, and settings change during drag and settle.
- Memory, purge, null DC, allocation failure, frame p50/p95/max, input-to-first-motion.
- Pixel diff at rest and at drag offsets 1, 24, 57, 113, 227, 341, 430, and 453 px.

Decision rule:

- Ship Layers only if device proof passes every gate and Christopher approves feel and visuals.
- If Layers fail, keep the instrumentation and move immediately to Phase 2 draw lists. Do not keep tuning a failed Layer path.

### Phase 2: immutable draw lists with band skipping

This is required if Layers fail. The snapshot generation work from Phase 1 should be reused so page content is computed once either way.

Each visible screen snapshot contains final prepared primitives:

- final strings
- final fonts
- final colors
- x and y
- measured width and height
- bounding box
- icon handle and exact display size
- pill, divider, line, bar, arc, graph, table, footer, and dot geometry
- clip and early-skip bounds

Rules:

- Build current page first, previous and next next, remaining visible pages in idle chunks.
- Snapshot generation computes smart lines, ranking, best window, alert states, custom fields, Trend domain/points/bars/labels, Air geometry, table cells, wind number/unit, footer, and dots once.
- Store primitives sorted by y or pre-bucketed by 32 px bands.
- Motion frame binary-searches or selects bands intersecting the visible region.
- Skip off-band primitives before string, font, color, icon, or geometry work.
- Adjacent-page sliver cost must be proportional to visible area.
- Flatten hot arrays. Avoid dictionaries, repeated module/member lookups, helper calls per primitive, string concatenation, `toString()`, and font-array allocation in the frame loop.
- Cache locals and constants outside the primitive loop.

Required proof:

- Primitive executed and skipped counts at offsets 1, 24, 57, 113, 227, 341, 430, and 453 px.
- Worst page pairs in Free and Pro, including Now, Today, Tomorrow, Hourly, Daily, Trend, Air, Custom, Alerts, Unlock.
- Zero forbidden counters.
- Pixel diff against approved rest screens and Layer or current renderer at matched offsets.
- Memory and build time per page and total generation.

### Phase 3: instant input feel

Button navigation:

- A/B durations 0, 90, 120, and 180 ms on Christopher's 970.
- Recommendation: test 90 to 120 ms first. 0 ms is the discrete Weather Pro-like option.
- Christopher chooses final feel. Implementation must not silently keep 180 ms.
- Rapid UP/DOWN and reverse presses must queue or reverse correctly with no dropped press, double move, stuck offset, or snapshot rebuild.
- If snapshot or Layers are not ready, button uses last complete generation. It must not synchronously capture a snapshot in the button handler.

Finger drag:

- Finger position must appear immediately.
- Remove fixed 16 ms coalescing delay, or make coalescing adaptive from measured frame time.
- Always draw latest offset. Never draw stale intermediate offsets.
- Keep axis lock, dead zone, reversal across zero, commit/cancel rules, and swipe suppression from the approved touch-drag spec unless device proof shows a latency-specific change is needed and Christopher approves it.

Required proof:

- Input timestamp to first `onUpdate`.
- Input to first visible motion by slow-motion video.
- Total settle duration.
- Drag event, update request, drawn frame, coalesced event, and offset-error counts.
- Weather To Go versus Weather Pro same-action video comparison. State video frame-rate uncertainty.

### Phase 4: gradient, icons, and tables

Gradient:

- Put gradient in its own background Layer or one full-width BufferedBitmap.
- A/B tile widths 16, 32, 64, and full width.
- Build once at rest. Never rebuild or step-build during motion.
- If a new gradient is not ready, use the existing ready gradient or approved solid midpoint until ready. No black flash and no visible pop without Christopher approval.
- Report bitmap and rectangle count per frame, memory, banding photos, mood-change hitch, and first-open hitch.

Icons:

- Preload current and adjacent condition and metric icons at exact display sizes during rest preparation.
- Icon load counter must be zero during motion.
- A/B native-size `drawBitmap()` versus scaled bitmap drawing on device. Ship only the proven faster path that preserves approved visuals.
- Test first drag for every condition and mood, including Snow recolored icons and night moon variants.

Hourly and Daily tables:

- Precompute each column as a draw list or Layer strip: final strings, fonts, colors, icon, wind direction, wind number, wind unit, precip cell, merged span geometry.
- Horizontal motion only offsets prepared columns and skips off-screen columns.
- No cell fitting, text measurement, wind parsing, span recompute, or icon loading in horizontal motion.
- Preserve merged MET plus DWD six-hour precip span behavior and OpenWeatherMap free three-hour range columns.
- Required proof: horizontal drag frame p50/p95/max, rapid reverse, merged-span boundaries, first and last column clamp, diagonal axis arbitration, repeated-drag crash matrix.

### Phase 5: snapshot scheduling and invalidation

- Split preparation: current page first, adjacent pages immediately after first paint, remaining visible pages in idle chunks.
- Cold open, minute rollover, provider refresh completion, and settings change must not block first interaction.
- Pending generation swaps only at rest or after settle.
- Button and drag always use the last complete generation.
- Report warm-up time, per-page build time, total build time, primitive counts, heap bytes, graphics-pool observations, and headroom by Free and Pro.
- Less memory is better. Any memory increase must buy measured latency improvement and be reported before upload.

### Phase 6: compiler and hot-loop A/B

Garmin compiler options document `-k/--profile`, optimization levels, performance and code-space suffixes, release default optimization 2, and `--build-stats`:

- https://developer.garmin.com/connect-iq/articles/monkey-c/Compiler_Options.html

Required A/B:

- `-O2`
- `-O2p`
- `-O3p`
- `-O2pz`

For each variant report:

- PRG size
- app-scope bytes and extended code space from `--build-stats`
- memory headroom
- simulator counters
- device frame p50/p95/max
- device profiler hotspots
- any behavior or pixel difference

Ship only a variant proven faster without unacceptable size or memory cost. Code inspection alone is not proof of gain.

Hot-loop cleanup after architecture fix:

- Cache locals and constants.
- Flatten draw-list arrays.
- Avoid dictionaries in frame loop.
- Avoid helper calls per primitive where profiler shows cost.
- Avoid allocations in motion.

## 5. Realistic performance testing

| Layer | Method | Proves | Does not prove |
|---|---|---|---|
| Simulator correctness | Deterministic perf seed, every page pair, offsets 0, 1, 24, 57, 113, 227, 341, 430, 453 px, table offsets, wrap, reverse, rapid buttons | Zero-work counters, primitive counts, skipped primitives, memory, pixel diff, crash or watchdog | Device milliseconds |
| Simulator relative A/B | Same seed and host: current versus Layer versus draw list, gradient variants, compiler variants | Relative hotspot and primitive reduction | Forerunner 970 frame time |
| Device profiler build | Separate PRG with `-k/--profile`; Garmin states device generates profiler information analyzable in simulator | Real 970 hotspots by function | Perceived input latency by itself |
| Device benchmark mode | Seeded data, scripted page-pair offsets and table drags, timers, fixed ring buffer, log once at end | Real 970 `onUpdate` p50/p95/max, snapshot time, memory, counters, purge or null DC | Touch-controller and display presentation delay |
| Device log export | Manually create matching `/GARMIN/APPS/LOGS/<APPNAME>.TXT`; Garmin debugging docs state device `System.println()` writes there and file is not automatic: https://developer.garmin.com/connect-iq/core-topics/debugging | Export exact counters and histograms after runs | Anything if log file name does not match PRG |
| Manual device gestures | Christopher's 970: cold open, immediate DOWN, rapid DOWN/UP reverse, slow hold, fast swipe, Hourly/Daily horizontal drag, mood/custom change, minute rollover | Real feel, crash, black flash, seam, first-motion delay | Precise milliseconds without video or log |
| External video | Slow-motion Weather To Go versus Weather Pro, same button and drag actions; count frames from visible press or finger movement to first motion and settle end | Perceived latency comparison | Exact touch timestamp |

Benchmark rules:

- Use deterministic seeded weather data covering worst cases: Pro dynamic mood, Snow light, custom gradient, rain transition, many alerts, Custom 8 fields, Trend 24h, Hourly and Daily merged spans, provider N/A fields.
- Warm-up and cold-start results reported separately.
- At least 30 repetitions per scripted device scenario, or state why fewer and label the result unverified for release gating.
- Report median run and worst run. Do not cherry-pick the best run.
- Keep benchmark and profiler code out of production, or behind an explicit beta-only flag approved by Christopher.
- Fix simulator watchdog or capture failure before using capture as a gate.

## 6. Release gates

No upload claim of instant, precomputed, or latency-fixed until all pass:

| Gate | Target |
|---|---:|
| Input to first visible motion, device p95 | at most 33 ms |
| Drag and settle `onUpdate`, device p95 | at most 33 ms |
| Drag and settle `onUpdate`, device max excluding first axis-lock | at most 50 ms |
| First axis-lock frame | at most 80 ms, no visible freeze |
| Horizontal table drag `onUpdate`, device p95 | at most 33 ms |
| Forbidden-work counters in motion | exactly 0 |
| HTTP in navigation or motion | exactly 0 |
| Watchdog, crash, black flash, seam, stale page | 0 |
| Layer purge or null DC in shipped path | 0, or Layer path rejected |
| Button feel | Christopher chooses after 0/90/120/180 ms device A/B |
| Weather Pro comparison | Same-action video reviewed by Christopher |
| Complete app-page photos | Accurate to final simulator screens, shown before upload approval |
| Description and What's New | Design-owned canonical text used exactly; no donation or KiezelPay placeholders public |

Simulator pass is not device proof. A passing unit test for queue or coalescing logic is not latency proof.

## 7. Reporting required from Implementation

Every 15 minutes while this work is active, and at completion, report:

- agent and running time
- last activity
- phase and exact code changed
- verified test, simulator, profiler, benchmark, and device results
- frame p50/p95/max by phase
- forbidden-counter values
- primitive executed and skipped counts
- memory and graphics-pool observations
- blocker and next step
- whether Layer path passed, failed, or remains unverified
- button duration A/B state
- commit, version, photos, and upload state

Missed update requires immediate catch-up and root cause in the same message.

## 8. Explicit non-goals and guardrails

- Do not pre-render all Pro pages as full-screen bitmaps.
- Do not simplify approved visuals, remove fields, or change page content to buy speed without Christopher approval.
- Do not use solid-gradient fallback, adjacent-page simplified render, or shorter button animation as shipped behavior without Christopher visual and feel approval.
- Do not edit documentation. Report exact behavior changes to Design.
- Do not upload until all fixes are complete, complete unique app-page photos accurate to simulator are shown, and Christopher approval covers the final build.
- Do not claim Weather Pro equality from simulator timing, code inspection, or unit tests.

## 9. Sources

Official Garmin sources opened Jan 1, 2027:

- Layer API, bitblit and `setY()`: https://developer.garmin.com/connect-iq/api-docs/Toybox/WatchUi/Layer.html
- Graphics pool and BufferedBitmap purge: https://developer.garmin.com/connect-iq/articles/core-topics/Graphics.html
- Compiler profile, optimization, build stats: https://developer.garmin.com/connect-iq/articles/monkey-c/Compiler_Options.html
- Device logs: https://developer.garmin.com/connect-iq/core-topics/debugging

Local sources:

- `TOUCH-DRAG-NAVIGATION.md`
- `DECISIONS.md` decision `D-20270101-PRECOMPUTE-LATENCY`
- Current code in `~/workspace/owm-weather-970/source/Views.mc` and `source/Wx.mc`, re-verify line numbers at implementation time because uncommitted work is moving.
