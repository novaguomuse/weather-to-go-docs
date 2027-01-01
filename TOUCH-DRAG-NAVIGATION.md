# Weather To Go touch drag navigation: feasibility, plan, spec

Status: approved by Christopher Jan 1, 2027 1:10 PM PST as next-version target; glance/transition amendment approved Jan 1, 2027 1:30 PM PST and incorporated; precompute/minimize-latency principle added Jan 1, 2027 1:31 PM PST. Not in 1.0.12. Implementation, simulator proof, and Forerunner 970 device proof owed.

Date: Jan 1, 2027. Device: Forerunner 970, 454x454 round AMOLED, Connect IQ API 6.0.3 device group, app `minApiLevel=4.2.0`, app type widget with glance.

Reference video: `workspace/user/media_library/video/4f/4fe62fb330fa324f54c7506db37f7c70a69c49262a6b468c9f44d9849f9df9ef.mp4`, 26.37s, 1280x720, 30fps. Native Weather: finger holds and drags vertically, current and adjacent screens both partially visible and move with finger, direction can reverse before release, release settles to a screen. Hourly/Daily also drag horizontally through columns.

## Verdict

| Capability | Feasible | Route |
|---|---:|---|
| Vertical finger-follow page drag, partial adjacent, reverse while held | Yes | One `WeatherView`, `onDrag` offset state, draw current plus adjacent translated by `oy`, clipped to visible bands |
| Release commit/cancel settle | Yes | Pure state machine plus `WatchUi.animate` on offset property |
| Hourly/Daily horizontal finger-follow | Already partly built | Existing pixel-offset table drag; add animated snap/settle and stricter axis lock |
| Native `ViewLoop` finger-follow | No | `ViewLoop` exposes discrete next/previous only, no drag offset |
| Native slide finger-follow or duration control | No | `switchToView` slide is discrete, system timed |
| Glance-list finger-follow inside Weather To Go | No | Glance list and opening transition are system-owned; foreground app only |
| Full-screen bitmap pages | Possible, not recommended | Memory, purge, allocation hitch, stale snapshot risk; see below |

Recommendation: custom one-view offset renderer over precomputed immutable screen snapshots. It is the only route that gives exact native-like hold, partial adjacent, reversal, wrap, custom order/exclusions, dots/footer, and table axis arbitration without looking up or populating data, layout, or background colors during the drag.

## Verified current code

Repo inspected at HEAD `62c4fcb` plus working-tree changes present Jan 1, 2027. Relevant code may move before implementation; re-verify line numbers then.

- `source/Views.mc:1560` `WeatherDelegate extends WatchUi.BehaviorDelegate`. `BehaviorDelegate` inherits `InputDelegate`, so `onDrag`, `onSwipe`, `onTap`, `onKey` are available on one delegate.
- `source/Views.mc:1602-1677` `onDrag` already receives START/CONTINUE/STOP coordinates. Horizontal Hourly/Daily drag updates `hourPx`/`dayPx` per CONTINUE and requests update. Vertical drag currently does nothing until STOP, then `ady > 40` calls discrete `movePage`.
- `source/Wx.mc:2012-2067` pure table drag helpers: pixel offset, clamp, momentum projection `velocity / 4`, snap to column, STOP-coordinate recompute.
- `source/Views.mc:335-352` one `WeatherView` holds `page`, table pixel offsets, `transY/transFrom/transDir`.
- `source/Views.mc:441-512` `onUpdate` draws background, then either one page or transition reveal. Current 250ms button transition is a clipped reveal of static outgoing/incoming pages over solid black. Content does not translate with a finger, and Pro gradient is suppressed during transition.
- `source/Views.mc:513-525` `drawPageById` dispatches Now/Hourly/Daily/Trend/Air/Today/Tomorrow/Custom/Unlock/Alerts. Draw helpers use absolute y coordinates. There is no `oy` translation parameter today.
- `source/Views.mc:18-67` Pro gradient is 96 filled rectangles per full draw. Free is solid black. Prior per-pixel gradient caused DOWN lag; do not regress.
- `source/Views.mc:802-951` table already clips to table rectangle, draws `cols + 1` columns at pixel offset, partial next column visible.
- `source/App.mc:22-40` foreground initial view returns `[WeatherView, WeatherDelegate]`; glance returns only `[GlanceView]`, no glance delegate.
- No `BufferedBitmap`, `createBufferedBitmap`, or `drawBitmap` use in current source.

