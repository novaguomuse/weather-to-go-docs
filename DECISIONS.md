# Weather To Go decisions

Design Agent is sole documentation and GitHub Pages owner. Implementation Agent never edits documentation; it reports exact behavior, code, tests, proof, settings, and photos to Design.

## Truth states

- **Live beta:** downloadable beta behavior, version named.
- **Candidate:** built; upload/beta/propagation state named separately.
- **Approved target:** Christopher approved; implementation/proof may still be owed.
- **Historical:** dated old behavior or research; not current claim.
- **Removed/skipped:** not offered.
- **Unverified:** not proven.

## Current state, Jan 1, 2027

- 1.0.12 uploaded to existing personal beta Jan 1, 2027 1:10 PM PST, Pending, Download enabled; public listing propagation pending and still shows 1.0.11. Bug fixes 1-5 implemented in simulator, tests 57/57; Forerunner 970 device proof owed. Touch drag navigation spec approved Jan 1, 2027 1:10 PM PST as next-version target, not in 1.0.12.
- Candidate/history: 1.0.11 commit 118baa7 tests 55/55 settings 38/38 simulator 36 states, uploaded Jan 1, 2027 12:19 PST. Current uploaded beta candidate 1.0.12 Jan 1, 2027 1:10 PM PST, Pending, Download enabled, public listing propagation pending and still shows 1.0.11; bug fixes simulator 57/57; Forerunner 970 device proof owed.
- Listing hero: Corrected hero provider copy: Weather providers: No key: Open-Meteo (default), MET + DWD, NWS. Your key: OpenWeatherMap, Pirate. Asset: ~/workspace/your_files/owm-weather-970/listing-v111/hero-1440x720-v111-corrected.jpg.
- Approved target: Jan 1 decisions below. Do not claim live until Implementation completion report and Design verification.
- Approved target: Gap 11 timezone/DST approved Jan 1, 2027 and sent to Implementation. Implementation reported simulator proof in candidate 1.0.11; uploaded beta Pending, public listing propagation pending and still shows 1.0.11; device proof owed.
- Approved target: Gap 13 single-selected-provider requests approved Jan 1, 2027 and sent to Implementation. Implementation reported simulator/permutation proof in candidate 1.0.11; uploaded beta Pending, public listing propagation pending and still shows 1.0.11; device proof owed.
- Approved target: device-feedback plan approved Jan 1, 2027 11:27 PST, including simulator and test coverage for Implementation self-verification. Implementation reported simulator gate in candidate 1.0.11; uploaded beta Pending, public listing propagation pending and still shows 1.0.11; Forerunner 970 device proof owed.
- Approved target implemented in simulator: 1.0.11 device bugs 1-5 approved Jan 1, 2027 12:46 PST. Source `DEVICE-BUGS-1.0.11-2027-01-01.md`. Simulator 57/57, uploaded to existing beta 1.0.12 Pending, public listing still shows 1.0.11; Forerunner 970 device proof owed.
- Approved target next version: touch drag navigation approved Jan 1, 2027 1:10 PM PST. Source `TOUCH-DRAG-NAVIGATION.md`. Finger-hold vertical page drag with partial adjacent/reversal/settle, axis lock versus Hourly/Daily horizontal table drag, animated table snap, UP/DOWN same settle renderer, zero HTTP, device frame/video proof owed. Not in 1.0.12.

## Approved target decisions, Jan 1, 2027

