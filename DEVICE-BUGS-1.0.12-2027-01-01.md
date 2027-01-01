# Weather To Go 1.0.12 device bugs: glance text and transition

Status: approved by Christopher Jan 1, 2027 1:30 PM PST, incorporated into touch-drag task; precompute/minimize-latency principle added Jan 1, 2027 1:31 PM PST. Implementation, simulator QA, and Forerunner 970 device proof owed; not in 1.0.12 and not live.

Evidence:

- Photo: `workspace/user/files/70a7df0f-89a8-4062-a807-ef1c2104bf41_10_kmi4.jpg`
  - Glance icon size good.
  - Fields visible: `51° Overcast`, `53°/49°  0%`.
  - Christopher: text can be a little bigger; precip percent is not blue.
- Video: `workspace/user/media_library/video/36/367830d6f5c83e7b45e422677caf49a12d206a3255ba8e6b354581f5ba3f3693.mp4`
  - 31.76s, 1280x720, 30fps.
  - Now to Today to Tomorrow to Hourly.
  - Pro gradient pages flash to black during transition, outgoing and incoming content overlap/clip at seam, footer/dots stay fixed while page content reveals, transition feels slow.
- Repo inspected: HEAD `62c4fcb` Weather To Go 1.0.12, plus uncommitted touch-drag work in `source/Views.mc`, `source/Wx.mc`, `source/Tests.mc`, `seed-src/SeedHook.mc`, `tools/capture_v113.sh`.
- Touch spec read: `TOUCH-DRAG-NAVIGATION.md`.

## Verdict

| # | Bug | Root cause | Fix route |
|---|---|---|---|
| 1 | Glance text small | Line 1 capped `FONT_TINY`, line 2 capped `FONT_XTINY`; fixed percent y positions; no measured font-height layout | Measured segment layout: line 1 try `FONT_SMALL > FONT_TINY > FONT_XTINY`, line 2 try `FONT_TINY > FONT_XTINY`, choose largest pair fitting width and height |
| 2 | Glance `0%` white/pale | Snapshot stores plain strings; glance draws whole line 2 one color `0xDCEFFF`; field identity lost | Store glance segments with color role; draw precip segment `0x4FC3F7` on black glance, other segments white/pale |
| 3 | Transition black background/bands | 1.0.12 transition explicitly fills full screen black after drawing gradient, then clipped reveal of static pages | Delete clipped-reveal transition; use touch-drag offset renderer for drag, swipe, UP/DOWN: fixed background drawn once, current and adjacent translated and clipped |
| 4 | Overlap/clipped seam, footer updating wrong | 1.0.12 pages do not translate; reveal clip exposes static incoming page while outgoing remains static; footer/dots drawn once fixed for incoming page | Translate each page, footer, dots with its own `oy`; clip bands partition screen exactly; snapshot page/data/footer at gesture/settle start |
| 5 | Slow transition | Nominal 250ms, but each frame draws gradient, black fill, two full pages, footer/dots, plus page computations/storage/property reads; Today/Tomorrow/Hourly recompute ranking/table each frame | Precompute immutable snapshots for all visible screens before interaction; drag/settle frames only offset/clip/draw prepared content with zero lookup/population/recompute counters; early-skip off-band elements; 48-band drag gradient only if pixel gate passes; frame timing p95/max gate; settle 120 to 280ms by remaining distance |

Uncommitted touch-drag code is directionally correct, but not yet proof. It still has QA holes listed below. Do not upload on simulator screenshots alone.

## Bug 1 and 2: glance

### Verified current code

`source/Views.mc:291-354` `GlanceView.drawGlanceBox`:

- `tx = ox + 8`, `tw = w - 16`.
- Snapshot path:
  - line 1 at `oy + h * 16 / 100`, fonts `[FONT_TINY, FONT_XTINY]`, color `0xFFFFFF`.
  - line 2 at `oy + h * 52 / 100`, fonts `[FONT_XTINY]`, color `0xDCEFFF`.
- Fallback `glanceCur/cur` path:
  - line 1 same font cap and white.
  - line 2 builds `hl + "  " + pop`, draws whole string `0xDCEFFF`.
- `fit()` measures width only with `getTextWidthInPixels`; it does not measure font height, line bbox, segment widths, or vertical overlap.

`source/Wx.mc:2410-2450`:

