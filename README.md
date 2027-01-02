# Weather To Go documentation

Public documentation only. No app source code in this repository.

Weather To Go is a Garmin Connect IQ widget and glance built first for Forerunner 970. Simple weather first. Free always uses a black background. Pro adds dynamic background colors, Today, Tomorrow, Custom, Places, What Changed, custom colors, customization, and more user-configured alerts.

## Truth state

1.0.12 uploaded to existing personal beta Jan 1, 2027 1:10 PM PST, Pending, Download enabled; public listing propagation pending and still shows 1.0.11. Bug fixes 1-5 implemented in simulator, tests 57/57; Forerunner 970 device proof owed. Touch drag navigation spec approved Jan 1, 2027 1:10 PM PST as next-version target, not in 1.0.12. Candidate 1.0.11, commit 118baa7: Implementation reports tests 55/55, settings 38/38, simulator 36 states; Jan 1 Gaps and device-feedback implemented in simulator. Christopher approved beta upload Jan 1, 2027 12:19 PST; uploaded to existing beta, Pending, public listing propagation pending and still shows 1.0.11. Forerunner 970 device proof owed. Corrected hero provider copy: Weather providers: No key: Open-Meteo (default), MET + DWD, NWS. Your key: OpenWeatherMap, Pirate. Asset: ~/workspace/your_files/owm-weather-970/listing-v111/hero-1440x720-v111-corrected.jpg.

Approved target providers, default first: Open-Meteo default Free and Pro, MET Norway + DWD rain % one no-key provider, NWS US hourly-only, OpenWeatherMap BYOK, Pirate Weather BYOK.

## Pages

- Home: `index.html`
- How to use: `how-to-use.html`
- Settings: `settings.html`
- Providers: `providers.html`
- Alerts: `alerts.html`
- Privacy: `privacy.html`
- Support: `support.html`
- Changelog: `changelog.html`
- Decisions: `DECISIONS.md`
- Spec: `SPEC.md`

GitHub Pages: https://novaguomuse.github.io/weather-to-go-docs/

## Documentation ownership

Design Agent is sole documentation and GitHub Pages owner. Implementation Agent never edits documentation; it reports exact behavior, tests, proof, settings, and photos to Design. Every approved change uses a change packet and verification gate: `python3 tools/verify_docs.py`.

Approved target request rule: exactly one selected provider is requested. MET Norway + DWD rain % is the sole paired exception, with DWD supplementing missing MET rain percent only. Blank, invalid, or failing selected provider has no substitute. Provider-switch generation gate, provider/location cache identity, and permutation host tests are required; proof owed, not live.

Approved target device-feedback plan, Jan 1, 2027 11:27 PST: transparent on-device icon with store icon separate, glance data without duplicate icon, navigation/drag/render zero HTTP, render and drag frame budgets, current-anchored Hourly/Daily with dataset-specific stale footer, working Hourly/Daily drag, larger Air arcs/text, and native slide/ViewLoop transition, superseded for speed by approved custom 250 ms prototype in bugs 1-5. Simulator and test coverage is required for Implementation self-verification: real glance list, asset alpha, render counts/timing, fetch-trigger/host assertions, anchor/footer, drag sequences, Air measured boxes, transitions, and Free/Pro/provider/settings regressions. Candidate 1.0.11 simulator proof reported; uploaded to existing beta, Pending, public listing propagation pending and still shows 1.0.11; Forerunner 970 device proof owed. Full plan: `DEVICE-FEEDBACK-2027-01-01.md`.

Approved target 1.0.11 device bugs 1-5, Jan 1, 2027 12:46 PST: 1.0.11 uploaded beta Pending, public listing propagation pending and still shows 1.0.11. Fix larger transparent icon glyph, missing glance fields, Open-Meteo E04, provider switch still showing Open-Meteo, and too-fast UP/DOWN transition. Native Garmin slide has no duration/easing setting; custom about 250 ms ease-out prototype only with frame/device proof. Bug fixes implemented in simulator 57/57 and uploaded in 1.0.12 Pending; public listing still shows 1.0.11; device proof owed. Full diagnosis: `DEVICE-BUGS-1.0.11-2027-01-01.md`.


## Touch drag navigation, approved next-version target Jan 1, 2027 1:10 PM PST

Source spec: `TOUCH-DRAG-NAVIGATION.md`. Foreground finger-hold vertical drag moves current plus adjacent page with finger, partial adjacent visible, reverse across zero while held, release commit/cancel settle 120-280 ms. Axis lock separates vertical page drag from Hourly/Daily horizontal table drag. Table columns finger-follow, animated snap, momentum cap 2 columns. UP/DOWN use same settle renderer. Background fixed and drawn once; footer/dots translate with page. Navigation/drag/settle zero HTTP. Device frame budget p95 <=33 ms, max <=50 ms. Glance list remains system-owned. Not in 1.0.12; simulator and Forerunner 970 device video proof owed.

## Glance/transition fix, approved Jan 1, 2027 1:30 PM PST

Approved target Jan 1, 2027 1:30 PM PST: glance/transition fix incorporated into touch drag. Glance icon unchanged; measured segment layout tries larger fonts (line 1 FONT_SMALL, line 2 FONT_TINY) with width/height/bbox fit; precip-percent segment stored by field role and drawn blue 0x4FC3F7, humidity/cloud percent normal, missing precip blue N/A, never fake 0%. Remove 1.0.12 clipped-reveal/black-fill transition and dead reveal path. Finger drag, swipe, UP, and DOWN use one offset renderer: fixed background drawn once, current plus adjacent translated/clipped in exact bands, footer/dots translate with page, precomputed immutable snapshots frozen during motion, zero HTTP/storage/property/layout/measurement/recompute per frame. Pro/custom background must not flash black; Free/All black exempt only because black at rest. Button settle target 250 ms, release settle 120-280 ms, device frame p95 <=33 ms/max <=50 ms. QA must reproduce 1.0.12 black transition, then pass cropped 454x454 pixel-sequence black-band/background/seam/footer/text assertions, pure tests, simulator matrix, and Forerunner 970 glance photo/video/frame log. Source: DEVICE-BUGS-1.0.12-2027-01-01.md plus TOUCH-DRAG-NAVIGATION.md. Not in 1.0.12; implementation and device proof owed, not live.

