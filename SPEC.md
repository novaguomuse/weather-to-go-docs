# Weather To Go spec

Status: approved target Jan 1, 2027, with truth states in `DECISIONS.md`. Candidate 1.0.11, commit 118baa7: Implementation reports tests 55/55, settings 38/38, simulator 36 states; Jan 1 Gaps and device-feedback implemented in simulator. Christopher approved beta upload Jan 1, 2027 12:19 PST; uploaded to existing beta, Pending, public listing propagation pending and still shows 1.0.11. Forerunner 970 device proof owed. Corrected hero provider copy: Weather providers: No key: Open-Meteo (default), MET + DWD, NWS. Your key: OpenWeatherMap, Pirate. Asset: ~/workspace/your_files/owm-weather-970/listing-v111/hero-1440x720-v111-corrected.jpg.

## Product

- Name: Weather To Go, three words. First device: Garmin Forerunner 970. Connect IQ widget and glance.
- Simple first, dense opt-in only. Customization is Pro. Provider choice, refresh, and basic weather are free.
- Free background always black. Pro/trial dynamic backgrounds, presets including All black, custom hex advanced.
- Blue always precipitation chance percent. Amount labeled separately, never blue chance.
- Missing/incomplete field: N/A. Feels-like fallback to temperature is only explicit exception.
- Provider latest data requested now is not stale. Stale only overdue app cache.

## Screens

Free: Glance, Now, Hourly or 3-Hour, Daily, Trend, Air/UV, Alerts, Unlock Pro.
Trial Pro: Glance, Now, Today, Tomorrow, Hourly or 3-Hour, Daily, Trend, Air/UV, Custom, Alerts, Unlock Pro.
Paid Pro: same without Unlock Pro.

- Glance: feels-like temp plus condition; high/low plus blue precip %. Pro 4 customizable fields.
- Now: condition, temperature, decision pill, Precip, High/Low, Wind, Feels like.
- Today/Tomorrow: best time to go out, Morning/Afternoon/Evening rows, rain-all-day state when no dry time.
- Hourly: real hourly columns only for hourly data. OpenWeatherMap free uses actual 3-hour range columns. MET+DWD hourly columns stay hourly; six-hour rain percent merges only blue percent cell.
- Daily: high, low, blue precip %, actual provider horizon only, incomplete part N/A.
- Trend: Free 12h default; Pro 24h or custom range; graph ends at actual data.
- Air/UV: AQI scale labeled by provider/region; UV labeled including clear-sky when applicable; missing AQI/UV N/A, no fake Good/Low, missing UV no tick.
- Custom: 8 customizable fields.
- Alerts: user-configured Weather To Go alerts only. Free 1 configurable alert. Pro 7 customizable alerts with lead times. No government/external alerts.

## Providers, approved target

Default first: Open-Meteo default Free and Pro, no key. MET Norway + DWD rain % through Bright Sky, one no-key provider. NWS US hourly-only, no key. OpenWeatherMap BYOK. Pirate Weather BYOK.

- Gap 13 approved target: exactly one selected provider is requested across every screen, background refresh, Places, user alerts, AQI/UV separate endpoint, retry, pagination, cache refresh, and settings change. No consensus, comparison, fallback, substitute, prefetch, health-check, key-test, or Places-specific provider. MET Norway + DWD rain % is sole paired exception: DWD through Bright Sky supplements rain percent missing from MET only when that pair is selected. Every other selection means zero MET and zero DWD/Bright Sky requests.
- Blank, invalid, expired, capped, rate-limited, unsupported-region, or failing selected provider: clear error/N/A or explicitly stale same-provider/same-location cache only; zero substitute-provider requests and saved selection preserved.
- Provider switch increments fetch generation. No old-provider request after switch; old callbacks cannot store data or queue Places/AQI/alert/What Changed work. Cache and derived data carry provider and location identity; mismatched cache is invalidated or quarantined before display/comparison.
- Permutation host-assertion tests required for every selected provider, screen, tier, trigger, Places, alerts, AQI, blank/invalid/failure, cache, background, and ordered provider-switch pair. Any non-selected weather host fails. Implementation reported simulator proof in candidate 1.0.11; uploaded beta Pending, public listing propagation pending and still shows 1.0.11; device proof owed.
- Main fetch setting 15/30/45/60 minutes. Separate endpoints fixed hourly.
- Internal deterministic screen-driven payload/fetch optimization. User does not configure payload size or fetch duration. Today/tomorrow first. No fake hourly/horizon.
- Internal cap 500 requests per provider per day. No user account-cap/billing warning.
- Never email, links, version, unique/hashed/random identifier in provider requests. MET/NWS User-Agent exactly `Weather To Go fr970`. Other providers no custom User-Agent if Connect IQ allows omission.
- Gap 9 approved target: canonical condition word/icon/background/alert semantics across providers; unknown/missing N/A; precip percent never overrides condition.
- Gap 10 approved target: Provider Consensus removed completely.
- Gap 11 timezone/DST approved target Jan 1, 2027: epoch internally; forecast-location timezone controls Hourly labels, Daily grouping, Today, Tomorrow, dayparts, Places, and sunrise/sunset; DST 23/25-hour days handled, repeated hour preserved, skipped hour not fabricated; watch timezone only verified current-location fallback; cache invalidates on provider/location/timezone identity change; missing calendar/sunrise/sunset N/A. Implementation reported simulator proof in candidate 1.0.11; uploaded beta Pending, public listing propagation pending and still shows 1.0.11; device proof owed.