- `glanceLinesFor()` returns two plain strings.
- Default fields `[1, 26, 2, 4]`: feels, condition, high/low, precip.
- `storeGlanceSnapshot()` stores `glanceLines`, `glanceCur`, `glanceMeta`.
- Plain strings lose which substring is precip. A glance-side string search for `%` is wrong: humidity/cloud fields also contain `%`, custom field order can move precip to line 1, and condition text must never be recolored by pattern matching.

Photo proof: icon good, fields present. Remaining glance bug is typography/color only, not missing data.

### Approved target layout

Keep icon unchanged. Keep two lines, four fields, no Rain label.

Text layout must be measured from actual glance canvas `w x h`, not assumed 299x130. Simulator seed box is 299x130, real glance canvas must be logged/proven on device.

Segment model:

```text
glanceSegments = [
  [ [text, role], [text, role] ],   // line 1: field1, field2
  [ [text, role], [text, role] ]    // line 2: field3, field4
]
role: 0 normal, 1 precip-percent
```

- Store segments in foreground/background snapshot code where field codes are known.
- Precip role for field codes that are precip chance: 4 Precip, 5 Rain 3h, 6 Rain 12h, 7 Precip Today, 8 Precip Tmrw. Precip amount code 24 is not percent; keep normal color unless Christopher changes rule.
- Humidity code 9 and Clouds code 16 percent stay normal color.
- `N/A` from a precip field keeps precip role and blue color, so missing precip is still identified by position/color. Never fake `0%`.
- Backward compatibility: if only old `glanceLines` exists after upgrade, draw old lines normal color until next snapshot; do not pattern-match percent. Fallback `glanceCur` path can construct segments directly and color pop blue immediately.
- Glance view remains standalone: no `Wx`, no provider work, no bitmap load. It only reads segment snapshot and maps role to color.

Colors on black glance band:

| Segment | Color |
|---|---|
| Line 1 normal | `0xFFFFFF` |
| Line 2 normal | `0xDCEFFF` or white if larger font needs contrast; keep pale only if photo proof readable |
| Precip percent/N/A | `0x4FC3F7` |

`0x4FC3F7` matches existing Free-black precip blue in `Wx.precipForScene(SCENE_FREE_BLACK)`. Glance background in photo is black for both tiers, so deep-blue scene colors must not be used in glance.

Font selection:

1. Candidate pairs in order:
   - `[FONT_SMALL, FONT_TINY]`
   - `[FONT_SMALL, FONT_XTINY]`
   - `[FONT_TINY, FONT_TINY]`
   - `[FONT_TINY, FONT_XTINY]`
   - `[FONT_XTINY, FONT_XTINY]`
2. For each pair, measure every segment with `dc.getTextWidthInPixels(text, font)` and line height with `dc.getFontHeight(font)` or `dc.getTextDimensions(text, font)`.
3. Line width = segment widths + measured gap. Gap target: width of two spaces at line font, minimum 10px, maximum 18px. Do not concatenate then guess segment x.
4. Fit only if:
   - line width `<= w - 16`
   - total height `line1H + gapY + line2H <= h - 12`
   - gapY between 4 and 10px
   - each bbox inside glance canvas with at least 6px top/bottom inset and 8px left/right inset
   - line bboxes do not overlap
5. Vertically center the measured two-line block in canvas. Do not keep fixed 16%/52% y once font size changes.
6. If no pair fits, shrink only the longest normal segment by ellipsis at `FONT_XTINY`; never ellipsize precip percent/N/A, temperature, or high/low before condition/custom long text. If still no fit, use smallest pair and ellipsis longest segment; bbox gate still must pass.
7. Long condition/custom fields: font pair may drop, but default `51° Overcast` / `53°/49° 0%` must render larger than 1.0.12: line 1 at least `FONT_SMALL` if measured fit, line 2 at least `FONT_TINY` if measured fit. If real canvas prevents that, report measured canvas/font dimensions as blocker, do not silently keep small text.

Acceptance examples:

| Case | Required |
|---|---|
| Default photo values | `51° Overcast` larger, `53°/49°` normal, `0%` blue, no overlap, icon unchanged |
| Precip 100% | `100%` blue, measured fit, no ellipsis on percent |
| Precip N/A | `N/A` blue in precip slot, no fake 0% |
| Long condition | Font drops or condition ellipsizes, temp/high-low/precip intact |
| Custom precip on line 1 | Precip segment blue on line 1; humidity/cloud percent normal |
| Old snapshot upgrade | Old plain lines readable, next snapshot writes segments |
| Empty/error | Loading/error text measured, no overlap, no blue percent invented |

