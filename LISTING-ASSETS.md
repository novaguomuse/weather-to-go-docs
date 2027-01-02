# Listing assets manifest

## 1.0.14 candidate photo order, regenerated Jan 1, 2027 6:27 PM PST

Automatic preview rule (Christopher Jan 1, 2027 5:46 PM PST): Design updates app-page preview designs automatically whenever an approved design change lands, without waiting to be asked, then shows Christopher the complete unique set before any upload approval.

Order: Hero, Cover, Preview 01 Free, Preview 02 Pro, Preview 03 Weather backgrounds, Preview 04 Customize background color. Approved two background photos are last. Dynamic-moods preview removed as redundant with Preview 03. Hero: condensed FREE bullets (Now/hourly/daily/trend/air, rain/dry alerts, No API key needed to start) and gold PRO bullets (best time today+tomorrow, today + tomorrow outlook, custom colors/backgrounds, 7 alerts + custom fields); top circle row FREE Now/Hourly/Daily, below gold PRO Now/Today/Tomorrow. Hero and Free/Pro preview screen titles sit above each circle. Free/Pro previews restore one-liner questions under each screen title. Pro preview gold indicators mark Pro-only Today/Tomorrow/Custom and Pro changes to shared screens: Now today + tomorrow outlook, Hourly/Daily/Air dynamic background, Trend 24h/custom hours, Alerts 7 plus lead times. Preview 02 title 'Customize. Plan today + tomorrow', subtitle '9 pages · your colors, fields + glance' (Christopher Jan 1 6:35 PM PST, emphasize customization and today/tomorrow, no 'insights'). Hero provider wording: No API key needed: Open-Meteo, MET + DWD, NWS; Use your own API key: OpenWeatherMap, Pirate. No Forerunner 970 line. Hourly/Daily photos omit Drag sideways line and enlarge table data. Preview 01 omits Unlock Pro screen, remaining six enlarged, FREE/PRO badge immediately left of each preview title, including PRO on Background changes with the weather (subtitle 'Or pick one background for every day', rephrased Jan 1 6:34 PM PST) and Customize your background. Hourly/Daily legend lines removed; Hourly audited Free/Pro: even title/time/icon/temp/precip/wind rows, wind icon + direction on one line and number + unit directly below (SW / 9 mph), Pro clear gradient with dark precip #000D4C; Daily high/low/precip evenly spaced; Free Now Overcast/Feels like centered group y186/y234. Same spacing sent to Implementation for actual screens. Last two page backgrounds consistent dark navy `#0A1626` matching Free/Pro previews, white titles, subtitle `#B4D2EB`; orange `#8A2D00` to blue `#064A9E` is only the Custom watch face. Hero banner glance section shows the glance; Cover 500x500 is black background with maximized approved icon only, no glances or text (Christopher correction Jan 1 6:32 PM PST; no separate fifth preview photo): FREE glance fixed, can't change (51° Overcast / 53°/49° blue 20%); Banner tagline 'Whether to go out, at a glance.' sits close to the Weather To Go title; bottom line labeled 'Weather providers:' with No API key / Own API key groups. FREE black glance rectangle shortened and centered (420px, no full-width empty bar). PRO glance shows three preset options (Go out now 51° Moderate rain / Dry in 3h · 9pm; Tomorrow plan Sat 59/47 blue 35% / Driest 6-9am; Sunset walk Sunset 5:12pm / Dry rest of day), caption 'Glance: select a preset or mix and match your favorite fields', per Christopher Jan 1 6:30 PM PST (no Sat = tomorrow note). Feels 49° example removed per Christopher Jan 1 6:24 PM PST. Lines shortened to <=16 chars from Christopher glance photo estimate Jan 1 6:20 PM PST (band ~85px tall, icon ~57px, text start ~154px, ~17px/char on 454px screen, estimate only); banner decluttered readable not cramped (3+3 bullets, larger circles). Both glance lines center-anchored, measured bbox asserted inside each rectangle, labels above rectangles. Left icon in every glance band is the exact approved on-device transparent glyph `resources/drawables/glance_icon.png` (56x56 RGBA, alpha extrema 0-255, transparent corners), not a Meteocons condition icon. Generators `make_listing_latest.py` (banner) and `make_cover_icon.py` (cover, glyph 460x420 centered on black #000000). Smart glance remains proposal, implementation/device proof owed, no upload approval.

