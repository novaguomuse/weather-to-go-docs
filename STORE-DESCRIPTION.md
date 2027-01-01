# Weather To Go store description draft

1.0.12 uploaded to existing personal beta Jan 1, 2027 1:10 PM PST, Pending, Download enabled; public listing propagation pending and still shows 1.0.11. Bug fixes 1-5 implemented in simulator, tests 57/57; Forerunner 970 device proof owed. Touch drag navigation approved Jan 1, 2027 1:10 PM PST as next-version target, not in 1.0.12. Glance/transition fix approved Jan 1, 2027 1:30 PM PST and incorporated into touch drag; larger measured glance text, blue precip percent, no Pro/custom black transition, proof owed.

Truth state: Candidate 1.0.11, commit 118baa7: Implementation reports tests 55/55, settings 38/38, simulator 36 states; Jan 1 Gaps and device-feedback implemented in simulator. Christopher approved beta upload Jan 1, 2027 12:19 PST; uploaded to existing beta, Pending, public listing propagation pending and still shows 1.0.11. Forerunner 970 device proof owed. Corrected hero provider copy: Weather providers: No key: Open-Meteo (default), MET + DWD, NWS. Your key: OpenWeatherMap, Pirate. Asset: ~/workspace/your_files/owm-weather-970/listing-v111/hero-1440x720-v111-corrected.jpg. Draft copy below; public listing propagation pending, do not claim public listing flipped until verified.

Weather To Go is a complete weather app for Garmin Forerunner 970 that also helps you decide when to go out and the best time to go out.

Free:
- Glance, Now, Hourly or 3-Hour, Daily, Trend, Air/UV, Alerts
- Black background
- Weather providers, default first: Open-Meteo default, no key, Free and Pro; MET Norway + DWD rain %, no key; NWS, no key, US only; OpenWeatherMap, your own key; Pirate Weather, your own key
- 1 configurable user alert
- Missing provider fields show N/A

Pro:
- Dynamic background colors, presets including All black, custom colors
- Today and Tomorrow: when should I go out, best time to go out
- Custom screen with 8 fields
- Places, What Changed
- 7 customizable user alerts with lead times
- Graph 24h or custom range

Provider limits are shown honestly. OpenWeatherMap free forecast uses 3-hour blocks. MET + DWD rain percent may cover six hours in Europe. Air Quality and UV depend on provider, scale, and region; missing values show N/A.

Attribution: Weather data: MET Norway. Precipitation probability: Deutscher Wetterdienst (DWD), CC BY 4.0, via Bright Sky. Selected-provider attribution shown in app/docs.

Help and docs: https://novaguomuse.github.io/weather-to-go-docs/

Payment, donation, support contact, and public-release copy are not final in this draft.

1.0.11 device bugs 1-5 approved target Jan 1, 2027 12:46 PST: larger transparent icon glyph, glance fields, Open-Meteo E04, provider switch, too-fast native slide/custom 250 ms prototype. Do not claim fixes in listing copy until implemented, simulator gate passed, complete unique photos shown, Christopher approves next upload, and device proof is complete.

Precompute/minimize-latency principle approved Jan 1, 2027 1:31 PM PST: immutable render snapshots for all visible screens are prepared before interaction from data/settings/page-list state; drag/settle frames only offset/clip/draw prepared content, with zero storage/property/provider/layout/measurement/recompute, proven by counters and timing in simulator and on device. No full-screen bitmap assumption. Do not claim in listing copy until implemented, counter/timing QA passed, complete unique photos shown, Christopher approves upload, and device proof complete.