## Bug 3 to 5: transition

### Verified 1.0.12 root cause

HEAD `62c4fcb`, `source/Views.mc:441-512`:

1. `onUpdate` first draws Pro/custom gradient or Free black.
2. If transition active, it then does:

```monkeyc
dc.setColor(0x000000, Graphics.COLOR_TRANSPARENT);
dc.fillRectangle(0, 0, w, h);
```

Comment says: `Custom 250ms prototype: solid background (no gradient), outgoing/incoming clipped reveal.`

That is the black background Christopher saw. It is not a device artifact and not Free mode. Video pages are Pro gradient at rest, black during transition, gradient again after settle.

3. Pages are static. Clip reveal only changes which horizontal band of each static page is visible:
   - DOWN/next: outgoing top band, incoming bottom band.
   - UP/previous: outgoing bottom band, incoming top band.
   - Neither page translates. Titles, rows, footer content appear cut at seam and overlap visually because both pages use same absolute y layout.
4. Footer/dots drawn once after reveal, fixed at bottom, using incoming page identity. During reveal they do not belong to either translated page; footer text can update before incoming page has arrived.
5. `movePage` sets `page = next` immediately, animates `transY` 454 to 0 over 0.25s. Safety finalize after 300ms.
6. Slow feel: nominal duration is 250ms, but frame cost is high:
   - gradient 96 rectangles, then black full-screen fill;
   - two full page draws per frame, even bands mostly clipped;
   - Today/Tomorrow ranking, slots, what-changed/places, Hourly table anchor/clamp, footer source/age recomputed;
   - storage/property/page-list reads inside page/footer/dots paths;
   - text measurement for clipped elements still executes.
   - If `onUpdate` exceeds animation frame budget, `WatchUi.animate` still advances by time, so motion becomes few large jumps, then safety/final frame. Perceived slow/broken, even though requested period is 250ms.
7. QA miss: seed state 36 froze one transition offset `transY=180` with future start time. It proved a static screenshot could be captured, not duration, frame count, black-band absence, footer motion, seam overlap, or device behavior. Unit test only checked `transitionOffsetY` arithmetic.

### Uncommitted touch-drag code: what is right, what is still risky

Current working tree `source/Views.mc:512-604`, `1670-1916`, `source/Wx.mc:2037-2100`:

Right direction:

- Background drawn once before pages; no explicit black fill in drag path.
- `dragY` offset, current page `oy=dragY`, adjacent `oy=dragY +/- h`.
- Clip bands partition screen: current band plus adjacent band.
- Footer/dots drawn per page with page offset/index.
- Axis lock, dead zone, commit thresholds, settle duration 120 to 280ms, table snap animation.
- Snapshot of page list and selected storage keys at gesture start.
- Seed states 37 to 42 for partial drag offsets.

Still risky / incomplete:

1. Background band count changes 96 at rest to 48 during drag/settle. That can pop banding/color at start/end. Pixel gate must prove no visible jump, or keep 96 and meet frame budget another way.
2. Snapshot is partial:
   - `dataGet()` covers some storage keys, but page draws still call `Wx.config()`, properties, `Wx.sourceLabel()`, `Wx.placesText()`, `Wx.whatChangedText()`, ranking functions, time formatting, and other storage/property paths per frame.
   - Footer calls `Wx.sourceLabel()` live; age/stale recompute live. Footer can change mid-settle.
   - `curScene/custom` recompute per frame from live cur/properties. Background can change mid-drag if data/settings update.
   - Table draw mutates `hourPx/dayPx/hourOffset/dayOffset/colW` during render, including current-period anchoring. Adjacent Hourly/Daily render can mutate table state while vertical drag is in progress.
3. Clip restore in table draw is approximate:
   - `drawTable` sets table clip, then restores to full-width band based only on `Scene.oy` sign.
   - For adjacent page, correct band is not simply `oy<0 ? top band : bottom band` when `oy` is adjacent offset such as `dragY+454` or `dragY-454`. Example drag up `dragY=-160`: adjacent Hourly `oy=294`, table restore sets clip `y=294..454`, but adjacent visible band is `294..454` only for footer/drag hint; table content above 294 is correctly clipped, yet any later draw in same page below table is constrained. Example drag down `dragY=160`: adjacent previous Hourly `oy=-294`, restore sets clip `0..160`, correct visible band. The general rule must be explicit visible band passed through render, not inferred from `oy`.
   - Nested clip behavior must be proven. Do not assume `setClip` intersects previous clip; code currently replaces clip. Render API must carry `bandY0/bandY1` and restore exactly that band.