Precompute/minimize-latency principle approved Jan 1, 2027 1:31 PM PST: immutable render snapshots for all visible screens are prepared before interaction from data/settings/page-list state; drag/settle frames only offset/clip/draw prepared content, with zero storage/property/provider/layout/measurement/recompute, proven by counters and timing in simulator and on device. No full-screen bitmap assumption. Invalidation/generation swap and counter/timing QA are specified in `TOUCH-DRAG-NAVIGATION.md` and `DEVICE-BUGS-1.0.12-2027-01-01.md`. Not in 1.0.12; proof owed, not live.


## 1.0.13 and listing copy sync, Jan 1, 2027

1.0.13 uploaded to existing personal beta, Pending, propagation pending; Additional Information still shows 1.0.12 at last check. Commit d721d53, tests 58/58 reported; Forerunner 970 device proof owed. Canonical Description (1805/4000 characters) and What's New (629/4000 characters), spaces and newlines included, are in `STORE-DESCRIPTION.md` and enforced by `tools/verify_docs.py` (D-20270101-LISTING-COPY-SYNC). Submitted app-page text UNVERIFIED until read back from the live listing.

## 1.0.13 feedback: approved bug fixes, redesign pending review Jan 1, 2027

Christopher approved resolved bugs sent to Implementation Jan 1, 2027 3:29 PM PST. Approved target, not live: UP/DOWN button delay fix (snapshot precomputed at rest, O(1) button handler, 180 ms settle, queue/reverse presses, zero lookup counters, frame p95 <=33 ms/max <=50 ms); horizontal Hourly/Daily crash fix (exact exception unverified, reproduce with counters, coalesce CONTINUE, table snapshot/draw lists, freeze balance, merged-span/clip guards, 50 drags each device proof); Trend at least 3 Y labels each side with padded nice domain (photo 47-51 becomes 45/49/53, precip 100/50/0); gradient banding prototype dithered BufferedBitmap first, ordered dither fallback, device A/B. Source: `DEVICE-FEEDBACK-1.0.13-REDESIGN.md`.

Visual redesign was pending at 3:29 PM PST, then approved Jan 1, 2027 4:13 PM PST (D-20270101-REDESIGN), approved target not live: Now/Today/Tomorrow simplification, smart Today/Tomorrow lines and gating, Hourly/Daily legend removal and wind icon/unit, modern 25-condition icon family. Finger drag works and Air looks good on 1.0.13 device feedback; preserve both.

## Approved redesign package, Jan 1, 2027 4:13 PM PST

Approved redesign package Jan 1, 2027 4:13 PM PST, approved target not live, implementation/simulator/device proof owed. Now Pro Smart A no-card native: Meteocons condition icon aligned with large temp, gold TODAY label with full condition (never FRZ RAIN), white smart value, divider, TOMORROW label/value, bottom aligned Meteocons raindrop/thermometer/wind icons with precip percent, high/low, wind direction/value/unit. Free Now black: condition and Feels like split into 2 larger lines filling the smart-line zone (design centers y192/y252 at 40/34 px proxy, metric icons y322), no smart lines, no excess blank above/below. Smart logic: wet event is wet canonical condition OR precip chance >=50%, single wet hour counts, fog/snow/thunder are specific events, wording rain in 6h, 9pm (in = starts after), Today is rest of forecast-location calendar day, Tomorrow full calendar day, both lines kept late evening, missing precip means no dry claim (precip N/A), partial coverage no all-day claim, provider block start only with no interpolation, DST epoch rules, clock follows watch 12/24h, same font size both values sized by longer, shrink then abbreviate, never truncate event/clock. Today/Tomorrow option A: Driest label above big time, no Best, no pill. Trend B: temp Y labels left, precip chance right, 3 padded labels each side, no shade below temp line, native-clean legend/grid/bars/clock labels, 12h Free and 18h custom/24h Pro forms approved. Hourly/Daily: remove second legend line, wind shown with wind icon, direction, value, and unit. Icons: Meteocons fill MIT by Bas Milius, original variant on Free black and all moods except Snow light recolored blue-grey/darker edge, moon night variants for clear/mostly/partly, raindrop/thermometer/wind metric icons, MIT notice in THIRD_PARTY_NOTICES/docs, no on-watch credit required. Wind unit setting: Follow units default (Fahrenheit mph, Celsius km/h), mph, km/h, m/s, knots, Beaufort, one formatter on every wind/gust surface. Sources: DEVICE-FEEDBACK-1.0.13-REDESIGN-V2-OPTIONS.md, DEVICE-FEEDBACK-1.0.13-REDESIGN-V4-NOW.md, ICON-SETS-RESEARCH.md, SMART-LINES-WIND-UNITS-REVIEW.md, SMART-A-NOW-VARIANTS.md. No upload without complete unique app-page photos and Christopher approval.

Latency plan: `LATENCY-OPTIMIZATION-SPEC.md` and `LATENCY-FEEDBACK-LOOP.md`, approved Jan 1, 2027 7:23 PM PST, highest priority, not live until implementation and Forerunner 970 device proof pass.