## Device feedback, approved target Jan 1, 2027 11:27 PST

Source plan: `DEVICE-FEEDBACK-2027-01-01.md`. Candidate 1.0.11 simulator gate reported; uploaded to existing beta, Pending, public listing propagation pending and still shows 1.0.11; Forerunner 970 device proof owed.

- Icon/glance: transparent RGBA on-device launcher/glance glyph; store icon remains separate solid-background asset. System icon is sole glance icon; duplicate in-content glance icon removed, glance text uses full content width. Glance bitmap scope correct if any bitmap remains, icon failure non-fatal, empty/error cache shows labeled loading/open-app/error state, never blank or icon only. Preserve last-good stale cache until replacement succeeds, labeled stale. Providers that cannot background-fetch show explicit open-app refresh state; no silent provider switch.
- Performance/request gates: navigation, glance render, drag, and render make 0 HTTP requests. Automatic main attempt at most once per configured refresh interval from last attempt, shared foreground/background. Separate endpoints at most hourly. Cosmetic settings changes make 0 HTTP requests. Fetch-affecting settings changes make at most one coalesced chain. ENTER makes one manual chain. Alert wake does not consume or starve a due fetch. Exactly one selected provider requested; MET+DWD sole paired exception; cap 500/provider/day.
- Render budget: DOWN/UP to completed frame p95 <=100 ms on Forerunner 970 device. Drag CONTINUE frame p95 <=33 ms, max <=50 ms; final STOP <=100 ms. Gradient <=454 fill rects at 454 px height; solid/black exactly 1 rect. Precompute/minimize-latency principle Jan 1, 2027 1:31 PM PST: immutable render snapshots for all visible screens prepared before interaction; drag/settle/button frames only offset/clip/draw prepared content. Zero storage/property/provider/HTTP/layout/text-measurement/formatting/ranking/timezone/page-list/config/color/table-anchor recompute per frame, proven by counters/timing. No full-screen bitmap assumption; snapshot build time/memory/headroom reported.
- Hourly/Daily freshness: split current/Hourly/Daily/Air timestamps plus last attempt/trigger/error. Footer age is dataset-specific. Hourly anchors first column to first entry still valid at now; Daily anchors current local day; scroll resets on data-version change. Background refresh includes Hourly/Daily when due under separate-endpoint hourly gate. Foreground open fetches due datasets even when current data is fresh. Stale footer surfaces error code/detail.
- Drag: Hourly and Daily horizontal drag works on device. Axis lock after 10 px, smoothed velocity, momentum projection clamp <=2 columns, STOP coordinates final, swipe suppression keyed to drag session, cached list metrics, coalesced CONTINUE renders, final STOP always renders exact snapped state. Diagonal and vertical gestures must not misfire.
- Air: larger native-like arcs/text target radius 208, pen 18 selected / 12 unselected, span 84 degrees, marker r9, larger measured text boxes inside circle with pairwise no overlap. AQI scale always labeled. Missing AQI/dew/UV/humidity N/A with no fake descriptor, selected arc, or marker. Present UV does not silently truncate decimal precision. Free solid black; Pro dynamic/custom background with contrast verified every mood/preset.
- Transitions: native slide/ViewLoop improved UP/DOWN but Christopher reports it too fast Jan 1, 2027. Native Garmin slide has no duration/easing setting. Custom about 250 ms ease-out prototype is approved target only with fixed background drawn once, no black flash in Pro/custom, render budget, simulator frame timing, and device video proof. Glance launch transition is system-owned; no custom glance transition promised.