4. Early-skip is partial:
   - `Scene.text/fitText/icon` skip some off-screen y, but page functions still compute rankings, slots, table entries, graph ranges, Air arcs, alerts, custom fields before drawing.
   - Clipped text still measures width in many paths.
   - Two-page draw can still exceed 33ms on device for Today/Tomorrow/Hourly/Custom/Air.
5. Frame instrumentation exists (`frameN/frameSumMs/frameMaxMs/frameOver33`) but no p95, no per-transition duration, no dropped-frame count, no seed/device gate reading it. Seed log only prints cumulative max/over33.
6. Seed states 37 to 42 are static offsets. They do not prove:
   - button UP/DOWN settle sequence;
   - swipe settle sequence;
   - finger hold/reverse/release;
   - black-band absence across time;
   - footer/dots translation;
   - duration/frame rate;
   - table horizontal snap;
   - diagonal axis arbitration.
7. Capture script gate expects 58 tests and 43 states, but screenshots are full simulator window 1600x1200, not cropped 454x454 watch pixels. Pixel assertions on those files would include simulator chrome and cannot prove black bands.
8. `movePage` button settle starts `dragY=0` and animates to `-454/+454`. That matches drag commit direction, but first frame must already show adjacent entering; if animation callback/update ordering draws rest frame first, button press can flash current page then jump. Device video/frame log must prove no flash.
9. Settle safety finalize at 400ms can hide callback/frame failure by snapping. Gate must count safety finalizes; any safety finalize in normal settle is failure, not pass.
10. Old `transY/transFrom/finishTransition` remains in working tree. Remove dead transition path so QA cannot pass old reveal by accident and future code cannot re-enable black reveal.

## Touch-drag spec amendment

These non-negotiable rules amend `TOUCH-DRAG-NAVIGATION.md` as approved Jan 1, 2027 1:30 PM PST.

1. One renderer only:
   - Finger drag, flick/swipe, UP, DOWN all use offset renderer.
   - No clipped-reveal transition, no solid-black transition background, no native slide fallback for page navigation.
   - Free black is allowed only because Free background is black at rest and during motion. Pro/custom/preset background must remain same mood/gradient family during drag/settle; no black band, black flash, or black seam.
2. Background:
   - Draw background once per frame, fixed to screen.
   - Snapshot scene/custom/preset at gesture/settle start; data/settings refresh cannot change background mid-motion.
   - Drag gradient band count may differ only if pixel gate proves no visible pop at motion start/end and no black rows. Otherwise use rest band count.
3. Page bands:
   - Current and adjacent page content translate by `oy`.
   - Visible bands partition `[0,454)` exactly: no gap, no overlap, seam at `454+dragY` for drag up or `dragY` for drag down.
   - Every draw helper receives or respects explicit band. Table/graph/Air clip restore returns to page band, never full screen and never inferred band.
   - Footer/dots translate/clip with their page. No fixed footer/dots during motion.
4. Precomputed snapshots, minimize latency:
   - Before interaction, build immutable render snapshots for all visible screens: layout, text segments/fonts/colors, measured bboxes, background/gradient, table/graph/Air geometry, footer/dots, table offsets/anchors, and every storage/property-derived value page draws need. Current plus wrap neighbors first; any reduction below all visible screens requires measured memory proof, report, and explicit approval.
   - Invalidate/rebuild only on data, settings, tier/page-list/order, provider/location/timezone/unit/color/footer, table-anchor, or relevant time-bucket change. Build off the motion path; atomic generation swap at rest/after settle. Data/settings during motion queue a pending generation and never mutate the frozen in-use generation.
   - Drag/settle/button frames only select prepared current/adjacent snapshots, compute offset/seam/clip bands, early-skip, and draw. Zero HTTP/provider, storage reads/writes, property reads, page-list/config, layout, text measurement, formatting, ranking, timezone, color derivation, table anchoring, or snapshot rebuild per frame.
   - Prepared draw lists are required; no full-screen bitmap assumption. Report snapshot build time, primitive counts, heap bytes/headroom by Free/Pro, and warm-up completion. First drag/axis-lock frame must not pay adjacent-screen build cost.
   - Render must not mutate navigation/table/snapshot state. Current-period table anchoring happens during snapshot build or after motion, not inside adjacent-page render.
