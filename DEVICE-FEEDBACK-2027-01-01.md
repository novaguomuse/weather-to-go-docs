# Weather To Go device feedback diagnosis, 2027-01-01 11:18 PST

Status: approved target Jan 1, 2027 11:27 PST. Christopher approved this device-feedback plan, including simulator and test coverage so Implementation can verify itself. Decision ID: D-20270101-DEVICE-FEEDBACK. Implementation, simulator gate, complete unique app-page photos, Christopher upload approval, and Forerunner 970 device proof owed; not live. No code changed for this report. No upload approval implied.

## Scope and evidence state

- Device: Christopher Forerunner 970.
- Photos inspected:
  - `~/workspace/user/files/e5e3abb4-e241-4e96-bd98-5335d4647b0e_0_8yim.jpg`
  - `~/workspace/user/files/a0c431ff-e6e0-4792-aa17-e947f5528576_1_63sj.jpg`
  - `~/workspace/user/files/cdd7942f-e4bd-4abe-90c3-2ff0b2cf3d42_2_yds9.jpg`
  - `~/workspace/user/files/bb4a7417-9970-4ad1-87b7-bb4e70f9c0c3_3_po8n.jpg`
- Videos inspected with extracted frames/contact sheets:
  - Good native transitions: `~/workspace/user/media_library/video/17/1723f884959a1ebfb36ae903ada06e8720cba364adf07f6f0f76216fb2ca0fe7.mp4`, 4.866 s, 1280x720, 146 frames.
  - Weather To Go slow: `~/workspace/user/media_library/video/aa/aaababc40c7ac1ac53b8427b31017e2c5f841ce7750d45c40cd91369a8410092.mp4`, 16.643 s, 1280x720, 499 frames.
- Code inspected: `~/workspace/owm-weather-970`, committed HEAD `e10ea94` Weather To Go 1.0.10 plus large uncommitted implementation diff present during inspection.
- Installed build on Christopher watch was not independently version-verified in this diagnosis. Therefore device symptoms are verified from photos/video/Christopher report; exact installed-code attribution is unverified where noted.
- fr970 SDK device files verified: 454x454 round AMOLED, Connect IQ 6.0.3, glance memory 65,536 B, background memory 65,536 B, launcher icon 65x65, alpha blending true, glance icon area 65x65, glance content area 299x130, live glance updates true.

## Executive root causes

| # | Symptom | Verified root cause / strongest evidence | Unverified remainder |
|---:|---|---|---|
| 1 | Black square glance/widget-list icon | Launcher and glance PNGs are opaque RGB with black corners and zero transparent pixels. System list icon is manifest `launcherIcon`. | Whether installed icon cache/build exactly matches inspected assets. |
| 2 | Glance icon only, no data | `GlanceIcon` bitmap has no `scope="glance"`, so Garmin defaults it to foreground scope. `GlanceView` loads/draws that bitmap before reading/drawing weather. Real glance mode can therefore fail before data text. Seed foreground screenshots mask this. | Exact fr970 failure mode: catchable exception, glance termination, or cached blank/icon frame. Cache/provider state on watch also unverified. |
| 3 | DOWN lag | DOWN does no fetch/view creation/animation. It only changes page index and redraws one view. Uncommitted Pro gradient draws about 8,626 `fillRectangle` calls per 454x454 frame, 19x HEAD row count, before storage reads/text/icons. Repeated storage/config/page-list/timezone/text measurement adds cost. | Exact device frame milliseconds until instrumented on 970. |
| 4 | Hourly starts 5PM at 11AM, footer 17h stale | Footer age comes from conflated `fts`, not Hourly dataset timestamp. Hourly table never prunes/anchors past entries and preserves scroll offset. Background OWM never refreshes Hourly/Daily. Error hidden when old table exists. | Exact reason no successful fetch for 17h: key, network/phone, cap, location, scheduling, alert preemption, or installed build. Stored `hr[0]`, `meta`, `hourPx`, `err` needed. |
| 5 | Hourly/Daily drag does not work | Every drag CONTINUE triggers full expensive redraw. Drag state also lacks axis lock, uses single-interval velocity, time-based swipe suppression, recomputes config/storage per event. | Whether device delivered drag events that were dropped/late, versus swipe/flick only, versus installed build lacking current drag code. Needs event log/device proof. |
| 6 | Air arcs/text too small vs native | Current arc radius 158, outer edge 63.5 px from bezel, span 58 degrees, pen 6/11. Native photo arcs are near edge, thicker, longer; text larger. | Native exact pixel measurements from photo are not claimed; proposed layout needs simulator glyph measurement and device photo. |
| 7 | Transitions poor vs native | Current app is one view, page index jump, no transition API, no finger-following page movement. Native video shows immediate continuous movement. Garmin provides slide transitions and ViewLoop, plus custom animation APIs, but glance transition is system-owned. | Which transition design Christopher approves and device timing after render optimization. |

