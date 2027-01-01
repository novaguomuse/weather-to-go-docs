# Weather To Go store description and What's New (canonical, Design-owned)

Truth state, Jan 1, 2027: 1.0.13 uploaded to existing personal beta, Pending, propagation pending; Additional Information still shows 1.0.12 at last check. Commit d721d53, tests 58/58 reported by Implementation. Forerunner 970 device proof owed; simulator pass is not device proof. That caveat is internal documentation truth, not store copy.

Submitted app-page text status: UNVERIFIED. Live listing text fetch on Jan 1, 2027 returned HTTP 404 for the private beta listing, so the exact submitted Description and What's New could not be read back. The blocks below are the canonical upload-ready text Design owns; the next upload must paste them exactly, then Design verifies the live listing against them. Garmin limit per Christopher, Jan 1, 2027: Description max 4000 characters, What's New max 4000 characters, counting spaces and newlines. `tools/verify_docs.py` extracts both blocks and fails if either exceeds 4000 characters or contains stale provider/feature copy.

Character counts (spaces and newlines included, no trailing newline): Description 1594 / 4000. What's New 629 / 4000.

## Description (canonical, paste exactly)

<!-- DESCRIPTION:START -->
Weather To Go is a complete weather app for Garmin Forerunner 970 that helps you decide when to go out and the best time to go out.

Free:
- Glance, Now, Hourly or 3-Hour, Daily, Trend, Air/UV, Alerts, Unlock Pro
- Black background on every screen
- 1 configurable user alert
- Touch drag between screens, with Hourly and Daily tables that follow your finger
- Larger glance text, with precipitation percent in blue

Pro:
- Dynamic background colors, presets including All black, and custom colors
- Today and Tomorrow: when should I go out, and the best time to go out
- Custom screen with 8 fields
- Places and What Changed
- 7 customizable user alerts with lead times
- Graph 24h or custom range

Weather providers (choose one; only the selected provider is requested):
- Open-Meteo, default, no key, Free and Pro
- MET Norway + DWD rain %, no key
- NWS, no key, US only, hourly
- OpenWeatherMap, your own key
- Pirate Weather, your own key

Provider limits are shown honestly. OpenWeatherMap free forecast uses actual 3-hour blocks. MET + DWD rain percent may cover six hours in Europe and is shown as one merged span. Air Quality and UV depend on provider, scale, and region. Missing provider fields show N/A, never a fake zero.

Screens are prepared before you touch them, so dragging between pages does not wait on data lookup or layout.

Attribution: Weather data: MET Norway. Precipitation probability: Deutscher Wetterdienst (DWD), CC BY 4.0, via Bright Sky. Selected-provider attribution is shown in the app and docs.

Help and docs: https://novaguomuse.github.io/weather-to-go-docs/
<!-- DESCRIPTION:END -->

## What's New (canonical, paste exactly)

<!-- WHATSNEW:START -->
1.0.13

- Touch drag navigation: hold and drag up or down to move between screens, with the next screen following your finger. Drag back before releasing to cancel.
- Hourly and Daily tables follow your finger sideways, then settle into place.
- Larger glance text, with precipitation percent in blue.
- Fixed the slow transition that forced a black background between screens.
- Screens are prepared ahead of time, so dragging does not wait on data lookup or layout.
- Provider switching fixes: changing provider in settings now takes effect, including OpenWeatherMap.
- Open-Meteo loading fix.
- Larger transparent glance icon.
<!-- WHATSNEW:END -->

## Internal notes, not store copy

- Removed or skipped providers and features must never reappear in the blocks above; the verifier rejects stale terms inside the canonical blocks.
- Payment, donation, support contact, and public-release copy are not final and are deliberately absent from the canonical Description.
- Do not add performance, provider, or feature claims to the blocks above until implemented, simulator gate passed, complete unique photos shown, Christopher approves upload, and device proof is complete.