5. Motion timing:
   - Finger follows 1:1 after 8px dead zone.
   - Release settle 120 to 280ms by remaining distance, ease-out.
   - Button/swipe full-page settle target 250ms, acceptable measured 220 to 300ms on device including final frame.
   - No safety-finalize snap in normal operation. Callback missed or settle over 320ms is QA failure with root cause.
6. Frame budget and zero-work counters:
   - Device `onUpdate` p95 `<=33ms`, max `<=50ms` excluding first axis-lock frame `<=80ms`; log input-to-first-frame latency and `onUpdate` p50/p95/max.
   - At least 6 distinct offset frames for a full-page button settle on device video/log; no single jump from rest to settled.
   - Drag CONTINUE coalescing may skip redraw only if offset change `<2px` and `<16ms`; final STOP/settle frames always draw. Log dropped/coalesced frames and safety finalizes.
   - Counters must be zero during drag/settle/swipe/UP/DOWN after warm-up: storage reads/writes, property reads, provider/HTTP, page-list/config, layout, text measurement, formatting, ranking, timezone, color derivation, table anchoring, snapshot builds, generation swaps. Simulator and device QA both assert counters; static screenshots alone do not pass.
7. QA gate:
   - Static seed screenshots are necessary, not sufficient.
   - Gate must include cropped watch-pixel sequence assertions and device video/log proof before upload approval.

## Reproduction plan

### Reproduce 1.0.12 bug first

Before fixing, capture failing evidence from HEAD `62c4fcb` behavior in simulator seed or device video frames:

- Pro Now/Today/Tomorrow/Hourly at rest: gradient background.
- Transition mid-frame: black background rows where gradient should be.
- Footer/dots fixed while seam moves.
- Static page content clipped at seam, not translated.

Existing Christopher video already reproduces on device. Simulator reproduction must use cropped watch face pixels, not full simulator window.

### Simulator frame sequence

Add seed/script states that render deterministic offset sequence for page pairs:

| Pair | Offsets |
|---|---|
| Now -> Today | `0, -32, -110, -160, -227, -300, -422, -454` |
| Today -> Tomorrow | same |
| Tomorrow -> Hourly | same |
| Hourly -> Daily | same |
| Daily -> Trend | same |
| Air -> Custom | same |
| Unlock -> Now wrap | same |
| Now -> Unlock previous | `0, 32, 110, 160, 227, 300, 422, 454` |
| Hourly vertical drag | `-160, 160` with table offset preserved |
| Hourly horizontal drag | table px offsets `0, 23, 45, 67, 90` and snap targets |

Tiers/moods:

- Free black: black allowed everywhere background.
- Pro overcast/clouds: video case.
- Pro clear day, rain, snow/light, clear night, sunset, custom gradient, All black preset.
- Footer on and off.
- Provider footer updating/stale text frozen during motion.

Capture requirements:

- Crop exact 454x454 watch face from simulator, or render offscreen if tooling supports it. Record crop coordinates and verify circle mask.
- Save PNG sequence plus manifest: page pair, tier, mood, offset, footer state, frame index, expected seam y.
- No manual screenshot eyeballing as gate. Script computes assertions and fails nonzero.

### Pixel assertions

For each frame inside circle mask:

1. Black-band assertion, Pro/custom non-black mood:
   - Count near-black pixels `r<12,g<12,b<12` by row.
   - Fail if any contiguous row band height `>=8px` has `>=90%` near-black pixels across circle chord, excluding known black content regions such as QR code on Unlock and text glyphs.
   - For Now/Today/Tomorrow/Hourly video pairs, stricter: fail if any row `>=4px` high is `>=95%` near-black across chord during transition.
   - Free black and All black preset exempt from black-band failure, but seam/footer assertions still apply.
2. Background continuity:
   - Sample background-only columns/rows away from text for each mood; compare transition frame background gradient to rest frame at same y.
   - Fail if median absolute channel difference `>18` for sampled background pixels, or if background changes from gradient to black at motion start/end.
   - 48-band vs 96-band drag gradient must pass this at first motion frame and final settle frame.
3. Seam partition:
   - Expected seam y from offset. Assert content above/below seam belongs to correct page by template/color markers or seed page labels in test build.
   - Fail on gap row, duplicated footer/dots, or footer/dots from both pages fully visible at same time except clipped partials at seam.