## 1. Black square icon, transparent requested

### Verified

- `manifest.xml:3`: widget, `launcherIcon="@Drawables.LauncherIcon"`, min API 4.2.0, sole product fr970.
- `resources/drawables/drawables.xml:2-3`:
  - `LauncherIcon` from `launcher_icon.png`, no scope.
  - `GlanceIcon` from `glance_icon.png`, `dithering="none"`, no scope.
- Asset inspection with PIL:
  - `launcher_icon.png`: 65x65 RGB, no alpha channel, converted alpha 255 everywhere, 0 transparent pixels, corners opaque black, 74.9% pure black.
  - `glance_icon.png`: 56x56 RGB, no alpha channel, converted alpha 255 everywhere, 0 transparent pixels, corners opaque black, 57.7% pure black.
- Therefore black square is baked into assets. It is not caused by glance background drawing alone.
- fr970 simulator geometry separates system icon area 65x65 from glance content area 299x130. Photo 1 left icon is system launcher icon; right area is `GlanceView` content.
- Current `GlanceView` also draws a second icon inside content (`source/Views.mc:256-260`, `281-293`) and starts text at x=64. Fixing scope without layout change can produce two icons in real glance list.
- Garmin manifest guidance: launcher icon bitmap is auto-sized; do not reuse launcher icon resource inside app, use duplicate resource for in-app use.
  - https://developer.garmin.com/connect-iq/articles/core-topics/Manifest_and_Permissions.html
- Garmin store brand guidance says store app icon should not use black or transparent background and should use simple solid background. That is store asset guidance, not proof on-device launcher icon must be opaque.
  - https://developer.garmin.com/brand-guidelines/connect-iq

### Exact fix plan

1. Regenerate on-device `launcher_icon.png` as 65x65 RGBA, transparent background, preserve cloud/sun/arc glyph and antialiasing.
2. If in-content icon remains, regenerate `glance_icon.png` as RGBA transparent background. Preferred design below removes duplicate in-content icon.
3. Keep store 500x500 icon separate; do not make store icon transparent unless Christopher explicitly changes store design.
4. Acceptance asset test: RGBA, corners alpha 0, substantial alpha-0 background, glyph bbox inside canvas, no opaque black rectangle.
5. Real fr970 glance-list screenshot/photo required. Seed foreground screenshot is not proof.

### Approval decision

- Approve transparent glyph only for on-device launcher/glance icon, while store icon remains separate solid-background asset? Recommended yes.
- Approve removing duplicate in-content glance icon so system icon is sole icon and weather text gets full 299 px content width? Recommended yes.

## 2. No glance data, only icon

### Verified code path

- `source/App.mc:33-36`: `getGlanceView()` returns `GlanceView`.
- `source/App.mc:15-19`: glance start migrates/schedules background; does not fetch weather.
- `source/Views.mc:241-290`: `GlanceView` loads `Rez.Drawables.GlanceIcon`, fills black, draws icon, then reads Storage `cur`.
- `resources/drawables/drawables.xml:3`: `GlanceIcon` has no `scope`.
- Garmin Resources docs: bitmap `scope` valid values `background`, `glance`, `foreground`; unspecified defaults foreground; foreground resources only available foreground; glance resources available glance and foreground.
  - https://developer.garmin.com/connect-iq/core-topics/resources
- Therefore inspected code has verified resource-scope mismatch. Icon load occurs before weather read/draw, so failure can suppress all data/error text.
- `source/Views.mc:262-277`: exception fallback should draw “Weather To Go / Open app to refresh”, but photo shows icon only. Exact runtime behavior is unverified: exception may not be catchable in that path, glance may terminate, or system may show cached frame/icon.
- Seed glance screenshots are drawn from foreground `WeatherView.onUpdate()` (`source/Views.mc:486-489`), where foreground-scoped bitmap is available. They cannot prove real glance mode.
- Existing tests do not load `GlanceIcon` in glance scope or render real system glance list. `source/Tests.mc:1245-1246` only checks width arithmetic; `1615-1619` checks field defaults.

### Verified cache/background contributors

- Glance data comes only from Storage `cur`, then `hr`, `dy`, `air` (`source/Views.mc:290-326`). Missing/short `cur` should show loading/error if drawing reaches that code.
- No immediate bootstrap wake when `cur` missing. Background delay is configured 15/30/45/60 min (`source/Wx.mc:2042-2047`, `source/App.mc:53-84`).
- Migration/cache mismatch can delete last-good data before replacement succeeds:
  - `source/Wx.mc:2238-2244`, `393-397`: migration/invalidate deletes `cur/hr/dy/air/fts/meta`.
  - `source/OwmService.mc:72-75`: provider/location mismatch invalidates before fetch.
