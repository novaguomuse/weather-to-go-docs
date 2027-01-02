# Weather To Go store description and What's New (canonical, Design-owned)

Truth state, Jan 1, 2027: 1.0.13 uploaded to existing personal beta, Pending, propagation pending; Additional Information still shows 1.0.12 at last check. Commit d721d53, tests 58/58 reported by Implementation. Forerunner 970 device proof owed; simulator pass is not device proof. That caveat is internal documentation truth, not store copy.

Submitted app-page text status: UNVERIFIED. Live listing text fetch on Jan 1, 2027 returned HTTP 404 for the private beta listing, so the exact submitted Description and What's New could not be read back. The blocks below are the canonical upload-ready text Design owns; the next upload must paste them exactly, then Design verifies the live listing against them. Garmin limit per Christopher, Jan 1, 2027: Description max 4000 characters, What's New max 4000 characters, counting spaces and newlines. `tools/verify_docs.py` extracts both blocks and fails if either exceeds 4000 characters or contains stale provider/feature copy.

Character counts (spaces and newlines included, no trailing newline): Description 1805 / 4000. What's New 629 / 4000. What's New next-version draft 1248 / 4000.

## Description (canonical, paste exactly)

<!-- DESCRIPTION:START -->
Weather To Go is a complete weather app that helps you decide whether to go out or not, and the best time to go out.

Free:
- Glance: temperature, condition, high/low, and precipitation chance in blue
- Now screen: condition, feels-like temperature, precipitation chance, high/low, and wind
- Hourly screen: temperature, precipitation chance, and wind, hour by hour
- Daily screen: high/low and precipitation chance for the days ahead
- 12-hour Trend graph screen: temperature and precipitation chance
- Air quality screen: UV, dew point, and humidity
- Alerts screen: 1 alert you configure, for example rain starting soon
- Black background on every screen

Pro, everything in Free, plus:
- Glance: choose a preset, or mix and match your favorite fields on each line
- Now screen: smart today and tomorrow lines, so you know when it turns dry or wet
- Today and Tomorrow screens: should you go out now, and the driest time to go out
- Trend graph screen: 24 hours, or pick your own number of hours
- Custom screen: the 8 fields you care about most
- Alerts screen: 7 alerts with lead times, so you hear about rain before it starts
- Backgrounds that change with the weather, preset colors, or pick your own two colors

Weather providers: choose your favorite, or try them all to see which is most accurate where you live. I recommend OpenWeatherMap; I find it the most accurate for me.

No API key needed:
- Open-Meteo (default)
- MET Norway (Norwegian Meteorological Institute) + DWD (German Weather Service) rain %
- NWS (National Weather Service, US only)

Use your own API key:
- OpenWeatherMap (recommended), get a free key: https://openweathermap.org/home/sign_up
- Pirate Weather, get a free key: https://pirate-weather.apiable.io/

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

## What's New draft for next version (not canonical, do not paste yet)

Draft Jan 1, 2027. Donation and KiezelPay links are placeholders, not live. Replace both placeholders, verify the exact KiezelPay steps and price, remove any changelog item not proven in the uploaded build, then move the final text into the canonical block above and recount before upload.

<!-- WHATSNEW-DRAFT:START -->
Version 1.0.0
- Thank you for using Weather To Go. If it helps you decide whether to go out, tips and donations are appreciated, never expected: [DONATION LINK]
- Get Pro: try Pro free in the app. To keep Pro, open the Unlock Pro screen, pay once at [KIEZELPAY LINK], then enter your unlock code in the app settings. Thank you for supporting development.
- New Now screen with smart today and tomorrow lines in Pro, and a clearer condition and feels-like layout in Free.
- Today and Tomorrow screens show the driest time to go out, with clearer colors and precipitation chance.
- New weather icons, including a moon for clear nights.
- Pro glance presets, or mix and match your favorite fields on each line.
- More Pro background choices: backgrounds that change with the weather, preset colors, or pick your own two colors.
- Trend graph with three temperature labels, three precipitation labels, and room above and below the data.
- Hourly and Daily screens are cleaner, with wind direction, value, and unit, and no extra legend line.
- Wind unit setting: follow your watch units, or choose mph, km/h, m/s, knots, or Beaufort.
- Faster up and down button navigation.
- Fixed sideways dragging in Hourly and Daily.
- Smoother background gradients.
<!-- WHATSNEW-DRAFT:END -->

