# Listing assets manifest

## 1.0.14 candidate photo order, approved last two Jan 1, 2027 5:43 PM PST

Christopher approved the two background photos as the next last two app-page preview photos. Order: Hero, Cover, Preview 01 Free, Preview 02 Pro, Preview 03 Moods, Preview 04 Weather backgrounds, Preview 05 Customize background color. No upload approval for 1.0.14 yet; complete corrected set still requires Christopher review.

Stale-copy audit Jan 1, 2027: provider copy in hero is current (Open-Meteo default, MET + DWD, NWS; OpenWeatherMap/Pirate your key). Hero, Preview 02, and Preview 03 still show the superseded white-card Now smart lines and old Today/Tomorrow layout, not approved Smart A no-card/swapped design. Preview 03 dynamic moods overlaps Preview 04 weather backgrounds. Regenerate hero/previews from final simulator screens before upload approval; do not claim this set is final.

| Order | Asset | Path | SHA-256 |
|---|---|---|---|
| Hero | 1440x720 | `~/workspace/your_files/owm-weather-970/listing-v114/hero-1440x720-v114.jpg` | `923291b1b8aa7a2ea0d82cce10a82ed2a4b37c20b5a3686a153adbf381b930c7` |
| Cover | 500x500 icon only | `~/workspace/your_files/owm-weather-970/listing-v114/cover-500x500-v114.png` | `960e556e42aabb17c162689ff2e9fbc42d46fa59b5d3b855f698ca66cb8c37c8` |
| Preview 01 | Free black | `~/workspace/your_files/owm-weather-970/listing-v114/preview-01-free-black-720-v114.jpg` | `450d60fa524665b405ee71e9e5dfb8b7c2948d6ed3d0c94bc9b191d1f8869950` |
| Preview 02 | Pro clear | `~/workspace/your_files/owm-weather-970/listing-v114/preview-02-pro-clear-720-v114.jpg` | `8e1b7a3dbdc83e74f3d616e564081f540833b43d1548d83d97a7fc5050030a86` |
| Preview 03 | Pro moods | `~/workspace/your_files/owm-weather-970/listing-v114/preview-03-pro-moods-720-v114.jpg` | `3cdcb9d2aa29014a692a85fadc95f7096bfaefe8ff04c6aeeada67772ac45ac2` |
| Preview 04 | Background changes with the weather / Or choose one favorite and keep it | `~/workspace/your_files/owm-weather-970/listing-v114/preview-04-weather-backgrounds-720-v114.jpg` | `067b7c25e12a72797ed936e0f8193e38776fabd83e20e65554262de5ab512922` |
| Preview 05 | Customize your background color / Pro: pick a color that fits your style | `~/workspace/your_files/owm-weather-970/listing-v114/preview-05-customize-background-720-v114.jpg` | `51bab02ab021b49066b5eb8b5d7efeb75f05e227eb2eb41cdfc0c71268fab934` |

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