- Background fetch allowed only OpenWeatherMap and Open-Meteo (`source/Wx.mc:2226-2229`). MET Norway, NWS, Pirate Weather background run finishes without fetch and without explanatory stored error (`source/OwmService.mc:76-80`).
- Existing install saved provider on Christopher watch unverified. Fresh-install default change does not prove saved provider changed.
- Garmin Glances docs: glance memory limited, `:glance` annotation selects glance code, storage/web requests supported, quick load and background CPU recommended, live update rate under 1 Hz recommended.
  - https://developer.garmin.com/connect-iq/articles/core-topics/Glances.html

### Exact fix plan

1. Add `scope="glance"` to `GlanceIcon` if bitmap remains.
2. Make icon failure non-fatal: read/format/draw weather independently; wrap only icon load/draw in separate try/catch, or remove in-content icon entirely.
3. Preferred layout: system launcher icon sole icon; glance text x=8, width `w-16` inside 299x130 content. No duplicate icon.
4. Empty/stale cache bootstrap: schedule earliest allowed temporal wake, normally now + 300 s, when no usable `cur`; do not wait configured interval. Bypass stale `nextBg` guard when no usable cache or verify actual registered wake.
5. Preserve last-good cache until replacement succeeds. Quarantine by provider/location metadata and label stale; do not delete before success unless Christopher approves deletion behavior.
6. Providers that cannot background-fetch must show explicit “Open app to refresh” state. No silent provider switch.
7. Remove duplicate glance string definitions noted at `resources/strings/strings.xml:126-131` if still present at implementation time.

### Tests/device proof

- Static resource-scope test.
- Real fr970 simulator glance list, not seed foreground: system icon plus content together.
- Seeded valid cache: feels-like, condition, high/low, precip visible, no overlap/clipping, no duplicate icon.
- Empty cache: labeled loading/open-app/error, never blank/icon only.
- Icon-failure test build: weather/error text still renders.
- Provider matrix: Open-Meteo/OWM background refresh; MET/NWS/Pirate explicit open-app state or approved background route, cache preserved.
- Upgrade test: old provider/cache/missing meta retains labeled stale data or explicit refresh state.
- Device photo on Christopher 970 after install and after background wake.

## 3. DOWN lag and request triggers

### Verified: navigation does not fetch

- `source/Views.mc:1628-1631`: DOWN maps to `movePage(1)`.
- `source/Views.mc:1652-1656`: `movePage` changes page index and calls `WatchUi.requestUpdate()` only.
- One `WeatherView` plus delegate from `source/App.mc:22-30`; no `pushView`/`switchToView`/`popView`, no page view creation, no release animation.
- Swipe/drag/column movement also only mutate view state and request update (`source/Views.mc:1514-1675`).
- Glance render is storage-only (`source/Views.mc:281-358`).

Conclusion: requests on every screen are not caused by DOWN/page navigation in inspected code. If network activity appears during navigation, it is app-open/settings/ENTER/background chain already in flight, or installed build differs.

### Verified render root cause

- Uncommitted `Scene.gradient` (`source/Views.mc:19-38`) loops every row and every 24 px horizontal segment.
- At 454x454: `454 * ceil(454/24) = 8,626` `fillRectangle` calls per frame, plus float math and `setColor` per segment.
- HEAD gradient was one rect per row: 454 rects. Worktree is 19x rect count.
- Pro dynamic reaches gradient through `source/Views.mc:47-73`, `473-478`. Custom/preset also reaches it. All-black preset can still draw 8,626 identical black rects.
- Free black/dynamic-off solid fill is one rect (`source/Views.mc:479-485`), so Free should be much cheaper. Device photo/footer indicates Pro state, so gradient path is relevant.
- Secondary per-frame costs verified:
  - Storage reads/deserialization: `cur` in onUpdate and table, `hr/dy` in table, `fts` footer, `meta` source/time labels.
  - `tier()`, `config()`, `pageList()`, `currentPageId()` recomputed in onUpdate, footer, dots, delegate events.
  - `Scene.fitText` repeated `getTextWidthInPixels`, substring ellipsis fallback (`source/Views.mc:82-105`); table about 25 measured/drawn strings.
  - Timezone conversion per column via `Wx.localInfo`, allocating `Position.Location` and calling `Gregorian.localMoment` (`source/Wx.mc:399-420`).
  - Hourly merged precip scan over all entries every frame (`source/Views.mc:861-882`), up to 168 entries.
  - Procedural icons repeated per column/drag frame (`source/Views.mc:141-238`).
- Fetch callback parsing can compound lag if refresh in flight, but parse is not in DOWN path.