## Internal notes, not store copy

- Jan 1, 2027 6:48 PM PST Christopher directed no attribution lines after Help and docs in store Description. Required MET Norway/DWD CC BY 4.0 and Meteocons MIT attribution remains in public docs/credits only. Risk: store listing alone may not satisfy attribution expectations; verify before public release and restore a footer if required.
- Removed or skipped providers and features must never reappear in the blocks above; the verifier rejects stale terms inside the canonical blocks.
- Payment, donation, support contact, and public-release copy are not final and are deliberately absent from the canonical Description.
- Do not add performance, provider, or feature claims to the blocks above until implemented, simulator gate passed, complete unique photos shown, Christopher approves upload, and device proof is complete.

- Approved redesign package Jan 1, 2027 4:13 PM PST is approved target not live; canonical Description/What's New above stay at 1.0.13 until implementation, simulator gate, complete unique photos, and Christopher upload approval. Next version copy must add Meteocons MIT notice to docs/credits and describe smart lines, wind units, and Trend only as proven. Approved redesign package Jan 1, 2027 4:13 PM PST, approved target not live, implementation/simulator/device proof owed. Now Pro Smart A no-card native: Meteocons condition icon aligned with large temp, gold TODAY label with full condition (never FRZ RAIN), white smart value, divider, TOMORROW label/value, bottom aligned Meteocons raindrop/thermometer/wind icons with precip percent, high/low, wind direction/value/unit. Free Now black: condition and Feels like split into 2 larger lines filling the smart-line zone (design centers y192/y252 at 40/34 px proxy, metric icons y322), no smart lines, no excess blank above/below. Smart logic: wet event is wet canonical condition OR precip chance >=50%, single wet hour counts, fog/snow/thunder are specific events, wording rain in 6h, 9pm (in = starts after), Today is rest of forecast-location calendar day, Tomorrow full calendar day, both lines kept late evening, missing precip means no dry claim (precip N/A), partial coverage no all-day claim, provider block start only with no interpolation, DST epoch rules, clock follows watch 12/24h, same font size both values sized by longer, shrink then abbreviate, never truncate event/clock. Today/Tomorrow option A: Driest label above big time, no Best, no pill. Trend B: temp Y labels left, precip chance right, 3 padded labels each side, no shade below temp line, native-clean legend/grid/bars/clock labels, 12h Free and 18h custom/24h Pro forms approved. Hourly/Daily: remove second legend line, wind shown with wind icon, direction, value, and unit. Icons: Meteocons fill MIT by Bas Milius, original variant on Free black and all moods except Snow light recolored blue-grey/darker edge, moon night variants for clear/mostly/partly, raindrop/thermometer/wind metric icons, MIT notice in THIRD_PARTY_NOTICES/docs, no on-watch credit required. Wind unit setting: Follow units default (Fahrenheit mph, Celsius km/h), mph, km/h, m/s, knots, Beaufort, one formatter on every wind/gust surface. Sources: DEVICE-FEEDBACK-1.0.13-REDESIGN-V2-OPTIONS.md, DEVICE-FEEDBACK-1.0.13-REDESIGN-V4-NOW.md, ICON-SETS-RESEARCH.md, SMART-LINES-WIND-UNITS-REVIEW.md, SMART-A-NOW-VARIANTS.md. No upload without complete unique app-page photos and Christopher approval.
