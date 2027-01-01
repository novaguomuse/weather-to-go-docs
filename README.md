# Weather To Go documentation

Public documentation only. No app source code in this repository.

Weather To Go is a Garmin Connect IQ widget and glance built first for Forerunner 970. Simple weather first. Free always uses a black background. Pro adds dynamic background colors, Today, Tomorrow, Custom, Places, What Changed, custom colors, customization, and more user-configured alerts.

## Truth state

Live beta last verified in design records: 1.0.3 personal beta. Candidate 1.0.10 built Jan 1, 2027, upload status not verified in design records. Jan 1, 2027 provider, Gap 9, Gap 10, Gap 11, and Gap 13 decisions are approved target until Implementation proof is reported and Design verifies it. Gap 11 timezone/DST and Gap 13 single-selected-provider requests are approved, with implementation and device proof owed; neither is live yet.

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