Latest approved design in photos: Smart A no-card Now, swapped Today/Tomorrow (gold DRIEST/daypart, white hero/row times/temp), optimized precip blue dark `#000D4C` / light `#B4E5FD`, old backgrounds, light Snow amber/navy. Now/Today/Tomorrow use approved optimized mockup screens because simulator captures still show the superseded white card; other pages use simulator crops. Regenerate from final simulator screens and get Christopher approval before upload; no 1.0.14 upload approval yet.

Generator: `~/workspace/your_files/owm-weather-970-design/store-previews-presets/make_listing_latest.py` plus `make_store_previews.py` for last two.

| Order | Asset | Path | SHA-256 |
|---|---|---|---|
| Hero | 1440x720 | `~/workspace/your_files/owm-weather-970/listing-v114/hero-1440x720-v114.jpg` | `28c9983a6f74b25483d8601d58e3b03609d57ec4d8423f3d8de757c9f38a6940` |
| Cover | 500x500 black background, maximized approved icon, no glances/text | `~/workspace/your_files/owm-weather-970/listing-v114/cover-500x500-v114.png` | `596ab411ab8645e54725c7b10117365f8d96f801ef8bf5aeffc01f4cc4f109ab` |
| Preview 01 | Free: core weather pages | `~/workspace/your_files/owm-weather-970/listing-v114/preview-01-free-black-720-v114.jpg` | `7d00e9ab260c6e811064073d5861294cd45b32840eaf1a4e9632312ee1a9f278` |
| Preview 02 | Customize. Plan today + tomorrow, PRO badge left of title | `~/workspace/your_files/owm-weather-970/listing-v114/preview-02-pro-clear-720-v114.jpg` | `7d40b7e36aba2b17db38c8800f6600a13e789e11e7d8af5cf91f6a4b7f3fc1d7` |
| Preview 03 | Background changes with the weather | `~/workspace/your_files/owm-weather-970/listing-v114/preview-03-weather-backgrounds-720-v114.jpg` | `44a56ef52dcd94e00076087cc981b5c9dd9c9c817468f532e859428b1acf22e7` |
| Preview 04 | Customize background with PRO badge | `~/workspace/your_files/owm-weather-970/listing-v114/preview-04-customize-background-720-v114.jpg` | `7b7fb4ffd4af843c9aad7a00e429dd49f5c7ca82c019c7475d41993237abb7e2` |

## 1.0.13 current

1.0.13 uploaded to existing personal beta Jan 1, 2027, Pending, propagation pending; Additional Information still shows 1.0.12 at last check. Commit d721d53, tests 58/58 reported. Forerunner 970 device proof owed.

Canonical Description and What's New text, each max 4000 characters including spaces and newlines, live in `STORE-DESCRIPTION.md` between extraction markers and are enforced by `tools/verify_docs.py`. Submitted app-page text is UNVERIFIED: live listing text fetch returned HTTP 404 for the private beta on Jan 1, 2027. Next upload pastes the canonical blocks exactly; Design then verifies the live listing against them.

| Asset | Path | SHA-256 |
|---|---|---|
| Hero | `~/workspace/your_files/owm-weather-970/listing-v113/hero-1440x720-v113.jpg` | `fef89e1d1de711525162a32c47150799d98e5d157f2d6427184a67db4c41c6ec` |
| Cover | `~/workspace/your_files/owm-weather-970/listing-v113/cover-500x500-v113.png` | `960e556e42aabb17c162689ff2e9fbc42d46fa59b5d3b855f698ca66cb8c37c8` |
| Preview 01 Free | `~/workspace/your_files/owm-weather-970/listing-v113/preview-01-free-black-720-v113.jpg` | `384f3cd8849c9147674afd11cc63890f9cfff674c645fffff5236170830b8342` |
| Preview 02 Pro | `~/workspace/your_files/owm-weather-970/listing-v113/preview-02-pro-clear-720-v113.jpg` | `896ad65fe49d2de7944d2a2138721a75aa65efcc971a8b80934dcf19d4b4ca5b` |
| Preview 03 Moods | `~/workspace/your_files/owm-weather-970/listing-v113/preview-03-pro-moods-720-v113.jpg` | `156f6d5a7e0a6e255d020fc5959173465811e88729169bca92c994b97a0e5b32` |