## Official Connect IQ facts

Sources opened Jan 1, 2027:

- InputDelegate: https://developer.garmin.com/connect-iq/api-docs/Toybox/WatchUi/InputDelegate.html
  - `onDrag(DragEvent)`, `onSwipe(SwipeEvent)`, `onTap(ClickEvent)`, `onKey(KeyEvent)`, `onHold`, `onRelease`, `onFlick` exist.
- DragEvent: https://developer.garmin.com/connect-iq/api-docs/Toybox/WatchUi/DragEvent.html
  - `getCoordinates()` returns `[x, y]` Numbers. `getType()` returns DragType. Since API 3.3.0. Widget and glance runtime contexts listed, but glance list input remains system-owned in practice; device proof required for any glance claim.
- BehaviorDelegate: https://developer.garmin.com/connect-iq/api-docs/Toybox/WatchUi/BehaviorDelegate.html
  - Inherits InputDelegate. Returning true for a behavior prevents corresponding InputDelegate function. Tap/select and swipe/next-page behavior ordering must be device-tested.
- WatchUi: https://developer.garmin.com/connect-iq/api-docs/Toybox/WatchUi.html
  - DragType values START 0, CONTINUE 1, STOP 2.
  - `animate(object, property, type, start, stop, period, callback)` changes a property over time and invokes `onUpdate` at increased rate.
  - `cancelAllAnimations()` leaves animations at final frame as if completed. It is not a freeze-at-current-offset API.
- ViewLoop, ViewLoopDelegate, ViewLoopFactory in local SDK 9.3.1 docs, API 3.4.0:
  - `ViewLoop.changeView(direction)` discrete next/previous, wrap option, page indicator.
  - Delegate only `onNextView` / `onPreviousView`, typically DOWN or SWIPE_UP and UP or SWIPE_DOWN.
  - Factory returns view plus optional BehaviorDelegate/Menu2InputDelegate.
  - No drag coordinate, offset, velocity, cancel, or partial-page API.
- Graphics / BufferedBitmap:
  - https://developer.garmin.com/connect-iq/api-docs/Toybox/Graphics/BufferedBitmap.html
  - https://developer.garmin.com/connect-iq/articles/core-topics/Graphics.html
  - `Graphics.createBufferedBitmap` returns a reference into graphics pool. Pool resources can be purged; BufferedBitmap contents are not restored after purge and must be re-rendered or locked with `get()`, which can exhaust pool.
- fr970 SDK device files:
  - 454x454, 16 bits per pixel, round, touch.
  - Memory limits listed: watchApp 786,432 B, glance 65,536 B, background 65,536 B. Widget foreground budget must be confirmed from build/simulator memory report for this exact app type; do not assume watchApp number applies unchanged.
  - One full 454x454 16bpp bitmap is 412,232 B raw pixels before overhead. Two are 824,464 B raw. Graphics pool is separate from app heap, but pool capacity for fr970 is not stated in inspected device file, so two full pages are unverified and high risk.

## Target UX spec

### Vertical page drag, all foreground pages

1. Finger down anywhere on foreground Weather To Go starts a potential gesture. No page movement inside 8px dead zone.
2. Axis lock:
   - Lock vertical when `ady >= 12` and `ady >= adx * 1.2`.
   - Lock horizontal when `adx >= 12` and `adx >= ady * 1.2`.
   - If neither ratio is met by 24px total movement, lock to larger axis. Once locked, axis never changes during that touch.
   - On non-table pages, horizontal lock is a no-op gesture, except existing Today/Tomorrow place swipe behavior on release/swipe. It must not move pages.
3. Vertical offset follows finger 1:1 after dead zone:
   - `dragY = clamp(dy - sign(dy) * 8, -454, 454)`.
   - Drag up, `dragY < 0`: next page enters from bottom.
   - Drag down, `dragY > 0`: previous page enters from top.
   - Adjacent page index is derived from current sign each frame, with wrap modulo visible page count. Crossing zero while held swaps adjacent page and reverses cleanly. Anchor page does not change until settle completes.
   - One page maximum per touch. Offset clamps at one full screen; no chaining to second adjacent page until release, settle, and a new touch.