### Verified request-trigger defects

| Trigger | Current behavior | Defect |
|---|---|---|
| App open | Fetch if `fts` missing/age >= refresh interval (`source/App.mc:85-95`) | Fresh `fts` suppresses fetch even if Hourly/Daily old. Failed `fts` retries full chain every open, no attempt backoff. |
| Settings change while open | Unconditional force refresh (`source/App.mc:40-48`) | Cosmetic color/footer/columns changes fetch. No fetch-affecting diff. |
| Settings change while closed | Schedules background only | Acceptable if wake registration verified. |
| ENTER | Manual force except Today/Tomorrow cycle | Acceptable manual trigger. |
| Background temporal | Delay from scheduling/completion, no `fts` age check | Can fetch less than interval after foreground success; not aligned to last attempt/success. |
| In-flight collision | Start bumps generation and queues rerun | Settings during fetch can waste requests then rerun full chain. |
| Place 2 | No timestamp gate found | Can queue every foreground chain. |
| Alert wake | Alert due can return before fetch | Failed wake marking can repeatedly preempt fetch; occurrence unverified. |
| Scheduling guard | Stored future `nextBg` can suppress re-register | Lost/consumed temporal registration can strand wake; occurrence unverified. |

OWM chain counts inspected: foreground tasks `[1,4,5,2]`; One Call roughly 2-12 HTTP depending hourly pages/daily/air/place2; free/fallback roughly 2-5; background 1-3 and never Hourly/Daily. Exact count depends settings/cache/provider.

### Performance budget

- DOWN/UP key to completed `onUpdate`: p95 <=100 ms on fr970 device. Simulator reported separately, not device proof.
- Drag CONTINUE frame: p95 <=33 ms, max <=50 ms. Final STOP frame <=100 ms.
- Gradient: <=454 fill rects at 454 height; solid/black exactly 1 rect; zero per-segment float math in steady state.
- Per frame: <=1 storage snapshot load, <=1 page-list/config computation, <=1 timezone setup, <=30 text measurements, no full 168-entry scan for visible table.
- No parse work in render path. Fetch parse time measured separately; snapshot swap only after store completes.
- Memory: report foreground/glance/background headroom before/after. Less memory preferred; no full-screen bitmap cache unless measured benefit and purge handling proven.

### Request invariant

- Navigation, glance render, drag, render: 0 HTTP.
- Automatic main/current attempt: at most once per configured `refreshMin` per provider+location, measured from last attempt, shared foreground/background.
- Separate endpoints hourly/daily/air/place2/full tail: at most once per 60 min each, provider stricter rule wins.
- Cosmetic settings change: 0 HTTP.
- Fetch-affecting settings change: at most 1 coalesced chain. Provider/key/location may bypass interval once.
- ENTER: 1 manual chain, resets attempt clock.
- In-flight collision: coalesce; no full rerun unless provider/key/location changed during flight.
- Alert wake: 0 HTTP by itself; does not consume/reset fetch clock; due fetch still runs same wake or immediate scheduled wake.
- Exactly one selected provider requested; MET+DWD sole paired exception. No silent substitute.
- Internal cap 500 requests/provider/day remains.

### Exact fix plan

1. Revert gradient segmentation to max one rect/row. Solid shortcut top=bottom. Precompute/cache integer row colors per scene/custom/size.
2. Cache immutable render snapshot: `cur/hr/dy/air/meta`, page list, tier/config/custom/scene/footer inputs. Invalidate only settings/data-version/fetch completion/background data.
3. Compute timezone offset/labels once per snapshot/frame. Precompute visible labels on snapshot/offset change.
4. Coalesce drag CONTINUE to latest offset at frame budget; always render final STOP.
5. Split timestamps and attempt state as section 4.
6. Settings diff and attempt throttle/backoff as invariant.
7. Instrument test build with frame timings and request counters; remove or debug-gate instrumentation for release if memory cost matters.

## 4. Hourly 5PM at 11AM, footer OWM PRO 17h stale

### Verified from photo/code

- Photo 2 shows Hourly 5PM, 6PM, 7PM, 8PM at about 11AM, footer `OWM PRO · 17h st...`.
- Footer age derives from `fts` (`source/Views.mc:516-535`, `source/Wx.mc:453-455`). `17h stale` means `fts` age 17:00-17:59 and older than configured interval, assuming watch clock correct.
- `fts` is conflated:
  - Current success sets `fts`.
  - Hourly store sets `fts`.
  - Provider-main store sets `fts`/`tts` together.
  - Footer therefore does not prove Hourly dataset age.