### Simulator and test coverage, required for Implementation self-verification

- Assets: icon RGBA dimensions, transparent corners/background, glyph bounding box; store asset unchanged unless separately approved.
- Glance: real fr970 simulator glance list, not seed foreground screenshot; seeded valid cache, empty cache, error cache, icon-failure build, provider matrix, upgrade cache, background wake; no duplicate icon, no blank/icon-only state, no overlap/clipping.
- Render counts/timing: gradient rect count, solid/black rect count, storage/page-list/timezone/text-measurement counts; simulator 100 DOWN frames in Pro dynamic with 168 Hourly entries; synthetic drag CONTINUE timing; simulator timing reported separately and never claimed as device proof.
- Fetch triggers/hosts: navigation/glance/drag/render zero HTTP; cosmetic settings zero HTTP; fetch-affecting settings one coalesced chain; failure attempt throttle/backoff; fresh current plus stale Hourly; background due Hourly/Daily; alert plus due fetch; in-flight coalescing; single-selected-provider host assertions with MET+DWD sole pair; cap 500/provider/day.
- Anchor/footer: 11AM anchor regression, data-version scroll reset, dataset-specific footer age/error, background Hourly update.
- Drag sequences: axis lock diagonal, slow STOP, fast flick clamp, late swipe no double-move, STOP final coordinate, Hourly/Daily both directions, vertical page gesture separation.
- Air: AQI scales/long words, dew/UV/humidity N/A, UV decimal, Free black, Pro dynamic, All black, snow/light, custom dark/light, measured glyph boxes inside circle and pairwise no overlap, arc/marker extremes clear text/footer/dots.
- Transitions: DOWN/UP, swipe up/down, Hourly/Daily horizontal drag conflict, dots/footer/page order, Unlock/Alerts order, memory headroom, simulator latency, then device latency/video.
- Regression: Free/Pro/trial/paid, provider matrix, settings save/reopen, screen order/exclusions, no government/external alerts, no Provider Consensus, removed providers absent from Weather To Go, complete unique app-page photo set shown to Christopher before upload approval.

## 1.0.11 device bugs 1-5, approved target Jan 1, 2027 12:46 PST

Source diagnosis: `DEVICE-BUGS-1.0.11-2027-01-01.md`. 1.0.11 is uploaded to existing beta, Pending, Download enabled; public listing propagation pending at last check. Fixes below were implemented in simulator 57/57 and uploaded in 1.0.12 Pending; public listing still shows 1.0.11. Forerunner 970 device proof owed; simulator pass is not device proof.

1. Icon scale: transparent background works. Regenerate launcher glyph from vector/high-res source, scale about 1.48x from 41x38 px to about 61x56 px inside 65x65 canvas, 2 px minimum side inset, transparent corners, no clipping. Store cover remains separate solid background.
2. Glance fields: fields still missing on device. Make glance dependency graph glance-clean and minimal, no non-glance `Wx`/scheduler/`Scene` dependency from glance entry, preserve last-good glance snapshot through provider mismatch/E04, missing snapshot shows explicit Loading/E-code, never blank. Real fr970 simulator glance list and device photo required; foreground seed is not proof.
3. Open-Meteo E04: E04 is main/current fetch failure, not by itself a Garmin crash code. Reduce Open-Meteo payload deterministically screen-driven, split/TEXT-scan large arrays, defensive parse, exact E04 detail/stage, preserve last-good cache until replacement succeeds. Exact -402/-403/200 detail remains unverified until reproduced/logged.
4. Provider switch: changing provider to OpenWeatherMap or others still showed Open-Meteo. Seed/compare fetch-settings identity on start/open/settings change; provider/key/location mismatch forces one coalesced selected-provider fetch independent of refresh freshness, including settings changed while app closed. Footer shows selected/pending/stale explicitly, old-provider callbacks cannot store, host assertions prove only selected provider requested, MET+DWD sole pair.
5. Transition speed: UP/DOWN native slide is better but too fast. Native Garmin slide/ViewLoop has no duration/easing setting. Custom about 250 ms ease-out transition prototype is approved target only with fixed background drawn once, no black flash in Pro/custom, render budget, simulator frame timing, and device video proof. Do not claim native slide speed is tunable.

