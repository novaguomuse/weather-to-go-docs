# Weather To Go documentation

Public documentation only. No app source code in this repository.

Weather To Go is a Garmin Connect IQ widget and glance built first for Forerunner 970. Simple weather first. Free always uses a black background. Pro adds dynamic background colors, Today, Tomorrow, Custom, Places, What Changed, custom colors, customization, and more user-configured alerts.

## Truth state

1.0.11 uploaded to existing personal beta, Pending, Download enabled; public listing propagation pending at last check. Candidate 1.0.11, commit 118baa7: Implementation reports tests 55/55, settings 38/38, simulator 36 states; Jan 1 Gaps and device-feedback implemented in simulator. Christopher approved beta upload Jan 1, 2027 12:19 PST; uploaded to existing beta, Pending, public propagation pending. Forerunner 970 device proof owed. Corrected hero provider copy: Weather providers: No key: Open-Meteo (default), MET + DWD, NWS. Your key: OpenWeatherMap, Pirate. Asset: ~/workspace/your_files/owm-weather-970/listing-v111/hero-1440x720-v111-corrected.jpg.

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

Approved target device-feedback plan, Jan 1, 2027 11:27 PST: transparent on-device icon with store icon separate, glance data without duplicate icon, navigation/drag/render zero HTTP, render and drag frame budgets, current-anchored Hourly/Daily with dataset-specific stale footer, working Hourly/Daily drag, larger Air arcs/text, and native slide/ViewLoop transition, superseded for speed by approved custom 250 ms prototype in bugs 1-5. Simulator and test coverage is required for Implementation self-verification: real glance list, asset alpha, render counts/timing, fetch-trigger/host assertions, anchor/footer, drag sequences, Air measured boxes, transitions, and Free/Pro/provider/settings regressions. Candidate 1.0.11 simulator proof reported; uploaded to existing beta, Pending, public propagation pending; Forerunner 970 device proof owed. Full plan: `DEVICE-FEEDBACK-2027-01-01.md`.

Approved target 1.0.11 device bugs 1-5, Jan 1, 2027 12:46 PST: 1.0.11 uploaded beta Pending, public propagation pending. Fix larger transparent icon glyph, missing glance fields, Open-Meteo E04, provider switch still showing Open-Meteo, and too-fast UP/DOWN transition. Native Garmin slide has no duration/easing setting; custom about 250 ms ease-out prototype only with frame/device proof. Fixes not live; device proof owed. Full diagnosis: `DEVICE-BUGS-1.0.11-2027-01-01.md`.