- Background OWM tasks never include Hourly task 4 or Daily task 5 (`source/Wx.mc:2051-2060`). Background current success can make `fts` fresh while `hr` ages; then app open suppresses Hourly fetch. This is verified stale-Hourly mechanism.
- In observed case `fts` itself old, so no current/hourly/provider-main success stored for 17h in inspected model.
- Hourly table does not prune past entries or anchor first column to current hour. It starts at preserved `hourPx / colW` (`source/Views.mc:772-780`). Scroll offset persists for view life and new data does not reset it.
- Error hidden when old table data exists (`source/Views.mc:759-765`); footer stale but no error code/detail.
- `tts` conflation can block daily fetch after background today task even if `dy` old.

### Unverified exact 5PM cause

Code-consistent possibilities, not ranked as fact:

1. Preserved scroll offset about 23 hourly columns from old first entry.
2. `hr[0]` really 5PM today from store path not updating `fts`; current inspected writes do update `fts`, so this is not supported by inspected code.
3. Timezone label shift through stored `meta`/location handling. `storeMeta` written at fetch start before success with sentinel offset (`source/OwmService.mc:70-72`, `109-115`); occurrence unverified.
4. Installed build differs from inspected uncommitted code.

Required evidence to close: stored `hr[0].dt`, `hrTs` if added, `fts`, `meta`, `hourPx`, `err`, provider/key state without exposing key, phone connection state, last attempt/trigger/request count.

### Exact fix plan

1. Split timestamps: `curTs`, `hrTs`, `dyTs`, `airTs`, `lastAttemptTs`, `lastTrigger`, `lastError`.
2. Footer dataset-specific: Hourly uses `hrTs`, Daily `dyTs`, Now `curTs`. Stale if dataset age exceeds gate or first valid entry ended.
3. Anchor Hourly on entry/new data: first column first entry with `validEnd > now`. Daily first column current local day. Preserve user scroll only within same data version after anchor.
4. Reset scroll offset when data version changes.
5. Background tasks include Hourly/Daily when due, subject separate-endpoint 60 min gate.
6. Foreground open fetches any due dataset even if current fresh.
7. Surface stale diagnostics: e.g. `OWM PRO · hr 17h stale · E08`. Store last attempt trigger/count/error detail.
8. Attempt throttle/backoff shared foreground/background. Bad key/no key/cap waits settings change/manual ENTER or longer approved backoff.
9. Alert wake cannot starve due fetch. Scheduling guard must verify/repair temporal registration.

### Tests/device proof

- Now 11AM, `hr` starts previous 6PM: first visible 11AM.
- Fresh current + stale hourly on open fetches hourly only/due datasets.
- Background due hourly/daily included; separate endpoints <=1/hour.
- Cosmetic settings zero fetch; provider/key one coalesced chain.
- Failure attempt throttle; alert+fetch both run.
- Footer Hourly age uses `hrTs`, not `curTs`.
- Device: set/seed stale cache, open Hourly, verify anchor/footer/error; background wake updates Hourly; photo proof.

## 5. Hourly/Daily drag does not work

### Verified

- `WeatherDelegate extends BehaviorDelegate` (`source/Views.mc:1497`).
- `onDrag` only Hourly page 1 and Daily page 2 (`source/Views.mc:1536-1611`), START/CONTINUE/STOP, horizontal offset, velocity, snap, vertical page change.
- Every horizontal CONTINUE sets offset and full `requestUpdate` (`source/Views.mc:1558-1576`). With Pro gradient, each frame starts with 8,626 rects before table.
- Delegate recomputes page/config and reads full `hr/dy` storage during events.
- No axis lock: diagonal start can show no movement then jump, or vertical page change on STOP.
- Velocity single-interval unsmoothed, clamp 3000 px/s; snap projection can jump about 8 columns. Slow STOP >120 ms after CONTINUE discards momentum and can snap back.
- Swipe suppression only 400 ms after handled drag; late swipe can double-move columns.
- `colW` set during draw and reused by delegate; fragile if settings/layout changes before redraw.
- Tests cover pure clamp/drag/snap math only, not delegate event sequence/render count/frame time.

### Unverified

- Whether fr970 delivered `onDrag` events late/dropped, delivered swipe/flick instead, touch setting affected delivery, list size/cols clamped offset to zero, or installed build lacked inspected drag code.
- Simulator drag success would not prove device touch delivery.

### Exact fix plan

1. Render budget first: gradient/snapshot/timezone/text optimizations section 3.
2. Axis lock after 10 px movement; horizontal lock prevents vertical page change for that gesture, vertical lock prevents column drag.
3. Smoothed velocity; momentum projection clamp <=2 columns; STOP coordinates final.
4. Swipe suppression keyed to drag session/gesture identity, not only 400 ms wall time.
5. Cache list size/cols/colW in render snapshot; delegate does not read storage/recompute config per CONTINUE.
6. Coalesce CONTINUE renders; final STOP always renders exact snapped state.
7. Debug/test instrumentation: log drag type, coordinates, axis lock, offset, frame ms, swipe suppression. Remove/debug-gate release.
8. Keep drag instruction only if drag actually works on device; otherwise remove misleading hint until fixed.

