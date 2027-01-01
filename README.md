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