## Earlier versions, historical

1.0.12 uploaded to existing personal beta Jan 1, 2027 1:10 PM PST, Pending, Download enabled; public listing propagation pending and still shows 1.0.11. Bug fixes 1-5 implemented in simulator, tests 57/57; Forerunner 970 device proof owed. Touch drag navigation approved Jan 1, 2027 1:10 PM PST as next-version target, not in 1.0.12. Glance/transition fix approved Jan 1, 2027 1:30 PM PST and incorporated into touch drag; larger measured glance text, blue precip percent, no Pro/custom black transition, proof owed.

Status Jan 1, 2027: corrected 1.0.11 app-page photo set ready; Christopher approved beta upload 12:19 PST; uploaded to existing beta, Pending, public listing propagation pending and still shows 1.0.11; Forerunner 970 device proof owed.

Candidate: 1.0.11, commit 118baa7, tests 55/55, settings 38/38, simulator 36 states. Jan 1 Gaps and device-feedback implemented in simulator.

Corrected hero provider copy: Weather providers: No key: Open-Meteo (default), MET + DWD, NWS. Your key: OpenWeatherMap, Pirate. Asset: ~/workspace/your_files/owm-weather-970/listing-v111/hero-1440x720-v111-corrected.jpg.

| Asset | Path | SHA-256 |
|---|---|---|
| Hero | `~/workspace/your_files/owm-weather-970/listing-v111/hero-1440x720-v111-corrected.jpg` | `488737b09c1d4d37025a1ef2f0aa95b687ae31bcf5833066804f6ed2d8add3dd` |
| Cover | `~/workspace/your_files/owm-weather-970/listing-v111/cover-500x500-v111.png` | `960e556e42aabb17c162689ff2e9fbc42d46fa59b5d3b855f698ca66cb8c37c8` |
| Preview 01 Free | `~/workspace/your_files/owm-weather-970/listing-v111/preview-01-free-black-720-v111.jpg` | `8bff8a1db74b112e220c1391ada875ef7e4c26f3583eb39f4a8b1e1ce1f1b00d` |
| Preview 02 Pro | `~/workspace/your_files/owm-weather-970/listing-v111/preview-02-pro-clear-720-v111.jpg` | `3f64003395575253c0ea9ce0441d6d4192b7a1bd99539659980f38d5c8464236` |
| Preview 03 Moods | `~/workspace/your_files/owm-weather-970/listing-v111/preview-03-pro-moods-720-v111.jpg` | `156f6d5a7e0a6e255d020fc5959173465811e88729169bca92c994b97a0e5b32` |

Stale, do not use: uncorrected `hero-1440x720-v111.jpg` and older v108 sheets with removed provider/feature text. They are unreferenced by current pages.

1.0.11 device bugs 1-5 approved target Jan 1, 2027 12:46 PST: larger transparent icon glyph, glance fields, Open-Meteo E04, provider switch, too-fast native slide/custom 250 ms prototype. Do not claim fixes in listing copy until implemented, simulator gate passed, complete unique photos shown, Christopher approves next upload, and device proof is complete.

Precompute/minimize-latency principle approved Jan 1, 2027 1:31 PM PST: immutable render snapshots for all visible screens are prepared before interaction from data/settings/page-list state; drag/settle frames only offset/clip/draw prepared content, with zero storage/property/provider/layout/measurement/recompute, proven by counters and timing in simulator and on device. No full-screen bitmap assumption. Do not claim in listing copy until implemented, counter/timing QA passed, complete unique photos shown, Christopher approves upload, and device proof complete.

Jan 1, 2027 6:04-6:06 PM PST: Trend sample realistic, temperature falls as rain chance rises and rain tapers gradually; Free 12-Hour Trend, Pro 24-Hour Trend. Grammar audit: When to go out tomorrow?, Which 8 fields do I want?, Customize your background. Actual Trend code plots provider data faithfully; seed formula was unrealistic, preview sample corrected, simulator/device proof owed.