### Tests/device proof

- Delegate sequence tests: diagonal axis lock, slow STOP, fast flick clamp, late swipe no double-move, STOP final coordinate.
- Simulator synthetic drag frame timing with Pro dynamic + 168 hourly entries.
- Device video/photo: Hourly drag left/right, Daily drag left/right, diagonal drag, vertical page swipe, DOWN/UP. Christopher device result wins over simulator.

## 6. Air screen vs native

### Verified current layout

- Current `sideBar` (`source/Views.mc:994-1038`): center 227,227, radius 158, pen 11 selected / 6 unselected, outer edge 163.5, 63.5 px from bezel, span 58 degrees, arc length about 160 px.
- Marker r7 at radius 158; marker angle range overshoots segment span by 2 degrees each end.
- Current `drawAir` (`source/Views.mc:1039-1095`): AQI word y58 MEDIUM/SMALL, sublabel y112 XTINY, Dew/UV labels y158 XTINY, values y190 MEDIUM/SMALL, descriptors y252 XTINY, Humidity label y294 XTINY, value y322 TINY/XTINY.
- Native photo 4: arcs near display edge, thicker/longer, larger numbers/text. Weather To Go photo 3 arcs inset/thin/short, text smaller.
- Bugs found:
  - N/A arc still thickens bottom segment because frac -1 clamps to 0.
  - Dew missing shows value N/A but descriptor can still show Dry.
  - AQI scale label helper exists but unused in `drawAir`; number ambiguous across OWM/US/European/Norway scales.
  - UV truncates decimal: 5.9 displays 5.
  - Long AQI words can ellipsize at current max width.
- Free black / Pro dynamic already separated by `Wx.bgScene` and onUpdate solid vs gradient. Arc colors fixed both tiers.

### Proposed exact layout, 454x454 center 227,227 radius 227

Arcs:

- Center 227,227; radius 208; pen 18 selected / 12 unselected.
- Outer edge 217, 10 px from display edge; inner edge 199.
- Span 84 degrees; arc length about 305 px.
- Right segments bottom to top, 16 degrees each, 1 degree gaps: `-42..-26`, `-25..-9`, `-8..8`, `9..25`, `26..42`.
- Left mirrored: `206..222`, `189..205`, `172..188`, `155..171`, `138..154`.
- Marker r9 white, outline pen2, radius 208. Right angle `-42 + p*84/100`; left `222 - p*84/100`.
- N/A: no selected segment, all pen12, no marker.
- Keep existing color order unless Christopher changes: left dew green/yellow/orange/orange-red/red; right UV green/yellow/orange/red/purple.

Text target boxes, y is drawText top:

| Row | y | Font fallback | maxW | Target box |
|---|---:|---|---:|---|
| Title Air Quality | 14 | TINY to XTINY | 140 | x157 y14 w140 h36 |
| AQI word / N/A | 50 | LARGE to MEDIUM to SMALL to TINY | 252 | x101 y50 w252 h62 |
| Scale + number, e.g. US AQI 42 / AQI N/A | 112 | TINY to XTINY | 210 | x122 y112 w210 h36 |
| Dew Point / UV Index labels, centers x152/302 | 150 | TINY to XTINY | 132 | x86/236 y150 w132 h36 |
| Dew value / UV value / N/A | 186 | LARGE to MEDIUM | 124 | x90/240 y186 w124 h62 |
| Dew word / UV word / N/A | 248 | TINY to XTINY | 132 | x86/236 y248 w132 h36 |
| Humidity 82% / Humidity N/A one line | 300 | MEDIUM to SMALL to TINY | 240 | x107 y300 w240 h54 |

- Divider x227 y150-284.
- Footer y374 and dots y414 unchanged.
- Proposed boxes pairwise no overlap by target-box arithmetic; text-box corner radius <=224.1 <227. Arc checked by radius outer 217 <227.
- This is proposal, not proof. Simulator must measure actual glyph boxes with `Dc.getTextDimensions` / text width and font height at default and max font scale.
- Worst strings: Extremely Poor, Very Unhealthy, Comfortable, Oppressive, European AQI 100, Humidity 100%, N/A each fallback.
- If strict line-box no-overlap required rather than measured glyph-box, stack may not fit with footer+dots. Approval needed if footer must drop on Air. Recommended keep footer/dots and prove measured glyph boxes no overlap/inside circle.

### Air correctness fixes

