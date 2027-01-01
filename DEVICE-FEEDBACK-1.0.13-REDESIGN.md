# Weather To Go 1.0.13 device feedback and redesign

Status: design research, plan, spec, mockups. Not approved, not implemented, not live.
Date: Jan 1, 2027. Device: Christopher Forerunner 970 photos.
Code inspected: private repo HEAD `d721d53` 1.0.13.
Assets: `~/workspace/your_files/owm-weather-970-design/v113-redesign/`

- [Redesign screens](sandbox://workspace/your_files/owm-weather-970-design/v113-redesign/redesign-screens-sheet.png)
- [25 condition icons](sandbox://workspace/your_files/owm-weather-970-design/v113-redesign/condition-icons-25.png)
- Individual: `01-now.png`, `02-today.png`, `03-tomorrow.png`, `04-hourly.png`, `05-daily.png`, `06-trend.png`

## Verdict by item

| # | Feedback | Finding | Proposed fix |
|---|---|---|---|
| 1 | Finger drag/hold screens works | Keep | No regression. Preserve axis lock, reverse, cancel, settle. |
| 2 | Air looks good | Keep | No redesign except shared icon/background tokens. |
| 3 | UP/DOWN delay | Verified code causes below | Precompute snapshot at rest; button starts motion first frame; shorter button settle; queue/reverse input. |
| 4 | Horizontal Hourly/Daily crash | Exact device exception unverified; verified high-risk paths below | Reproduce with frame/storage counters, coalesce, snapshot table, freeze cleanup, watchdog/OOM gate. |
| 5 | Trend at least 3 Y labels each side | Current exactly 2 each | Temp top/mid/bottom; precip 100/50/0; light gridlines. |
| 6 | Trend buffer, extrema not axis ends | Current tMin/tMax are axis ends unless range under 4 | Nice-number padded domain. Photo 47 to 51 becomes 45/49/53. |
| 7 | Gradient horizontal lines | Current 96 bands rest, 48 motion; integer RGB steps | Precomputed dithered gradient bitmap or ordered dither strips; fewer perceptual steps, no per-frame cost. |
| 8 | UX research, simpler Now/Today/Tomorrow | Current repeats labels, status, ranges | One decision, one hero, three chunks max. |
| 9 | Hourly remove legend; wind unit/icon | Legend still drawn Views.mc:1073 | Remove. Wind arrow/gust glyph plus value and unit in row. |
| 10 | Daily remove legend | Legend still drawn Views.mc:1075 | Remove. High over divider over low is self-evident. |
| 11 | Now smart Today/Tomorrow lines; native large icons/text | Smart functions exist Wx.mc:408,627 but Now does not surface both cleanly | Two-line smart card under three icon metrics. |
| 12 | Clouds ugly; modern own icons all conditions | Procedural cloud is three circles plus rectangle, flat/grey | New rounded layered icon family, 25 canonical thumbnails in asset sheet. |

## 3. Button delay root cause

Verified in `source/Views.mc`:

1. `onKey` calls `movePage`, which synchronously calls `captureSnapshot()` before animation.
2. `captureSnapshot()` calls `Wx.freezeBegin()`: 51 property reads, tier, meta, provider, source, attribution, places, trial, What Changed.
3. It then reads 14 Storage keys, computes scene/custom/preset, and builds footer text for 10 page IDs.
4. Only after that does `settleTo()` start `WatchUi.animate` for a full 454px page. `Wx.settleMs(454)=249ms`.
5. First animation frames draw fixed gradient plus current and adjacent full pages. `drawFrame()` still recomputes scene/custom/page list on some frames despite snapshot.
6. `movePage()` returns immediately while `settling`, so a second press during 249ms is dropped. That feels like delay/unresponsiveness, especially repeated UP/DOWN.

This is not primarily network. No fetch is in button path inspected.

### Button spec

- Maintain immutable render snapshot at rest, invalidated only data/settings/tier/page-list/provider/location/timezone/unit/color/footer/time-bucket change.
- Button handler does O(1): record delta, set dragY initial nonzero step, request update, start animation. Zero Storage/Properties/layout/text measurement in handler.
- Input-to-first-motion target: next display frame; measure handler timestamp to first `onUpdate` with changed dragY.
- Button settle target 180ms full page, ease-out. Finger release keeps distance-based 120 to 280ms.
- Press during settle: queue latest delta or reverse from current offset; never silently drop. Two same-direction presses may advance two pages only if second arrives after first commit point; otherwise queue one.
- QA: 20 rapid DOWN, 20 rapid UP, alternating, wrap, Free black, Pro gradient, Hourly/Daily adjacent, settings changed closed app. Assert no dropped final intent, frame p95 at most 33ms, max at most 50ms, zero lookup counters during motion.

## 4. Horizontal drag crash

Exact exception is unverified because no device crash log was supplied. Do not claim one root cause as proven. Verified defects/risks in current code:

1. Every horizontal `DRAG_TYPE_CONTINUE` calls `WatchUi.requestUpdate()` with no coalescing. Vertical drag has `shouldDrawFrame`; horizontal does not.
2. Horizontal motion keeps `dragY=0` and `settling=false`, so gradient uses 96 bands, not 48.
3. `dataGet()` only serves snapshot when `dragY != 0 || settling`. Horizontal table therefore reads Storage repeatedly during drag/snap: table list, current, footer/source paths.
4. `drawFrame()` recomputes scene, custom colors/preset, background enabled, page list before table draw.
5. `drawTable()` reads units/columns, anchors current period, measures/fits every visible label/icon each frame, scans all hourly entries for merged precip spans.
6. `animateSnap()` animates `hourPx/dayPx`, causing repeated full redraws after release.
7. Drag START captures snapshot and calls `freezeBegin()`. Horizontal STOP clears `snapPages/snapData` but does not call `Wx.freezeEnd()`. Frozen dictionaries/strings remain retained and state is inconsistent for later draws.
8. Merged precip span can compute rounded-rectangle width `cx1-cx0-6`; a barely visible span under 6px gives negative width. This is an Hourly-only exception risk, not sufficient to explain Daily.
9. Table clip is set, then restored to page band; any exception between set/restore leaves clip state wrong for later frame. Defensive restore is required.

Most likely common mechanism: uncoalesced full-screen redraw plus repeated Storage/property/layout work during CONTINUE and snap, causing watchdog, memory pressure, or both on device. Simulator passing does not disprove it.

### Reproduction and fix spec

- Add counters: drag events, requestUpdate calls, onUpdate frames, Storage reads, property reads, text measurements, gradient rects, frame ms histogram, free memory if API exposes it, freeze begin/end balance.
- Simulator scripted gestures: Hourly and Daily, slow drag, fast flick, reverse, hold at edge, diagonal, 100 CONTINUE events, release momentum, second drag during snap, 3/4/5 columns, merged span edge, missing/short lists, Free/Pro/custom.
- Device proof: same matrix on 970, video plus counters. Crash log captured if available.
- Horizontal CONTINUE coalesced same as vertical: draw only moved at least 2px or at least 16ms, final STOP exact.
- Table snapshot active for horizontal drag and snap. Zero Storage/property/layout recompute per frame. Precompute column draw lists for visible plus one each side; update only offset/clip.
- Gradient during table motion uses prepared background, not 96 live bands.
- Freeze lifecycle balanced on every STOP/cancel/exception path. Snapshot generation swap only at rest.
- Guard merged span width at least 1 and skip under 8px visible width.
- Clip restore in all paths.
- Acceptance: no crash 50 consecutive horizontal drags each Hourly/Daily, frame p95 at most 33ms, max at most 50ms, zero lookup counters, final column exact.

## 5 and 6. Trend axis

Current `drawTrend()`:

- Labels only tMax/tMin left and 100/0 right.
- Domain is data min/max, expanded only when range under 4.
- Legend text can ellipsize: photo shows `Tempera... Precipita...`.

New domain algorithm:

1. Compute finite temp/wind min/max, ignore missing.
2. Pad each side by max(2 display degrees, 20% of range).
3. Round outward to a nice step: 2 degrees for range up to 12, 5 up to 30, 10 above.
4. Ensure at least 3 labels: bottom, midpoint, top. Midpoint is exact domain midpoint; if odd, use one decimal only if needed, otherwise choose even domain.
5. Precip labels always 100%, 50%, 0%.
6. Light horizontal gridlines at three label rows. Temp line gold, precip bars blue.
7. Legend shortened to `Temp` and `Precip %`; no ellipsis.
8. Missing precip is gap/N/A in data model, never fake zero bar. Missing temp breaks line.
9. Photo example: data 47 to 51, domain 45 to 53, labels 53/49/45. Line no longer touches top/bottom.

QA cases: flat line, range 1, photo range 4, range 20, negative temps, Celsius, wind metric, missing values, 3-hour blocks, partial horizon. Assert labels inside circle, no overlap, extrema strictly inside plot unless domain rounding makes equal only after padding proof.

## 7. Gradient banding

Current:

- Rest 96 horizontal rectangles over 454px, about 5px per band.
- Motion 48 bands, about 10px per band.
- RGB channels are integer interpolated. Adjacent bands can repeat or jump, especially blue/grey overcast gradient in photo.
- Garmin forum guidance found in research: compiler dithers PNG bitmaps; runtime `setColor` drawing does not dither. Source tier: Garmin developer forum, not official API guarantee: https://forums.garmin.com/developer/connect-iq/f/discussion/2537/how-do-i-custom-colors
- Connect IQ 4 graphics supports alpha fill/stroke and BufferedBitmap/graphics pool. Source: https://forums.garmin.com/developer/connect-iq/b/news-announcements/posts/a-whole-new-world-of-graphics-with-connect-iq-4

Options ranked:

| Rank | Option | Pros | Risks |
|---|---|---|---|
| 1 | Precompute one dithered gradient BufferedBitmap per scene/custom colors at rest, draw bitmap each frame | Smoothest, zero per-frame band cost, compiler/runtime dither controlled | Graphics-pool memory/purge must be measured on 970 |
| 2 | Ordered Bayer dither in narrow vertical strips, precomputed draw list | No full bitmap, breaks horizontal contours | More primitives if done live; must precompute/cache |
| 3 | 227 or 454 one-pixel rows with error diffusion precomputed colors | Simple, smoother than 96 | 454 rects/frame too costly unless cached bitmap |
| 4 | Reduce gradient contrast / choose colors with smoother channel steps | Cheap | Does not remove banding, restricts moods |
| 5 | Solid or two-stop very subtle gradient | Fastest, no bands | Loses dynamic mood depth |

Spec: prototype option 1 first, option 2 fallback. Dither pattern must be deterministic, no shimmer during drag, background fixed to screen. Free remains solid black. Custom colors regenerate only at rest after settings change. Measure memory, first-frame time, drag frame p95/max, purge/recreate behavior. Visual QA on device photo, not simulator only, because AMOLED quantization is device-specific.

## 8. UX principles and redesign

Primary sources checked:

- Apple watchOS HIG: quick glanceable single-screen interactions, critical information succinctly, simple gesture, shallow hierarchy, background color as supporting hierarchy. https://developer.apple.com/design/human-interface-guidelines/designing-for-watchos
- Apple WWDC watchOS design: narrow focus to relevant information at wrist raise, focused content at a glance, predictable navigation. https://developer.apple.com/videos/play/wwdc2023/10138/
- Nielsen Norman Group heuristics are summarized in secondary sources found; use only principles, not unverified quotes: visibility of status, recognition over recall, consistency, aesthetic/minimalist design. Secondary source: https://www.digitalforest.co.uk/blog/ux-ui-principles/

Design rules for Weather To Go:

1. One question per screen. Now: what is it like and should I go? Today/Tomorrow: when is best?
2. Hero first: condition icon plus temperature, or best window. No competing hero.
3. Three chunks maximum below hero.
4. Icons replace labels only when meaning is conventional: drop, high/low arrows, wind arrow. Keep text for smart lines and reasons.
5. Same icon, color, position semantics every screen. Blue always precip percent.
6. Remove repeated status: provider footer once, no legend lines, no No data/No earlier forecast unless it changes decision.
7. Larger type, fewer words. Minimum supporting text target 20px in mockup scale; no ellipsized legend.
8. Passed dayparts collapse or disappear; do not show Morning No data plus Afternoon Done plus Evening Best as equal rows.
9. Color supports hierarchy, never sole encoding. Precip has percent text; wind has arrow, direction, value, unit.
10. Precompute all screens; interaction only moves prepared content.

### Now redesign

Mockup `01-now.png`:

- Title Now small.
- Large condition icon left, 51° hero right.
- One line: Overcast · feels 49°.
- Decision pill: Dry ahead.
- Three icon metrics: drop 0%; high/low 53°/49°; wind arrow SE 6 mph.
- Smart card: Today Dry to 9PM; Tomorrow Rain AM · 38%.
- Remove Precip/High/Low/Wind/Feels like labels, remove duplicate footer from mockup because smart card occupies bottom; implementation may keep provider footer only if measured fit with dots, otherwise provider/age moves to glance/settings and stale/error still surfaces.
- Free version: same layout black background. Smart lines are core decision value; decide Free versus Pro gating separately, do not silently change entitlement.

Smart line rules:

- Today line uses `smartToday`: condition/transition/best dry or wet window, max about 24 chars.
- Tomorrow line uses `smartTomorrow`: condition plus wet/dry window and precip percent when material.
- If missing data: `Today N/A`, `Tomorrow N/A`, never fake dry.
- If rain all day: `Today Rain all day`, next dry time if known.
- Text measured fit, no overlap, inside circle.

### Today redesign

Mockup `02-today.png`:

- Best window hero 5-9PM, reason pill Driest.
- Three rows maximum: current/next dayparts only. Photo redesign uses Afternoon, Evening, Night.
- Each row: icon, daypart plus time, temp range, blue precip percent.
- Remove Best overall duplicate, Morning No data, Done, No earlier forecast.
- If best window already passed, hero becomes next best future window or `No dry time today`.
- Passed rows are omitted, not muted equal-weight rows.

### Tomorrow redesign

Mockup `03-tomorrow.png`:

- Best window hero 6AM-9PM, reason pill.
- Morning/Afternoon/Evening rows with icon, time, temp range, blue precip.
- Remove condition words CLEAR/M CLOUDY/OVERCAST; icon carries condition, temp/pop carry decision.
- Remove No earlier forecast.
- Places, if present, replaces lowest-value row or appears as one compact line only when Place 2 configured; no overlap.

## 9 and 10. Hourly and Daily

Hourly mockup `04-hourly.png`:

- Remove `Blue % · Wind mph` legend.
- Columns: time, icon, temp, blue precip percent, wind arrow plus direction/value, unit mph/km/h under value or beside arrow when fit.
- Wind row must be intuitive without legend: arrow glyph is direction indicator, unit always shown.
- Remove Drag sideways for more after first-use hint state; partial next column and scrollbar/dots indicate drag. If hint retained, show only first 3 opens.
- Merged six-hour precip span remains one blue cell; wind row still per hour.

Daily mockup `05-daily.png`:

- Remove `High · Low · Precip %` legend.
- Columns: day, icon, high, divider, low, blue precip percent.
- High/low order consistent with Now and native.
- Partial next column indicates horizontal drag.

## 12. Icon family

Asset sheet contains all 25 canonical conditions:

Clear, Mostly clear, Partly cloudy, Mostly cloudy, Overcast, Fog, Mist, Haze, Hazy air, Windy, Drizzle, Freezing drizzle, Rain, Rain showers, Freezing rain, Sleet, Snow, Snow showers, Hail, Thunderstorm, Thunderstorm hail, Precipitation, Squall, Tornado, N/A.

Style spec:

- Own style, not Garmin assets: rounded layered cloud, soft top highlight, flat modern shapes, consistent 84x64 bounding box at hero scale, 56x44 table scale.
- Sun gold `#FFC94D`, cloud white `#F5F8FC`, overcast cloud `#C9D3DC`, rain blue `#4FC3F7`, precip percent light blue `#7FD4FF`, deep precip bar `#0033CC`, thunder gold `#FFE14D`, fog `#E6ECEF`, background broken clouds top `#4A7498`, bottom `#84ACC8`, ink white `#FFFFFF`, navy `#0B3A5C`, time gold `#FFD54F`.
- Day/night variants: sun becomes moon for clear/mostly/partly/mostly cloudy; precip/thunder/snow icons unchanged except cloud shade.
- Fog/mist/haze/hazy air need distinct silhouettes in implementation: fog 3 long lines, mist 2 short offset lines, haze sun behind lines, hazy air amber/grey lines. Mockup sheet currently shows family direction; final implementation must differentiate these four and be re-shown.
- Freezing drizzle/rain/sleet/snow showers also need distinct drop/flake counts in final implementation.
- Icons precomputed as draw lists or bitmap resources; no per-frame path construction. Test at 28, 44, 64, 84px, Free black, Pro light/dark, custom icon color.

## Implementation plan after approval

1. Crash/button instrumentation and reproduction first. No visual redesign until horizontal crash mechanism is proven or bounded by counters.
2. Snapshot/precompute architecture: button O(1), horizontal coalescing, freeze balance, table draw lists.
3. Trend domain/labels and legend removal.
4. Gradient prototype A/B on device: current 96 bands, dithered bitmap, ordered dither fallback.
5. Icon family implementation and screenshot sheet.
6. Now/Today/Tomorrow/Hourly/Daily layout from mockups.
7. Simulator matrix all screens/moods/Free/Pro/custom/missing/stale/error/drag offsets; measured bbox no overlap/outside circle.
8. Device proof: button rapid press, horizontal drag 50 each, gradient photo, icon legibility, Trend labels, smart lines.
9. Documentation/store copy sync only after behavior verified; Description/What's New each at most 4000 chars.

## Decisions needed from Christopher

1. Approve redesign direction and mockups, or change Now smart-card/footer tradeoff.
2. Smart Today/Tomorrow lines on Now: Free and Pro, or Pro only?
3. Gradient prototype order: dithered bitmap first, ordered dither fallback.
4. Button settle 180ms versus keep 250ms after removing snapshot delay.
5. Icon style approval, especially fog/mist/haze and freezing variants differentiation.

## Verification performed for this design file

- Read current code paths for button, drag, table, trend, gradient, smart functions.
- Generated six 454x454 screen mockups and 25-icon sheet.
- Visually inspected sheets, fixed overlaps in Now metrics, Tomorrow pill, Today/Tomorrow row labels.
- Mockups are design targets, not simulator or device proof.
