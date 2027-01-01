# Weather To Go user-facing spec

## Product

- Name: Weather To Go, three words.
- First device: Garmin Forerunner 970.
- Form: Connect IQ widget and glance.
- Principle: simple first, dense opt-in only. Customization is Pro. Provider choice, refresh and basic weather are free.
- Backgrounds: Free always uses the clear-day gradient. Dynamic background colors by condition and time are Pro, including active trial.
- Custom colors: Pro Segment34 MkIII style hex customization. One Custom colors field with 11 concatenated RRGGBB colors, no # or spaces: background top, background bottom, main text, labels, pill background, pill text, precip %, temperature line, divider/grid, weather icon, footer/page dots. Blank or Default resets to dynamic moods. Invalid or low-contrast roles fall back safely. Precip must stay blue-dominant. Free ignores custom colors.
- Blue always means precipitation chance percent. Precipitation amount, if shown, is labeled separately and never colored as chance.

## Screens

Free: Glance, Now, Hourly or 3-Hour, Daily, Trend, Air/UV, Alerts.

Pro: Glance, Now, Best Today, Tomorrow, Hourly or 3-Hour, Daily, Trend, Air/UV, Custom, Alerts.

Default order code: `N12HDGECA`. Alerts last by default.

- Glance: maximum two text lines.
- Now: big temperature and condition, blue precipitation chance, high/low, wind. Pro adds tiles, precipitation strip and one smart line.
- Best Today: morning, afternoon and evening best activity windows. No ranking. Similar good hours merge. No good window is stated honestly.
- Tomorrow: day headline, morning, afternoon and evening columns, best window.
- Hourly: horizontal swipe columns. Hourly label only for real hourly data. Otherwise 3-Hour.
- Daily: horizontal swipe day columns, high, low, blue precipitation chance.
- Trend: 12 hours default, 24 optional. Left temperature degrees, right precipitation chance percent.
- Air/UV: labeled gauges and slots.
- Custom: Pro second Now-style screen, six configurable cells.
- Alerts: government alerts where provider supplies them, free 1 rain-start alert, Pro up to 7 rules with lead times.

## Providers

- MET Norway: default, no key, CC BY 4.0 attribution.
- OpenWeatherMap: user own key. One Call hourly when key supports it. Free 3-hour fallback labeled honestly.
- NWS: US only, no key.
- Open-Meteo: Free only, locked for Pro/trial. Version 1.0.4 built not uploaded removes commercial key field and locks Open-Meteo when Pro is on, E11, because paid Pro must not sell Open-Meteo access. Legal gate: verify free endpoint inside a listing with paid Pro unlock is allowed, or obtain written exception/commercial licence/separate free listing before public paid release.
- No silent provider switching. Source label shows provider that produced cached data.
- Missing fields show labeled missing values or error codes, never invented data.

## Pro value

Pro is decision help plus dynamic background colors, not basic data locking: dynamic moods for clear, broken clouds, overcast/fog, rain, thunderstorm, snow, clear night and sunset/sunrise; Best Today, Tomorrow, Custom, slot customization, custom hex colors, activity profile, value preferences, strictness, avoid code, places compare, provider consensus, what changed, weekend headline, leave-by and custom alerts.

## Trial and payment status

Payment is not live in personal beta. The beta includes a local 14-day Pro trial state, first successful fetch start, opt-out setting, trial alert defaults, and Enable Pro (test) override for owner testing. That is not the public trial funnel: vendor anti-reset, purchase restore, refunds and payment privacy disclosure are not live. Planned public model: one free Garmin listing, first-use Pro trial, then Free continues with Pro settings preserved locked, paid Pro unlock through a payment provider chosen before launch. Payment provider, trial anti-reset, restore, refunds, privacy disclosure and support contact must be documented here and in the store listing before any purchase is offered.

## Sync rule

Design owns specs, plans, documentation and visual elements. Implementation owns code, tests, simulator proof and uploads. A version is not ready to report complete until public docs, private implementation checklist, screenshots and store text agree on version, screens, Free and Pro split, settings, providers, alerts, privacy, support and known limits.