- AQI always label scale: OWM AQI 1-5, US AQI, European AQI, Norway AQI as applicable. Missing AQI/scale = N/A, no fake Good.
- Dew missing: value N/A, descriptor N/A, no arc selection/marker.
- UV missing: value N/A, descriptor N/A, no arc selection/marker. Present UV show one decimal if source precision supports it; do not truncate silently.
- Humidity missing: Humidity N/A.
- Free solid black; Pro dynamic/custom background; text/arc contrast verified every mood/custom preset, snow/light included.

### Tests/device proof

- Simulator Air Free black, Pro dynamic, All black, snow/light, custom dark/light.
- AQI scales and long words; dew/UV/humidity N/A; UV decimal.
- Measured boxes inside circle, pairwise no overlap, arcs inside circle, marker extremes clear footer/text.
- Device photo beside native Air photo, same watch, before upload approval.

## 7. Transitions: good native video vs slow Weather To Go

### Verified video behavior

- Good video: native screens move immediately with finger; partial next screen visible during swipe; continuous page-following transition.
- Slow video: Now/Today/Tomorrow remain static through repeated swipes/button attempts, then jump; no continuous page-following transition. Sampled frames still showed stale footer/provider agreement text on Tomorrow.
- Frame-difference sampling at 10 fps showed good video frequent large changes across 0.2-4.4 s; slow video long static stretches with jumps around 3.4, 7.3, 10.9, 12.4-14.0 s. This supports visual diagnosis; it does not measure input latency exactly because finger contact timing is not instrumented.

### Verified current code

- One base `WeatherView`; page changes internal index + `requestUpdate`.
- No `switchToView`, `pushView`, `popView`, `ViewLoop`, `WatchUi.animate`, release timer animation.
- Therefore no system slide transition and no finger-following page transition can occur in inspected code.
- Expensive redraw makes jump feel slower and can drop/coalesce input feedback.

### Garmin official APIs

- WatchUi `SlideType`: `SLIDE_IMMEDIATE`, `SLIDE_LEFT`, `SLIDE_RIGHT`, `SLIDE_DOWN`, `SLIDE_UP`, `SLIDE_BLINK`. No duration/easing parameters; timing system-controlled.
- `pushView(view, delegate, transition)`, `popView(transition)`, `switchToView(view, delegate, transition)` pop current + push new.
- `WatchUi.animate(object, property, type, start, stop, period, callback)` animates numeric property; onUpdate invoked at increased rate; LINEAR/EASE_IN/EASE_OUT/EASE_IN_OUT.
  - https://developer.garmin.com/connect-iq/api-docs/Toybox/WatchUi.html
- `ViewLoop.changeView(DIRECTION_NEXT/PREVIOUS)` transitions and shows page indicator.
  - https://developer.garmin.com/connect-iq/api-docs/Toybox/WatchUi/ViewLoop.html
- Widget base view in carousel does not receive up/down key/swipe; pushed views unrestricted. Glance-launched base view restrictions do not apply.
  - https://developer.garmin.com/connect-iq/articles/connect-iq-basics/App_Types.html
- Glance: restricted dc, one view, no input, no Layer APIs, reduced memory. No app-customizable glance transition; glance to full widget launch transition system-owned.
  - https://developer.garmin.com/connect-iq/articles/core-topics/Glances.html
  - https://developer.garmin.com/connect-iq/api-docs/Toybox/WatchUi/GlanceView.html
- Timer repeating default minimum 50 ms, missed executions skipped.
  - https://developer.garmin.com/connect-iq/api-docs/Toybox/Timer/Timer.html

### Options

| Option | Gain | Cost/risk | Recommendation |
|---|---|---|---|
| A. Native per-page views with `switchToView` SLIDE_UP/DOWN, or ViewLoop | System animation, closest native feel, near-zero custom frame cost | Refactor page state/drag/dots/footer per view; base-view input caveat; drag tables inside page still custom | Preferred if refactor acceptable after render fix |
| B. Custom offset animation with `WatchUi.animate` about 250 ms EASE_OUT | Keeps one view/state model; can draw outgoing+incoming offset | Two pages per frame; current gradient makes jank certain risk; needs cached/solid background and frame proof | Only with cached/solid background and device frame budget |
| C. Keep instant jump, optimize render only | Lowest risk/memory | Does not match native finger-following/slide feel | Fallback if Christopher prioritizes reliability over transition |
| D. BufferedBitmap page/background cache | Fast custom transition/drag | 454x454x2 B = 412,232 B per bitmap from graphics pool; two pages 824,464 B; pool purge/re-render handling | Do not adopt without memory/perf proof |

### Exact transition plan