4. Footer/dots translation:
   - Detect footer text/dots bbox or use seed markers. Footer y must equal rest footer y + page `oy` within 2px for each visible page fragment.
   - Active dot index must match page fragment.
5. Text bbox/overlap:
   - Rest frames: every label/value bbox inside circle safe chord, pairwise no overlap.
   - Motion frames: text may be clipped by seam/circle only as translated page fragment; within each page fragment, bboxes must not overlap each other.
   - Glance: segment bboxes inside glance canvas, line bboxes disjoint, precip segment pixels predominantly blue `b>r+40 and b>g+20`, normal segment not blue-dominant.
6. Duration/frame:
   - Simulator log: offset sequence timestamps, settle start/end, frame count, `onUpdate` durations.
   - Device log/video: button settle measured 220 to 300ms, at least 6 distinct offsets, p95/max frame budget above, zero safety finalizes.

### Pure/unit tests

Add tests that fail on 1.0.12 design:

- Transition renderer selection: page navigation never selects clipped reveal or black fill. If code structure cannot unit test draw calls, grep/static gate forbids transition black fill and `transFrom/transY` reveal path in shipped source.
- Band partition math for offsets `-454,-300,-160,-32,0,32,160,300,454`.
- Adjacent page/footer/dot identity for wrap and custom order.
- Precompute freeze/counters: all visible screens prepared before drag; footer text, background, page list, layout, and prepared content unchanged when storage/properties/data/settings change mid-drag or mid-settle; zero-work counters stay zero; pending generation swaps only after settle/rest; build time/memory/headroom reported; no full-screen bitmap assumed.
- Table clip band restore returns explicit band for current and adjacent Hourly/Daily.
- Render no-mutation: table offsets/page/drag state unchanged after draw at offset.
- Glance segment roles: precip codes blue role, humidity/cloud normal, custom order, old snapshot fallback.
- Glance font-pair selection with measured widths/heights supplied by fake metrics: default fits larger pair, long condition drops pair, precip never ellipsized first.
- Settle duration and safety finalize count.

### Device proof

Christopher 970 video plus log, before upload approval:

1. Glance photo: icon same size, text bigger, `0%`/precip blue.
2. UP/DOWN Now -> Today -> Tomorrow -> Hourly -> Daily, Pro gradient: no black flash/band, pages translate, footer/dots move with page, settle about 250ms.
3. Finger hold vertical drag partial, reverse across zero, release cancel; drag past commit; flick commit.
4. Hourly/Daily horizontal hold/reverse/snap; diagonal vertical page change; diagonal horizontal column drag.
5. Free black transition: black background expected, still translated pages/footer/dots, no seam overlap.
6. Wrap last -> first and first -> last.
7. Frame log: p95/max, settle durations, safety finalize count 0, HTTP count 0 during navigation.

## Implementation order, approved

1. Glance segments + measured font layout. Simulator glance states default/long/100%/N/A/custom precip line 1/old snapshot. Device glance photo proof owed.
2. Remove 1.0.12 clipped-reveal/black transition and dead `transY/transFrom` path.
3. Finish offset renderer with precomputed immutable snapshots for all visible screens, invalidation/generation swap, band/clip/no-mutation rules, and zero-work counters from amendment.
4. Add cropped pixel-sequence QA gate, pure tests, and counter/timing assertions; make gate fail on reproduced 1.0.12 black transition and on any per-frame lookup/population/recompute before accepting fix.
5. Simulator proof matrix, then device proof matrix. No upload without Christopher approval after complete unique app-page photos if listing photos change.

## Defaults and tune-only items

1. Glance line 2 normal color: keep pale `0xDCEFFF`, or white for larger text contrast. Recommendation: white line 1, pale line 2 only if photo proof readable; precip blue either way.
2. Drag gradient 48 bands: accept only if pixel gate shows no pop. Recommendation: gate decides; if pop, keep 96 bands and optimize snapshot/early-skip.
3. Button settle duration: keep 250ms target. Recommendation: yes, fix frame cost/black reveal first; tune only after device video.

## Precompute principle status

Precompute/minimize-latency principle approved Jan 1, 2027 1:31 PM PST: immutable render snapshots for all visible screens are prepared before interaction from data/settings/page-list state; drag/settle frames only offset/clip/draw prepared content, with zero storage/property/provider/layout/measurement/recompute, proven by counters and timing in simulator and on device. No full-screen bitmap assumption. Source: Christopher Jan 1, 2027 1:31 PM PST. Not in 1.0.12; implementation and device proof owed, not live.