4. Both pages render translated:
   - Current page at `oy = dragY`.
   - Next page at `oy = dragY + 454` when dragging up.
   - Previous page at `oy = dragY - 454` when dragging down.
   - Clip current and adjacent to their visible horizontal bands. No black gap, no overlap seam, no duplicate footer/dots inside the other page band.
   - Background mood gradient stays fixed to screen and is drawn once. Page content moves over it. Free remains black. Custom/preset gradient same rule.
   - Footer and dots belong to each page and translate/clip with that page. Active dot in each rendered page reflects that page index, so the incoming dot set is correct when it settles.
5. Release decision, using STOP coordinates, never stale last CONTINUE:
   - Velocity is smoothed over last 80 to 120ms of CONTINUE plus STOP, clamped to plus/minus 1600 px/s. A pause over 120ms before release zeroes velocity.
   - Projected offset: `projected = dragY + velocityY * 0.18s`.
   - Commit to adjacent if `abs(projected) >= 110px`, or slow drag reaches `abs(dragY) >= 160px`, or flick `abs(velocityY) >= 700px/s` with `abs(dragY) >= 32px` in same direction.
   - Otherwise cancel and settle back to anchor page.
   - Direction is sign of projected offset for commit, except slow-drag rule uses sign of `dragY`. Opposite flick can cancel or reverse a partial drag; that matches native back-and-forth feel.
6. Settle animation:
   - Animate `dragY` to `0` for cancel, `-454` for next, `+454` for previous.
   - Duration proportional to remaining distance: clamp 120 to 280ms, about 0.55ms per remaining pixel. Ease-out.
   - On completion, commit page index if needed, reset `dragY=0`, clear gesture state, request one final update.
   - New touch, UP/DOWN, BACK, settings change, or data refresh during settle must not corrupt state. First finalize or safely supersede with a generation token; stale animation callback must no-op. Because `cancelAllAnimations` jumps to final frame, do not call it as a freeze. Preferred: ignore UP/DOWN and new drag page changes until settle ends, maximum 280ms; BACK remains system exit if system delivers it.
7. Swipe suppression:
   - A handled drag suppresses the trailing `onSwipe` for that gesture session, not merely a fixed 400ms window. Keep a gesture token plus timestamp fallback.
   - Quick flick that system reports only as swipe, with no useful drag CONTINUE, still moves one page with the same settle animation from offset 0. It must not double-move if drag STOP also committed.
   - Tap does nothing. Tap must not trigger ENTER refresh, Best Window duration change, or page move. Add explicit `onTap` returning true only after device event-order proof that it does not break START/ENTER behavior.
8. Buttons:
   - UP/DOWN keep wrap page navigation. Use same offset settle renderer, starting at plus/minus 454 to 0 over 250ms, so button and touch motion match. This replaces clipped-reveal transition.
   - ENTER behavior unchanged. BACK unchanged.
   - Navigation, drag, settle: zero HTTP requests. No fetch, no storage write per frame.

### Horizontal Hourly/Daily drag

Keep existing table pixel carousel, with these changes:

- Same axis lock as above. Horizontal lock moves columns; vertical lock moves page and restores table pixel offset to gesture-start value.
- Columns follow finger 1:1 after 8px dead zone. Partial column at both edges clipped inside table and circle.
- Release uses STOP coordinates. Momentum projection capped to at most 2 columns beyond release offset. Snap to nearest column after projection.
- Snap is animated, not instant: animate `hourPx` or `dayPx` to target over 120 to 200ms ease-out. New touch during snap finalizes target first or supersedes with generation token.
- At first/last column, hard clamp, no rubber-band in v1. Native-like overscroll is optional later only if frame proof passes.
- Horizontal swipe without drag moves one visible page of columns, animated to snapped target, no double move after drag.
- Today/Tomorrow horizontal swipe place change remains discrete; horizontal drag there does not move weather pages.

### Page list, tier, order

- Adjacent page comes from the same visible page list used by UP/DOWN: Free fixed list, trial/Pro custom order and exclusions, Unlock last when shown, paid Pro Unlock hidden.
- Wrap both directions, including last to first and first to last.
- If visible page count is 1, vertical drag shows no adjacent page and cancels back. Do not invent a duplicate page.
- Drag state survives data refresh only if page list identity unchanged. If settings/tier/page list changes mid-gesture or settle, cancel to nearest valid anchor page and clear offset.