## Payment and public release

Pro price target $4.99 one-time. Payment vendor/integration not settled or live in this spec. Donation route unresolved, not public-ready. No upload without Christopher approval after complete unique app-page photo set accurate to simulator/watch.


## Touch drag navigation, approved next-version target Jan 1, 2027 1:10 PM PST

Source spec: `TOUCH-DRAG-NAVIGATION.md`. Foreground finger-hold vertical drag moves current plus adjacent page with finger, partial adjacent visible, reverse across zero while held, release commit/cancel settle 120-280 ms. Axis lock separates vertical page drag from Hourly/Daily horizontal table drag. Table columns finger-follow, animated snap, momentum cap 2 columns. UP/DOWN use same settle renderer. Background fixed and drawn once; footer/dots translate with page. Navigation/drag/settle zero HTTP. Device frame budget p95 <=33 ms, max <=50 ms. Glance list remains system-owned. Not in 1.0.12; simulator and Forerunner 970 device video proof owed.

## Glance/transition fix, approved Jan 1, 2027 1:30 PM PST

Approved target Jan 1, 2027 1:30 PM PST: glance/transition fix incorporated into touch drag. Glance icon unchanged; measured segment layout tries larger fonts (line 1 FONT_SMALL, line 2 FONT_TINY) with width/height/bbox fit; precip-percent segment stored by field role and drawn blue 0x4FC3F7, humidity/cloud percent normal, missing precip blue N/A, never fake 0%. Remove 1.0.12 clipped-reveal/black-fill transition and dead reveal path. Finger drag, swipe, UP, and DOWN use one offset renderer: fixed background drawn once, current plus adjacent translated/clipped in exact bands, footer/dots translate with page, precomputed immutable snapshots frozen during motion, zero HTTP/storage/property/layout/measurement/recompute per frame. Pro/custom background must not flash black; Free/All black exempt only because black at rest. Button settle target 250 ms, release settle 120-280 ms, device frame p95 <=33 ms/max <=50 ms. QA must reproduce 1.0.12 black transition, then pass cropped 454x454 pixel-sequence black-band/background/seam/footer/text assertions, pure tests, simulator matrix, and Forerunner 970 glance photo/video/frame log. Source: DEVICE-BUGS-1.0.12-2027-01-01.md plus TOUCH-DRAG-NAVIGATION.md. Not in 1.0.12; implementation and device proof owed, not live.

Precompute/minimize-latency principle approved Jan 1, 2027 1:31 PM PST: immutable render snapshots for all visible screens are prepared before interaction from data/settings/page-list state; drag/settle frames only offset/clip/draw prepared content, with zero storage/property/provider/layout/measurement/recompute, proven by counters and timing in simulator and on device. No full-screen bitmap assumption. Invalidation only on data/settings/tier/page-list/provider/location/timezone/unit/color/footer/table-anchor/time-bucket change; atomic generation swap at rest/after settle; mid-motion changes queue pending generation. QA/simulation asserts zero-work counters, input-to-first-frame, axis-lock, p50/p95/max, settle frames/duration, dropped/coalesced frames, safety finalizes, build time/memory. Source: TOUCH-DRAG-NAVIGATION.md and DEVICE-BUGS-1.0.12-2027-01-01.md. Not in 1.0.12; proof owed, not live.


## 1.0.13 and listing copy sync, Jan 1, 2027

1.0.13 uploaded to existing personal beta, Pending, propagation pending; Additional Information still shows 1.0.12 at last check. Commit d721d53, tests 58/58 reported; Forerunner 970 device proof owed. Canonical Description (1594/4000 characters) and What's New (629/4000 characters), spaces and newlines included, are in `STORE-DESCRIPTION.md` and enforced by `tools/verify_docs.py` (D-20270101-LISTING-COPY-SYNC). Submitted app-page text UNVERIFIED until read back from the live listing.

## 1.0.13 feedback: approved bug fixes, redesign pending review Jan 1, 2027