1. Fix render budget first. Transition on current gradient is not acceptable.
2. Prototype native slide/ViewLoop in simulator: DOWN/UP, swipe up/down, Hourly/Daily horizontal drag not conflicting, dots/footer correct, Unlock/Alerts order preserved.
3. Measure memory headroom and frame/input latency simulator, then device.
4. If native slide refactor breaks drag/state or base-view input, prototype custom offset only with solid/cached background during transition and <=33 ms p95 frame.
5. Glance transition: no custom animation promise. Fix glance content/icon only; system owns launch animation.

### Approval decision

- Approve native slide/ViewLoop refactor as target, custom animation only fallback? Recommended yes.
- If custom animation chosen, approve solid/cached background during transition if needed for frame budget? Decision needed before implementation.

## Consolidated implementation order

1. P0 glance/icon: transparent launcher asset, glance scope or remove in-content icon, non-fatal icon, bootstrap/cache preservation, real glance proof.
2. P0 render: gradient rect cap, snapshot cache, timezone/text/storage reductions, frame instrumentation.
3. P0 fetch/data: split timestamps, anchor Hourly/Daily, background Hourly/Daily due, settings diff, attempt throttle, diagnostics.
4. P0 drag: axis lock, velocity/snap/swipe session, cached list metrics, device event proof.
5. P1 Air: larger arcs/text layout, AQI scale, N/A correctness, UV decimal, measured boxes.
6. P1 transitions: native slide/ViewLoop prototype after render budget; custom only fallback.
7. Full simulator gate, unique app-page photo set, Christopher approval before upload, device proof after install.

## Required test matrix

- Assets: icon alpha/dimensions/corners/glyph bbox; store asset unchanged unless approved.
- Glance: real glance list seeded/empty/error/icon-failure/provider matrix/upgrade/background wake.
- Render counts: gradient <=454, black=1, page list once/frame, storage snapshot once/frame, timezone setup once/frame.
- Timing: simulator 100 DOWN frames Pro dynamic Hourly 168 entries; synthetic drag CONTINUE; device p95 budgets.
- Fetch plan: navigation zero HTTP; cosmetic settings zero; fetch-affecting one chain; failure throttle; fresh current/stale hourly; background due datasets; alert+fetch; in-flight coalesce; single-provider host assertions; cap.
- Anchor/footer: 11AM anchor, data-version scroll reset, dataset footer age/error.
- Drag: axis lock, slow/fast STOP, late swipe, diagonal, vertical page, Hourly/Daily device video.
- Air: scales/long words/N/A/decimal/moods/measured boxes/arc extremes.
- Transitions: DOWN/UP/swipe/drag conflict/dots/footer/page order/memory/device latency.
- Regression: Free/Pro/trial/paid, provider matrix, settings save/reopen, Unlock/Alerts order, no government alerts, no Provider Consensus, WeatherAPI absent Weather To Go.

## Device proof required before claiming fixed

1. Glance list photo: transparent icon, weather data visible, no duplicate icon.
2. Open widget from glance; DOWN through all pages Free and Pro; no visible lag/jump delay.
3. Hourly at current time anchored correctly; footer dataset age/error correct.
4. Hourly and Daily drag sideways both directions; diagonal and vertical gestures do not misfire.
5. Air photo beside native Air; arcs/text size, no overlap/outside circle.
6. Transition video DOWN/UP/swipe; compare native good video.
7. Settings cosmetic change request count unchanged; provider/key change one chain; background wake updates due datasets.
8. All app-page photos shown to Christopher before upload approval, accurate simulator/watch, unique Hero/Cover/Preview 01 Free/02 Pro/03 Moods.

## Approval decisions for Christopher

1. Transparent on-device launcher/glance glyph; store icon separate solid background. Recommended approve.
2. Remove duplicate in-content glance icon; system icon sole icon; full-width glance text. Recommended approve.
3. Preserve last-good stale cache until replacement succeeds, labeled stale, instead of deleting on provider/location mismatch. Recommended approve.
4. Request invariant and performance budget above as hard gates. Recommended approve.
5. Air layout target radius 208/pen 18/12/span 84 degrees and larger text table, footer/dots retained subject measured glyph proof. Recommended approve prototype.
6. Native slide/ViewLoop transition target; custom animation fallback only with cached/solid background. Recommended approve.
7. No upload until simulator gate, complete unique app-page photos, Christopher approval, then device proof. Required existing rule.

## Unverified list

- Installed Weather To Go version/build on watch in photos/video.
- Saved provider, key validity, phone connection, cache `cur/hr/meta/err/nextBg/hourPx` on watch.
- Exact fr970 runtime failure when foreground-scoped bitmap loaded in glance mode.
- Exact device frame milliseconds and drag event delivery.
- Exact 17h fetch failure cause.
- Native Air exact pixel dimensions; proposal matched photo description and current code geometry.
- Transition refactor memory/latency until prototype measured.