## Architecture

### Recommended: one view, translated draw, all screens precomputed before interaction

State on `WeatherView`:

- `page` anchor index, unchanged during drag.
- `dragY` Number, `-454..454`.
- `dragTargetY`, `dragCommitDelta` (`-1, 0, 1`), `gestureGeneration`.
- Precomputed immutable render snapshots for every visible screen, prepared before interaction. Gesture/settle only selects the current/adjacent snapshots from the active generation. No `Application.Storage.getValue`, `Wx.config`, `pageList()`, property reads, provider work, layout, text measurement, formatting, ranking, timezone, color derivation, table anchoring, or other recompute per CONTINUE/settle/button frame.

Delegate state:

- Start x/y, last x/y/time, smoothed velocity x/y, axis `0 none, 1 horizontal, 2 vertical`, moved flag, start page id/index, start table px, swipe-suppression token.

Render refactor:

- Add `oy` parameter through `drawPageById`, every page draw function, and helpers that place y coordinates: title, titleLeft, pill, divider, icon centers, table clip and rows, graph, Air arcs, footer, dots.
- Helpers that compute safe width from y must use untranslated design y for layout, then draw at `y + oy`. Circle clipping is by screen clip band. This preserves approved layout exactly at `oy=0`.
- Early-skip elements whose translated bounding box is wholly outside visible band. This matters because clipped Monkey C draw calls still execute text measurement and geometry.
- Draw order per frame:
  1. Background once: Free black one rect; Pro/custom gradient bands.
  2. Current page clipped to its visible band at `oy=dragY`, including its footer/dots.
  3. Adjacent page clipped to remaining band at `oy=dragY +/- 454`, including its footer/dots.
  4. Clear clip.
- At rest `dragY=0`, render path and pixels must match current approved screens except any separately approved transition change.

Gradient cost control:

- Rest: 96 bands as today.
- Drag/settle: start with 48 bands. Acceptance requires side-by-side simulator diff and device video showing no visible banding jump at settle end. If 48 bands visibly pop, use 96 and meet frame budget by element skipping/snapshot caching instead.
- Do not draw gradient twice for two pages. Background is fixed.

### Precompute/minimize-latency principle, Jan 1, 2027 1:31 PM PST

Christopher principle: like native Weather, screens should already be computed and ready before a drag. During drag the app must not look up data, populate screens, derive background colors, measure/layout text, or rebuild page content. Minimize latency is a key principle for implementation, QA coverage, and simulation, not an optimization to add after screenshots pass.

Immutable render snapshot per visible screen:

- Build snapshots for all visible screens in the active Free/trial/Pro page list, including custom order/exclusions and Unlock when shown. Current and both wrap neighbors are built first; remaining visible screens complete during warm-up before QA drag proof. Any memory-driven reduction below all visible screens must be measured, reported, and explicitly approved; never silently fall back to per-frame population.
- Snapshot content is prepared draw data, not live references that page code re-derives: page id/order, background scene/preset/custom colors and gradient band colors, text segments with font/color/measured width/height/bbox, icon id/position, pills/dividers, Hourly/Daily visible columns/rows/cells, graph points/bars/axes, Air arcs/markers, Custom fields, Alerts rows, footer text/age/stale state, dots active/total, table offsets/anchors, and clip/early-skip bounds.
- Snapshots are immutable for a generation. Render code must not mutate snapshot, navigation, table, or data state while drawing.
- Prepared draw lists are the required route. Do not assume full-screen bitmaps. Bitmaps remain rejected unless a separate device experiment proves graphics-pool capacity, purge behavior, allocation time, memory, and pixel fidelity; precompute does not authorize bitmap pages.

When to build and invalidate:

- Build/warm on foreground entry after cached data is loaded, after a data refresh completes, and after settings/tier/page-list/order/provider/location/timezone/unit/color/footer/table-anchor changes.
- Time-dependent content invalidates by relevant time bucket or timestamp, for example minute/footer-age/now-marker/alert-lead changes, not by drag frame.
- Page change by drag, swipe, UP, or DOWN does not itself trigger snapshot rebuild; destination and adjacent screens were already prepared. Table scroll/snap may prepare the newly visible table window after motion completes, but horizontal drag frames draw prepared columns/cells only.
- Each generation carries identity from data/settings/page-list/provider/location/timezone/unit/color/footer/table/time-bucket inputs. Build a new generation off the motion path and atomically swap at rest or after settle completes. If data/settings arrive during drag/settle, queue the pending generation, finish motion with the frozen generation, then swap. If the page list becomes invalid, cancel to a valid anchor first, then swap. Never mutate or partially replace the in-use generation.
- Build scheduling must avoid entry jank: current plus wrap neighbors first, then remaining visible screens incrementally if needed. Report warm-up/build time per screen and total, snapshot primitive counts, estimated/measured heap bytes, and headroom by Free/Pro. First axis-lock/drag frame must not pay adjacent-screen build cost.

Drag/settle frame contract:

- Allowed per frame: read gesture offset/velocity state, select prepared current/adjacent snapshots, compute `oy`, seam, and clip bands, early-skip prepared primitives outside the visible band, issue draw calls for prepared background/content/footer/dots.
- Forbidden per CONTINUE/settle/button frame: storage reads/writes, property reads, provider/HTTP work, page-list/config computation, layout, text measurement, text/time/number formatting, ranking/slot computation, timezone conversion, scene/color derivation, table anchoring/clamping that mutates state, graph/Air geometry recompute, and snapshot rebuild.
- Background is prepared in the snapshot generation and drawn once fixed to screen. It is not looked up or derived during motion, and Pro/custom must not flash black.

Counters and timing QA:

- Instrument counters that must be zero during every drag CONTINUE, settle, swipe, UP, and DOWN frame after warm-up: `storageReads`, `storageWrites`, `propertyReads`, `providerCalls`, `httpRequests`, `pageListCalls`, `configCalls`, `layoutCalls`, `textMeasureCalls`, `formatCalls`, `rankingCalls`, `timezoneCalls`, `colorDeriveCalls`, `tableAnchorCalls`, `snapshotBuilds`, `generationSwaps`.
- Record draw primitive count, early-skipped primitive count, gradient rectangle count, input-to-first-frame latency, axis-lock frame time, `onUpdate` p50/p95/max, settle duration, distinct offset frame count, dropped/coalesced frame count, and safety-finalize count.
- Simulator QA must run the counter/timing assertions with the pixel-sequence matrix for all visible page pairs, Free/Pro/custom, wrap, Hourly/Daily horizontal and diagonal gestures. Static screenshots without counters/timing do not pass.
- Device QA on Forerunner 970 must log the same counters/timing with video for worst-case pages. Simulator pass is not device proof.
- Mutation test: change storage/properties/data/settings mid-drag and mid-settle; active generation pixels/footer/background/page list must stay frozen, zero-work counters stay zero, pending generation swaps only after settle/rest.

### Rejected: ViewLoop

`ViewLoop` would require splitting pages into separate View objects/factory delegates, loses direct control of dots/footer/table axis arbitration, and still has no finger-follow offset. It may give native discrete transition, but Christopher asked for hold-drag partial adjacent and reversal. Reject for this feature.

### Rejected: full-screen BufferedBitmap pages

Render current and adjacent to bitmaps at drag start, then `drawBitmap` at offsets per frame.

Problems:

- Raw pixel size 412,232 B per page at 16bpp; two pages 824,464 B before overhead.
- Graphics pool capacity and purge behavior on fr970 unverified. Purged bitmap must be re-rendered mid-gesture or locked, risking hitch/OOM.
- Allocation and full render of adjacent page at axis lock can hitch exactly when finger starts moving.
- Snapshot can go stale if data/settings change; invalidation adds complexity.
- Palette bitmaps risk gradient/text color banding; full-color bitmaps are the large case above.

Only reconsider if translated-draw frame budget fails on device and a one-bitmap adjacent-only experiment proves pool headroom, allocation time, purge behavior, and pixel fidelity on Christopher's 970. Simulator alone cannot prove this.

### Fallback if frame budget fails

In order:

1. Snapshot caching, element early-skip, 48-band drag gradient.
2. Coalesce CONTINUE redraws: request update only if offset changed at least 2px and at least 16ms since last requested frame; always draw final STOP/settle frames.
3. Reduce drag gradient to solid mood midpoint during active finger hold only, restore gradient on settle. Requires Christopher visual approval because background will pop.
4. Adjacent-page simplified render during drag, full render on settle. Requires Christopher approval; text/content must not jump.
5. Keep discrete swipe/button transition. Do not ship laggy finger-follow.