Christopher approved resolved bugs sent to Implementation Jan 1, 2027 3:29 PM PST. Approved target, not live: UP/DOWN button delay fix (snapshot precomputed at rest, O(1) button handler, 180 ms settle, queue/reverse presses, zero lookup counters, frame p95 <=33 ms/max <=50 ms); horizontal Hourly/Daily crash fix (exact exception unverified, reproduce with counters, coalesce CONTINUE, table snapshot/draw lists, freeze balance, merged-span/clip guards, 50 drags each device proof); Trend at least 3 Y labels each side with padded nice domain (photo 47-51 becomes 45/49/53, precip 100/50/0); gradient banding prototype dithered BufferedBitmap first, ordered dither fallback, device A/B. Source: `DEVICE-FEEDBACK-1.0.13-REDESIGN.md`.

Visual redesign was pending at 3:29 PM PST, then approved Jan 1, 2027 4:13 PM PST (D-20270101-REDESIGN), approved target not live: Now/Today/Tomorrow simplification, smart Today/Tomorrow lines and gating, Hourly/Daily legend removal and wind icon/unit, modern 25-condition icon family. Finger drag works and Air looks good on 1.0.13 device feedback; preserve both.

## Approved redesign package, Jan 1, 2027 4:13 PM PST

Approved redesign package Jan 1, 2027 4:13 PM PST, approved target not live, implementation/simulator/device proof owed. Now Pro Smart A no-card native: Meteocons condition icon aligned with large temp, gold TODAY label with full condition (never FRZ RAIN), white smart value, divider, TOMORROW label/value, bottom aligned Meteocons raindrop/thermometer/wind icons with precip percent, high/low, wind direction/value/unit. Free Now black: condition and Feels like split into 2 larger lines filling the smart-line zone (design centers y192/y252 at 40/34 px proxy, metric icons y322), no smart lines, no excess blank above/below. Smart logic: wet event is wet canonical condition OR precip chance >=50%, single wet hour counts, fog/snow/thunder are specific events, wording rain in 6h, 9pm (in = starts after), Today is rest of forecast-location calendar day, Tomorrow full calendar day, both lines kept late evening, missing precip means no dry claim (precip N/A), partial coverage no all-day claim, provider block start only with no interpolation, DST epoch rules, clock follows watch 12/24h, same font size both values sized by longer, shrink then abbreviate, never truncate event/clock. Today/Tomorrow option A: Driest label above big time, no Best, no pill. Trend B: temp Y labels left, precip chance right, 3 padded labels each side, no shade below temp line, native-clean legend/grid/bars/clock labels, 12h Free and 18h custom/24h Pro forms approved. Hourly/Daily: remove second legend line, wind shown with wind icon, direction, value, and unit. Icons: Meteocons fill MIT by Bas Milius, original variant on Free black and all moods except Snow light recolored blue-grey/darker edge, moon night variants for clear/mostly/partly, raindrop/thermometer/wind metric icons, MIT notice in THIRD_PARTY_NOTICES/docs, no on-watch credit required. Wind unit setting: Follow units default (Fahrenheit mph, Celsius km/h), mph, km/h, m/s, knots, Beaufort, one formatter on every wind/gust surface. Sources: DEVICE-FEEDBACK-1.0.13-REDESIGN-V2-OPTIONS.md, DEVICE-FEEDBACK-1.0.13-REDESIGN-V4-NOW.md, ICON-SETS-RESEARCH.md, SMART-LINES-WIND-UNITS-REVIEW.md, SMART-A-NOW-VARIANTS.md. No upload without complete unique app-page photos and Christopher approval.

Consistency approved Jan 1, 2027 5:24 PM PST (D-20270101-CONSISTENCY), approved target not live: swapped Today/Tomorrow, hero time white, DRIEST and Morning/Afternoon/Evening/Night gold `#FFD54F`, row times and temperature white, precip optimized `#000D4C` Clear/Broken/Overcast/Snow/Sunset, `#B4E5FD` Free/Rain/Thunderstorm/Clear night/Purple custom `#1A0533` to `#4A148C`; Now labels gold, values white. Keep old backgrounds Clear `#0077D8` to `#40CCFF`, Broken `#4A7498` to `#84ACC8`, Overcast `#5C6C7A` to `#96A4B0`, Sunset `#5C3E80` to `#FF8A5C`, Rain/Thunder/Night/Free unchanged; deepened backgrounds rejected. Light Snow `#A8CDE6` to `#E2F2FC` kept, amber `#8D5A00` labels, navy `#0B3A5C` values, precip `#000D4C`, top Snow amber/navy, white-text rejected, recolored Meteocons; steel-blue Snow rejected. Source NOW-TODAY-TOMORROW-CONSISTENCY.md.