| ID | Decision | Supersedes |
|---|---|---|
| D-20270101-PROVIDERS | Open-Meteo default Free and Pro; MET Norway + DWD rain % through Bright Sky one no-key provider; NWS US hourly-only; OpenWeatherMap BYOK; Pirate Weather BYOK | MET default; Open-Meteo Free only/E11 |
| D-20270101-REMOVED | WeatherAPI.com removed from Weather To Go; Visual Crossing skipped; government/external alerts removed; user-configured alerts kept | WeatherAPI/Visual Crossing/government-alert claims |
| D-20270101-PRECIP | OpenWeatherMap free actual 3-hour range columns, no extra label; MET+DWD six-hour rain percent one merged blue cell, no extra label; missing percent N/A, never dry 0% | Fake hourly/repeated percent |
| D-20270101-AIR | AQI/UV from payload when present, separate endpoint fixed hourly when needed, scale labeled, missing N/A | Unconditional AQI/UV promise |
| D-20270101-FETCH | Main fetch 15/30/45/60 min; separate endpoints fixed hourly; internal deterministic screen-driven payload/fetch optimization; today/tomorrow first; no user payload/fetch-duration settings | Forecast hours/days user settings |
| D-20270101-NA | Missing/incomplete field N/A everywhere; feels-like fallback to temperature only explicit exception | Dash dash / Not provided |
| D-20270101-PRIVACY | Never email, links, version, unique/hashed/random identifier in provider requests; MET/NWS User-Agent exactly `Weather To Go fr970`; other providers no custom User-Agent if Connect IQ allows omission | Old version/email User-Agent |
| D-20270101-STALE-CAP | Provider latest data requested now is not stale; stale only overdue app cache. Internal cap 500 requests/provider/day; no user account-cap/billing warning | Cap 200/account warning |
| D-20270101-GAP9 | Canonical condition normalization approved; 25 conditions including N/A; same word/icon/background/alert semantics; unknown N/A; precip percent never overrides condition | Provider text/icon mismatch |
| D-20270101-GAP10 | Provider Consensus removed completely; no agree percent, extra fetches, setting, storage, docs/store/preview claims; Tomorrow selected provider only | Providers agree percent |
| D-20270101-GAP11 | Timezone/DST approved: epoch internally; forecast-location timezone for Hourly labels, Daily grouping, Today, Tomorrow, dayparts, Places, sunrise/sunset; DST 23/25-hour handling, repeated hour preserved, skipped hour not fabricated; cache identity invalidation; missing calendar/sunrise/sunset N/A | Watch-timezone grouping and fixed 24-hour day assumptions |
| D-20270101-GAP13 | Exactly one selected provider requested across every screen, background job, Places, alerts, AQI, cache, retry, fallback, and provider switch; MET+DWD sole paired exception, DWD supplements missing MET rain percent only; blank/invalid/failing selected provider has no substitute; switch generation gate; provider/location cache identity; permutation host-assertion tests | Consensus cross-provider fetches, blank-key/invalid MET fallback, switch race, mixed-provider cache |
| D-20270101-DEVICE-FEEDBACK | Device-feedback plan approved: transparent on-device launcher/glance glyph with store icon separate; remove duplicate in-content glance icon, glance data/error never blank, preserve last-good stale cache until replacement succeeds; render/request hard gates (navigation/glance/drag/render 0 HTTP, automatic main attempt at most once per configured interval shared foreground/background, separate endpoints at most hourly, cosmetic settings 0 HTTP, DOWN p95 <=100 ms device, drag CONTINUE p95 <=33 ms/max <=50 ms, gradient <=454 rects); dataset timestamps/footer, Hourly/Daily current anchor and background due refresh; Hourly/Daily drag axis lock/velocity/swipe-session fixes; Air larger arcs/text (radius 208, pen 18/12, span 84 degrees) with AQI scale/N/A/UV decimal correctness; native slide/ViewLoop transition target, custom animation fallback only with cached/solid background and frame proof; simulator and test coverage required for assets, real glance, render counts/timing, fetch triggers/hosts, anchor/footer, drag sequences, Air measured boxes, transitions, Free/Pro/provider/settings regressions; no upload until simulator gate, complete unique app-page photos, Christopher approval, then device proof | Opaque black-square icon, icon-only glance, laggy jump transitions, stale unanchored Hourly, broken drag, small Air arcs/text |
| D-20270101-V111-BUGS | 1.0.11 bugs approved; fixes simulator 57/57, uploaded to existing beta 1.0.12 Pending Download enabled, public listing still shows 1.0.11, device proof owed. Fix target: (1) transparent launcher glyph scaled about 1.48x to about 61x56 px in 65x65 canvas, 2 px inset, no clipping; (2) glance fields never blank, glance-clean dependency graph, preserve last-good glance snapshot through provider mismatch/E04, real glance simulator/device proof; (3) Open-Meteo E04 main-fetch failure fixed by deterministic smaller screen-driven payload/TEXT scan, exact detail, preserve stale cache; (4) provider switch identity gate seeded/compared on start/open/settings change, closed-app change forces one coalesced selected-provider fetch, footer pending/stale explicit, generation gate and host assertions; (5) UP/DOWN native slide improved but too fast, native Garmin slide has no duration/easing setting, custom about 250 ms ease-out transition prototype approved only with render/frame/device proof. Simulator gate, complete unique app-page photos, Christopher approval before next upload, device proof owed | Undersized transparent icon, blank glance fields, Open-Meteo E04 blanking cache, provider setting ignored until fresh-cache expiry, too-fast native slide claimed tunable |
| D-20270101-TOUCH-DRAG | Touch drag navigation approved next-version target Jan 1, 2027 1:10 PM PST: foreground finger-hold vertical drag, current plus adjacent translated/clipped, reverse across zero while held, commit/cancel settle 120-280 ms, axis lock, Hourly/Daily horizontal finger-follow with animated snap/momentum cap 2 columns, UP/DOWN same settle renderer, fixed background drawn once, footer/dots translate with page, zero HTTP, p95 <=33 ms/max <=50 ms device frame budget, simulator plus Forerunner 970 video proof; glance list system-owned; not in 1.0.12 | Discrete vertical swipe/page jump and instant table snap |
| D-20270101-GAP12 | Design sole docs/GitHub Pages owner; change packet/manifest gate; Implementation completion contract; automated verification; Pages live verification; hourly Design coordination only during active implementation | Shared docs ownership |

## Historical / removed

- WeatherAPI.com and Visual Crossing are not Weather To Go providers.
- Government/external alerts are not a Weather To Go feature.
- Provider Consensus is not a Weather To Go feature in approved target.
- Open-Meteo Free-only lock/E11, MET default, Forecast hours/days settings, cap 200 warning, and old email/version User-Agent are superseded.
- One Call hourly 168h claim is removed as unverified/false for docs; exact horizon must come from Implementation proof per provider/plan.
- Payment vendor is not settled/live in docs. Donation route is unresolved and not public-ready.