## Frame and memory budget

Targets, measured on fr970 device, not simulator:

| Metric | Target |
|---|---:|
| Vertical drag `onUpdate` p95 | <= 33ms |
| Vertical drag `onUpdate` max, excluding first axis-lock frame | <= 50ms |
| First axis-lock frame | <= 80ms, no visible freeze |
| Horizontal table drag `onUpdate` p95 | <= 33ms |
| Settle animation | 120 to 280ms, no dropped final frame, no callback-missed stuck offset |
| HTTP during drag/settle/navigation | 0 |
| Storage/property reads per CONTINUE frame | 0 after gesture snapshot |
| Extra heap for all visible screen snapshots | Report exact simulator/device memory delta, per-screen primitive/byte counts, warm-up/build time, and headroom by Free/Pro; no full-screen bitmap allocation assumed |
| Per-frame lookup/population work | Zero storage/property/provider/layout/measurement/formatting/ranking/timezone/config/color/table-anchor counters during drag/settle/button frames |

Instrumentation for beta proof: count CONTINUE events, coalesced/dropped frames, `onUpdate` p50/p95/max, input-to-first-frame latency, axis-lock time, settle duration/frame count, page commit/cancel, safety finalizes, snapshot generation/build time/memory, and every zero-work counter in the precompute principle. Keep instrumentation out of production or behind existing beta footer/debug flag if Christopher approves.

## Implementation plan

1. Pure gesture state machine in `Wx.mc` or equivalent testable module:
   - Axis lock, dead zone, offset clamp, adjacent delta from sign, velocity smoothing/projection, commit/cancel decision, settle duration, table momentum cap.
   - Unit tests first, including reversal across zero and opposite flick.
2. Render `oy` refactor with zero-offset golden screenshots:
   - Every Free and Pro page at `oy=0` pixel-diff against pre-change simulator states.
   - Offset states at `-300, -160, -110, -32, 0, 32, 110, 160, 300` for representative page pairs and wrap pair.
3. Delegate integration:
   - Vertical drag offset, swipe suppression token, tap no-op proof, button settle through same renderer, generation-token callback guard.
   - Horizontal table animated snap and axis arbitration.
4. Precomputed snapshot frame path:
   - Build immutable snapshots for all visible screens on entry/data/settings/page-list invalidation; atomic generation swap at rest/after settle; no per-frame storage/property/provider/layout/measurement/recompute; element early-skip; gradient band policy; counters/timing/memory report.
5. Simulator proof:
   - Scripted seed offsets and page pairs, Free black and Pro moods, Hourly/Daily diagonal gestures simulated through pure state tests plus screenshot states.
   - Simulator mouse drag if available, but label it simulator input proof only.
6. Device proof on Christopher's 970 before upload approval:
   - Slow vertical hold, partial adjacent, reverse across zero, release cancel.
   - Slow drag past commit, flick commit, opposite flick cancel/reverse.
   - Wrap last to first and first to last.
   - Hourly/Daily horizontal hold/reverse, diagonal vertical page change, diagonal horizontal column drag.
   - UP/DOWN during settle, tap, ENTER, BACK.
   - Free black and Pro gradient, worst-case pages: Hourly, Daily, Trend, Air, Custom.
   - Video plus frame timing log.
7. Documentation sync by Design after approval and after implementation behavior is verified. Implementation reports exact behavior, tests, memory, frame timings, photos/video. No upload without Christopher approval after complete unique app-page photo set if listing photos change.

## Acceptance tests

### Pure logic

- Dead zone: movement 8px or less, no offset, no commit.
- Axis lock vertical/horizontal/diagonal ambiguous, locked axis never switches.
- Offset clamp plus/minus 454, adjacent delta flips when crossing zero, wrap indices both ends, one-page list cancel.
- Commit thresholds: projected 109 cancel, 110 commit; slow 159 cancel unless projection commits, 160 commit; flick 699 no flick-commit, 700 with 32px commit; pause over 120ms zeroes velocity.
- Settle duration clamp 120/280ms and target offsets.
- Table: momentum cap 2 columns, snap nearest, first/last clamp, STOP coordinates win over last CONTINUE.

### Simulator

- All pages rest state unchanged.
- Offset screenshot matrix above, no black gap, no seam overlap, footer/dots clipped with page, text outside circle only as clipped partial page during drag, no text overlap within either page.
- Free black, Pro clear/rain/snow/custom gradient.
- Hourly/Daily horizontal offsets and vertical page drag from table.
- Settings custom order/exclusions adjacent page correctness.
- Precompute counters: after warm-up, all zero-work counters remain zero for every drag/settle/swipe/UP/DOWN frame and every visible page pair; snapshot generation frozen under mid-motion storage/property/data/settings mutation; pending generation swaps after settle/rest; build time/memory/headroom reported.

### Device

- Video proof listed in plan step 6.
- Frame budget table and zero-work counter contract met on worst-case pages, with input-to-first-frame and axis-lock latency logged.
- No double page move from drag plus swipe.
- No tap refresh, no ENTER/BACK regression.
- No HTTP request during navigation/drag/settle, verified by requested-host log or fetch timestamp unchanged.
- Glance list behavior unchanged; foreground opens normally.

## Approved defaults, tune only with device proof

1. Commit threshold feel: proposed projected 110px / slow 160px / flick 700px/s. Native exact thresholds are not exposed; device video tuning may change these.
2. Background during drag: fixed gradient proposed. Alternative is gradient moves with each page, which would require per-page background bands and may show seam; not recommended.
3. Footer/dots during drag: translate with page proposed. Alternative fixed chrome risks overlap with incoming content.
4. Overscroll at table ends and one-page maximum per vertical touch: proposed hard clamp, no rubber-band v1.

## Risks and unverified items

- Exact DragEvent CONTINUE rate, coordinate jitter, swipe/tap/select ordering, and BACK delivery during drag on fr970 firmware are unverified until device event log/video.
- Simulator touch behavior may differ from device, especially swipe versus drag. Simulator pass is not device proof.
- Two-page translated draw cost is unknown until `oy` refactor and device timing. Worst case is Pro gradient plus Hourly/Daily/Trend/Air/Custom content.
- `WatchUi.animate` callback timing and interruption behavior must be generation-guarded; `cancelAllAnimations` final-frame semantics make naive cancellation wrong.
- BufferedBitmap pool capacity on fr970 unverified; rejected unless translated draw fails and device experiment proves it.

## Approved glance/transition amendment, Jan 1, 2027 1:30 PM PST

Approved target Jan 1, 2027 1:30 PM PST: glance/transition fix incorporated into touch drag. Glance icon unchanged; measured segment layout tries larger fonts (line 1 FONT_SMALL, line 2 FONT_TINY) with width/height/bbox fit; precip-percent segment stored by field role and drawn blue 0x4FC3F7, humidity/cloud percent normal, missing precip blue N/A, never fake 0%. Remove 1.0.12 clipped-reveal/black-fill transition and dead reveal path. Finger drag, swipe, UP, and DOWN use one offset renderer: fixed background drawn once, current plus adjacent translated/clipped in exact bands, footer/dots translate with page, precomputed immutable snapshots frozen during motion, zero HTTP/storage/property/layout/measurement/recompute per frame. Pro/custom background must not flash black; Free/All black exempt only because black at rest. Button settle target 250 ms, release settle 120-280 ms, device frame p95 <=33 ms/max <=50 ms. QA must reproduce 1.0.12 black transition, then pass cropped 454x454 pixel-sequence black-band/background/seam/footer/text assertions, pure tests, simulator matrix, and Forerunner 970 glance photo/video/frame log. Source: DEVICE-BUGS-1.0.12-2027-01-01.md plus TOUCH-DRAG-NAVIGATION.md. Not in 1.0.12; implementation and device proof owed, not live.

Precompute/minimize-latency principle approved Jan 1, 2027 1:31 PM PST: immutable render snapshots for all visible screens are prepared before interaction from data/settings/page-list state; drag/settle frames only offset/clip/draw prepared content, with zero storage/property/provider/layout/measurement/recompute, proven by counters and timing in simulator and on device. No full-screen bitmap assumption. Source: Christopher Jan 1, 2027 1:31 PM PST. Not in 1.0.12; implementation and device proof owed, not live.
