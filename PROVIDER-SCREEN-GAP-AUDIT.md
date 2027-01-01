> Historical research, superseded Jan 1, 2027. Current truth: `DECISIONS.md` and `SPEC.md`. Do not use removed-provider, government-alert, old-default, or old-lock claims below as current behavior.

# Weather To Go provider and screen gap audit

Date: Jan 1, 2027. Status: design audit for Christopher review. No code, no upload, no account creation in this audit.

Providers audited as selectable entries:

1. MET Norway + DWD rain percent through Bright Sky, one combined provider, no key.
2. OpenWeatherMap BYOK, split below into free 3-hour and One Call because fields differ.
3. NWS, US only, no key.
4. Open-Meteo, Free only, locked in trial and paid Pro.
5. WeatherAPI.com BYOK.
6. Pirate Weather BYOK.
7. Visual Crossing BYOK.

Legend: Y yes, D derived, P partial or regional, N no, U unverified.

## Bottom line

Rain percent missing on MET was not a one-field bug. Every provider has at least one screen-breaking gap: AQI scale, UV missing, alerts coverage, horizon, fake-hourly risk, stale current, condition mapping, payload size, or commercial terms.

Release rule from this audit: no screen may promise a field the selected provider does not supply in that region and horizon. Missing shows `--` or Not provided, never blank, never 0, never No alerts when alerts are not covered, never precip amount colored or labeled as precip percent.

## Critical findings, ranked biggest gain

| Rank | Gap | Providers hit | Screens hit | Fix |
|---:|---|---|---|---|
| 1 | Precip percent absent or window differs: 1h, 3h, 6h, 12h, daily max, ensemble share | MET+DWD outside Europe/Nordic and London hourly; OWM free 3h only; all daily definitions differ | Glance, Now, Today, Tomorrow, Hourly, Daily, Graph, Custom, Alerts, Consensus | Capability manifest per provider, region, field, window. Label window where space allows, for example `6h 40%`. Missing percent is not 0% dry. Best and dry logic must state missing-percent treatment. |
| 2 | Air Quality promise is unconditional in store, but AQI is missing, regional, second call, or a different scale per provider | NWS no AQI or UV; MET+DWD AQI Norway only, UV clear-sky only; OWM AQI separate 1 to 5 scale; WeatherAPI EPA category 1 to 6; Pirate scale depends on units; Visual Crossing free AQI unverified | Air/UV, Custom, Now slots, Today avoid bad air, Consensus | Air/UV degrades honestly per provider. Show AQI scale name. Never show one AQI number style across providers. Remove unconditional store claim. |
| 3 | Horizon promises exceed provider data: Daily 8 days, Graph up to 168h, Forecast hours 168 | WeatherAPI Free 3 days; OWM One Call hourly 48h; NWS hourly about 156 periods; MET hourly about 62h then 6h steps; OWM free 5 days at 3h | Daily, Graph, Hourly, Tomorrow late, Alerts leave-by | Settings are maximum requested, capped by provider and key plan. Daily and Graph show only supplied days and hours, labeled. |
| 4 | Fake hourly risk | OWM free 3h only; MET 6h steps after about 62h; WeatherAPI minutely paid and model interpolated; Open-Meteo minutely_15 interpolated in some regions; Visual Crossing minutes beta unverified | Hourly, Graph, Today Best precision, Alerts timing | Hourly label only for real hourly. 3-Hour label for 3h. Graph plots native-resolution points and marks step size. Never interpolate and call it hourly. |
| 5 | Government alerts empty can mean not covered, not safe | MET+DWD Germany and Norway only; NWS US only; Open-Meteo none; OWM, WeatherAPI, Pirate, Visual Crossing partial coverage | Alerts, Custom Weather Alert, store severe weather line | Three states: alert present, no alerts in covered region, alerts not covered here. Never imply safety from empty alerts. |
| 6 | Current conditions are model steps or stale, not observations | MET first hourly step, global updates 4x/day; NWS updateTime can lag generatedAt; Open-Meteo and DWD no run age; Visual Crossing update age unverified | Glance, Now, What Changed | Show data age honestly: provider updated time where supplied, fetched time where not. Never label model current as observed. |
| 7 | Payload size and parser memory | Pirate about 173 KB raw extend; NWS grid about 227 KB, all NWS calls about 413 KB; MET+DWD 7d about 133 KB combined; WeatherAPI about 75 KB with AQI and alerts; DWD radar 539 KB, do not fetch on watch | All screens, refresh, Places, Consensus | Trim before watch parsing: fields, days, blocks, exclude lists. Measure bytes and simulator plus 970 device memory per provider. Cache by provider rules. |
| 8 | Commercial terms differ | Open-Meteo free non-commercial; Visual Crossing anonymous distributed direct requests not allowed without written permission or backend; OWM One Call billing cap trap; WeatherAPI and Pirate BYOK commercial allowed in research; MET, DWD, NWS commercial with attribution or free use | Free, trial, paid Pro, store claims | Open-Meteo stays Free only. Visual Crossing is BYOK only, each user own registered key. Warn OWM One Call users to set account cap to 1,000/day. |
| 9 | Condition and icon mapping can disagree | DWD condition rain with icon cloudy in live sample; Visual Crossing icon snow with conditions Rain, Partially cloudy; Pirate coarse icons; NWS text forecast; Open-Meteo WMO code is preceding-hour precip | Glance, Now, Hourly, Daily, Alerts sunny/cloudy/thunder/snow/fog | Mapping table per provider with unknown fallback. Pick glyph source and label source once, test mismatch cases. |
| 10 | Consensus averaging is invalid for several fields | Precip percent definitions, AQI scales, feels-like formulas, daily high definitions, clear-sky UV versus cloud UV | Tomorrow Consensus, What Changed | Compare only same field, same valid time, same window, same semantics. Show n providers per field and spread. Do not average precip percent or AQI. |
| 11 | Timezone and DST traps | OWM free offset only; Open-Meteo fixed offset ignores DST change in range; MET UTC only; DWD offset timestamps, no IANA name; WeatherAPI astro strings | Daily aggregation, Today/Tomorrow dayparts, Places, sunrise/sunset | Use epoch everywhere. Convert with place timezone. Test 23h and 25h DST days. |
| 12 | Docs, store, hero, code already out of sync | Public docs 1.0.8 and 4 providers; store 4 providers but newer features and payment as if live; code README 1.0.10 and 6 providers, payment not integrated | Every claim | Sync docs, store, hero, settings, providers, alerts, privacy, support, changelog in the same build that adds MET+DWD and Visual Crossing. |

## Field matrix

### No-key and Free-only providers

| Field | MET + DWD | NWS | Open-Meteo Free |
|---|---|---|---|
| Current temp | D, MET first hourly step | D, hourly period or station obs | Y, model current |
| Condition / icon | Y, MET symbol, DWD condition | Y, shortForecast and icon | Y, WMO code |
| Feels like | Y, MET complete apparent temp | Y, grid only | Y |
| High / low | D from hourly or 6h max/min | Y grid, D periods | Y daily |
| Hourly temp | Y MET 1h to about 62h, then 6h; DWD hourly Europe station | Y about 156 periods | Y to 16d |
| Daily temp | D | D | Y |
| Precip % hourly | P: MET Nordic, DWD Europe station, London 6h only, SSF and Shanghai none in live test | Y | Y |
| Precip % daily | P, D max where present | D max hourly or period | Y daily max/mean/min |
| Precip amount / type | P, MET amount, DWD station fields can be null | Y grid blocks | Y rain, showers, snow split |
| Wind / gust / direction | P: gust Nordic or DWD Europe, null SSF and Shanghai live | Y grid; hourly no gust | Y |
| Humidity | Y MET; DWD forecast humidity null live | Y | Y |
| Dew point | Y | Y | Y |
| Pressure | Y | P, grid layer empty live, station obs yes | Y |
| Visibility | Y DWD station; MET no | P grid sparse, station obs yes | Y model |
| UV | P, MET clear-sky only about 62h | N | Y cloud and clear-sky |
| AQI | P, MET air quality Norway only | N | Y separate Air Quality API |
| Sunrise / sunset / daylight | Y separate MET Sunrise call | N, derive on device | Y daily |
| Moon | Y separate MET Sunrise call | N, derive on device | N |
| Government alerts | P Germany and Norway only | Y US only | N |
| Minute rain | P Nordic nowcast, DWD radar Germany area too large for watch | N | P minutely_15, interpolated some regions |
| Horizon | MET 9 to 10d, hourly about 62h; DWD hourly about 10d station | About 7d | 16d forecast, AQI 5 to 7d |
| Timezone | D, MET UTC, DWD offset, no IANA name | Y IANA | Y, DST offset trap |
| Location name | P DWD station name and distance, not place name | Y city/state | P separate geocoding |
| Update age | P MET updated_at, DWD none | Y updateTime | N run time, fetched only |

### BYOK providers

| Field | OWM free | OWM One Call | WeatherAPI | Pirate | Visual Crossing |
|---|---|---|---|---|---|
| Current temp | Y | Y | Y | Y | Y include=current |
| Condition / icon | Y id | Y id | Y code and text | Y coarse icon | Y icon and text, can disagree |
| Feels like | Y | Y | Y | Y, two fields differ, pick one | Y |
| High / low | D from 3h, temp_min/max not daily | Y | Y | Y, Max/Min differ from High/Low | Y |
| Hourly temp | N, 3h only | Y 48h | Y 72h free | Y 48h, 168h extend | Y up to 15d, verify hour count on BYOK |
| Daily temp | D 5d | Y 8d | Y 3d free | Y 8d | Y 15d |
| Precip % hourly / daily | Y 3h pop / D | Y / Y | Y / Y rain and snow separate | Y / Y ensemble share | Y / Y daily is max hourly |
| Precip amount / type | Y rain and snow mm | Y | Y | Y liquid, snow, ice, type | Y precip, snow, preciptype |
| Wind / gust / direction | Y / P / Y | Y / P / Y | Y / Y / Y hourly | Y / Y / Y, daily averaged | Y / Y null if weak / Y |
| Humidity | Y | Y | Y | Y 0 to 1 | Y |
| Dew point | N | Y | Y current and hourly, N daily | Y | Y element, not default |
| Pressure | Y | Y | Y current and hourly, N daily | Y | Y |
| Visibility | Y cap 10 km | Y cap 10 km | Y | Y cap 16.09 km | Y |
| UV | N | Y | Y | Y | Y element, documented 0 to 10 |
| AQI | P separate call, 1 to 5 scale | N in payload, separate call | P EPA category 1 to 6 | Y version 2, pin aqiunits | P aqius/aqieur, free access U |
| Sunrise / sunset / daylight | P today only / D | Y daily / D | Y astro strings / D | Y epoch / D | Y epoch elements / D |
| Moon | N | Y phase and rise/set | Y phase, illumination, rise/set | P phase only | Y phase, rise/set, position |
| Government alerts | N | P national systems | P limited countries and Free | P US live verified, full coverage U | P coverage U |
| Minute rain | N | Y 60 min amount, no probability | N free | Y 61 min type and probability | P/U minutes beta |
| Horizon | 5d at 3h | 48h hourly, 8d daily | 3d free | 168h hourly, 8d daily | 15d |
| Timezone | P offset only | Y IANA | Y tz_id | Y IANA | Y IANA and per-record offset |
| Location name | P city name | N | Y | Y nearestCity flags | Y resolvedAddress |
| Update age | P calculation dt | P dt | Y last_updated_epoch | Y sourceTimes | U, fetched only |

## Screen gaps

| Screen | What breaks | Required behavior |
|---|---|---|
| Glance | Feels-like, condition, high/low, precip % fixed line. MET+DWD precip % absent SSF and Shanghai live. OWM free high/low and precip % derived from 3h. WeatherAPI rain versus snow percent choice. | Never blank. Missing precip % shows `--`. Feels-like missing shows actual temp labeled Temp or `--`, never actual temp labeled feels-like. Attribution near data for OWM and Visual Crossing. |
| Now | Precip, high/low, wind, feels, humidity in store list, Pro weather starts/stops line needs transition horizon. | Decision pill and smart line only from supplied fields and horizon. State horizon limit in docs. |
| Today | Best time, Morning/Afternoon/Evening, detail rows temp range, precip %, max wind, UV, avoid rules. 3h provider precision, missing UV/AQI, passed dayparts. | Label step size. Passed dayparts from cache or honest No data, never fake. Missing precip % not dry. |
| Tomorrow | Same as Today plus Places, Consensus, weekend. WeatherAPI day 3 wall, OWM One Call hourly 48h. | Cap by provider horizon. Places and Consensus only with usable same-window data. |
| Hourly | Icon, temp, blue precip %, wind. OWM free no hourly, MET step change, WeatherAPI 72h, Pirate extend needed, Visual Crossing hour count verify. | Real hourly only under Hourly title. Otherwise 3-Hour or step label. |
| Daily | Icon, high, low, blue precip %. WeatherAPI 3d breaks 8d layout. Daily precip % definitions differ. | Show supplied days only. Daily percent definition in provider docs. |
| Graph | Temp and precip % axes, Pro 6/12/18/24/36/48/72/168h choices. Store choose your own number overpromises fixed list. | Plot native points only. Cap hours by provider. Precip amount never drawn as chance. |
| Air/UV | AQI word and number, dew arc, UV arc, humidity. Largest unconditional Free promise. | Degrade per provider. Missing arc tick omitted or labeled missing. Never default Good, Low, or Pleasant. |
| Custom 8 | 17 option fields include gust, cloud, sunrise, sunset, AQI, alert, rain starts in, dew, UV, feels, precip %. Every option breaks on some provider. Docs still say 6 cells in places. | Unsupported slot shows provider-limited state or auto-substitute chosen by user, never blank or zero. Sync 8-field labels and defaults. |
| Alerts | Up to 7 rules, 8 types: rain, dry, sunny/clear, cloudy/overcast, thunderstorm, snow, fog, leave-by. Lead 0/15/30/60/120. Government alerts separate. | Name types in store/docs. Condition alerts only where condition codes and horizon support them. Government alert coverage state required. |
| Places | One saved Place 2 inside Tomorrow, same provider. NWS outside US breaks. Cost and payload multiply. | Say one Place 2, same provider, not unlimited places. Per-place coverage and missing fields labeled. |
| Provider Consensus | Which providers, fields, window, BYOK without key, Open-Meteo locked in Pro, MET+DWD one vote or two, all undefined in docs. | Define in spec. Compare only usable same-semantics data. Show n per field. |
| What Changed | Baseline, provider switch, place switch, horizon change, precip source appearing can fake a forecast change. | Same provider and place baseline, or label provider change. Suppress when provider timestamp did not advance where timestamp exists. |
| Unlock | Not weather, but trial start is provider dependent. Open-Meteo success exception already exists. | State whether MET+DWD success, Visual Crossing success, and blank-key fallback success start trial. |

## Provider notes

### MET Norway + DWD through Bright Sky, one provider

- Label: MET Norway · Rain % DWD, or exact label Christopher approves. One selector entry, two fetches.
- MET supplies main forecast, feels-like in complete, humidity, dew, pressure, wind, condition. DWD supplies rain percent where station data exists.
- Live Jan 1, 2027: Berlin and Madrid hourly rain percent yes. London hourly partial then 6h. SSF and Shanghai no DWD rain percent. Therefore combined provider does not solve rain percent globally. In SSF, default provider still needs honest `--` or a different default decision by Christopher.
- Partial failure: MET ok plus DWD fail equals forecast with precip `--`. DWD ok plus MET fail equals error or labeled partial, not full forecast. Both fail equals error code.
- Station distance cap 100 km for DWD hourly percent. Reject distant fallback percent. Athens hourly fallback at 111.7 km in earlier test must not be used as local hourly.
- Attribution: MET Norway CC BY 4.0 and DWD CC BY 4.0 via Bright Sky. Privacy: coordinates sent to MET and Bright Sky, state truncation for each.
- Payload: MET complete about 62.4 KB, DWD 7d about 70.5 KB, combined about 133 KB before parsing. Request DWD only needed window, cache separately, MOSMIX probability does not need 15-minute refresh.
- Rate and reliability: MET identifying User-Agent, coordinates max 4 decimals, respect Expires, below 20 requests/sec per application total. Bright Sky no documented rate limit found, no SLA, label fair-use guidance only.

### OpenWeatherMap BYOK

- Free and One Call are different products in fields. Spec and settings must not merge them.
- Free: no dew, no UV, no minute rain, no alerts, no moon, offset-only timezone, high/low derived.
- One Call: hourly 48h, daily 8d, minute amount 60 min, UV, dew, moon, alerts partial. AQI separate call, 1 to 5 scale.
- Billing trap: One Call free 1,000 calls/day, account default cap reported 2,000/day. Setup warning required.
- Attribution near data.

### NWS

- Best government alerts in US. No UV, no AQI, no sunrise/sunset or moon in forecast payload.
- Feels-like, gust, precip amount need gridpoints, not forecastHourly alone. Grid payload about 227 KB with many empty layers. Choose grid or hourly plus forecast, not all calls.
- Pressure and visibility forecast layers sparse or empty live. Station observations are extra calls.
- Outside US: clear outside-coverage state, no silent switch.

### Open-Meteo Free only

- Strongest field coverage: precip percent, feels-like, UV, AQI separate API, 16d horizon.
- Commercial gate is release blocker: free tier non-commercial only. Keep locked in trial and paid Pro unless written exception, commercial licence, separate listing, or self-hosting decision changes it.
- No government alerts, no moon, no model run age. WMO precip code preceding-hour semantics. DST fixed-offset trap, use unixtime.

### WeatherAPI.com BYOK

- Free horizon 3 days. Daily, Graph, Tomorrow late, and Forecast days 8 wording must cap at 3.
- AQI is US EPA category 1 to 6 plus pollutants, not 0 to 500 AQI number. Alerts limited by country and plan. Minutely not free.
- Daily lacks dew, pressure, gust, direction in audit. Fill from hourly or hide.
- Payload about 75 KB for 3d with AQI and alerts live shape check. Request fewer days when screen needs fewer.
- Christopher Business trial ends Jan 8, 2027, then Free. Do not build logic on trial limits.

### Pirate Weather BYOK

- Strong horizon: 168h hourly with extend, 8d daily, minute rain with probability, AQI version 2.
- Payload about 173 KB raw extend live shape check. Trim blocks, indices, summaries, flags source data when unused.
- Feels-like fields differ. Pick apparentTemperature or feelsLike once and document it. Pin aqiunits so AQI scale does not change with units.
- Daily wind, gust, visibility averaged, not max. Alert expires can be -999, handle explicitly.
- Free 10,000 calls/month. Places and Consensus multiply calls.

### Visual Crossing BYOK

- BYOK only for distributed Weather To Go. Anonymous no-key direct requests from each watch are not allowed without written permission or shared backend.
- Registered free key: 1,000 records/day in research, 15d forecast query counts as 1 record, 1 concurrency, commercial allowed, attribution near data. Direct Data Users equals 1 ambiguity for distributed BYOK app is unverified and needs Visual Crossing clarification before Pro launch.
- Default payload is incomplete: live no-key London shape had hours only first 2 days, no currentConditions, no dew, UV, sun, moon, alerts, AQI in default elements. Implementation must request include and elements explicitly and verify counts with BYOK key.
- Unverified until BYOK test: hour counts for 15d, aqius access on Free, minutes beta, currentConditions fields, alert shape, update age.
- Icon and conditions text can disagree. Test mismatch mapping.

## Ranked fix spec for implementation

1. Capability manifest in code and docs: provider, region, field, window, horizon, scale, attribution, failure state. Every screen reads it. No blank, no zero-fill, no fake hourly, no No alerts when not covered.
2. Precip percent policy: window label, missing state, daily aggregation definition per provider, Best and dry logic missing-percent rule, Consensus no averaging.
3. Air/UV honesty: per-provider AQI and UV state, scale name, clear-sky UV label, degraded screen layout inside circle, store claim qualified.
4. Horizon caps: Daily, Graph, Hourly, Forecast hours/days settings capped by provider and key plan, with honest labels.
5. Alerts coverage state and rule-type support matrix. Government alert text, count, or not covered by provider and region.
6. Payload budgets per provider with trimmed requests, measured bytes, simulator memory, and 970 device proof. Places and Consensus call multiplication counted against rate limits and OWM cap.
7. Stale age and What Changed baseline: provider timestamp where supplied, fetched time where not, same provider and place comparison.
8. Condition mapping tables with unknown fallback and mismatch tests per provider.
9. Timezone epoch rule and DST tests for Daily, dayparts, Places, sunrise/sunset.
10. Attribution placement in screens, settings, store, docs, inside circle rules. MET, DWD via Bright Sky, Open-Meteo, OWM, Visual Crossing, WeatherAPI, Pirate wording verified per provider.
11. Settings warnings: OWM One Call cap, Visual Crossing BYOK only, WeatherAPI 3-day Free, Pirate call budget, NWS US only, Open-Meteo Free only, MET+DWD rain percent Europe station based and absent in some regions.
12. Docs and store sync in same build: provider list, hero bullet visually verified not truncated, Free and Pro screen counts, Custom 8, Graph fixed hour choices, Alerts 7 rules and 8 types, Places one Place 2, Consensus definition, What Changed definition, payment and trial truth.

## Decisions for Christopher

| Decision | Options | Recommendation |
|---|---|---|
| Default provider in SSF and other non-Europe regions | Keep MET+DWD default with precip `--` there; region default NWS in US; ask user at setup | Region default needs Christopher approval because no silent switch rule exists. Audit recommendation: NWS default in US, MET+DWD default in Europe, MET+DWD elsewhere with precip gap labeled, saved selection never mutated. |
| Visual Crossing in Free and Pro | BYOK both; BYOK Pro only; delay until clarification | BYOK both, same as WeatherAPI and Pirate, after BYOK field verification and Direct Data Users clarification. |
| AQI screen when provider has no AQI | Hide Air/UV page; degrade to dew, humidity, visibility; show Not provided | Degrade inside same page, never blank page, never fake Good. |
| Custom unsupported field | Show `--`; show Not provided; auto-substitute; disable in picker | Disable or warn in picker where capability known, show Not provided if region changes. |
| Consensus fields | Temp and wind only; add precip amount; add precip percent with labels | Temp, wind, precip amount with spread. Precip percent shown per provider, not averaged. |

## Sources

- MET datamodel and regional availability: https://api.met.no/doc/locationforecast/datamodel
- MET Locationforecast documentation: https://api.met.no/weatherapi/locationforecast/2.0/documentation
- MET Terms of Service: https://api.met.no/doc/TermsOfService
- Bright Sky: https://brightsky.dev/
- Bright Sky docs: https://brightsky.dev/docs/
- NWS API documentation: https://www.weather.gov/documentation/services-web-api
- Open-Meteo forecast docs: https://open-meteo.com/en/docs
- Open-Meteo Air Quality docs: https://open-meteo.com/en/docs/air-quality-api
- Open-Meteo pricing and terms: https://open-meteo.com/en/pricing
- OpenWeatherMap One Call: https://openweathermap.org/api/one-call-3
- OpenWeatherMap 5-day forecast: https://OpenWeatherMap.com/forecast5
- OpenWeatherMap Air Pollution: https://openweathermap.org/api/air-pollution
- WeatherAPI forecast docs: https://www.weatherapi.com/docs/forecast-api/
- WeatherAPI realtime docs: https://www.weatherapi.com/docs/realtime-api/
- WeatherAPI minutely docs: https://www.weatherapi.com/docs/minutely-api/
- Pirate Weather data blocks: http://docs.pirateweather.net/en/dev/API/data-blocks/
- Pirate Weather alerts and flags: http://docs.pirateweather.net/en/dev/API/alerts-flags-errors/
- Pirate Weather air quality: https://docs.pirateweather.net/en/latest/API/air-quality/
- Visual Crossing Timeline API: https://www.visualcrossing.com/resources/documentation/weather-api/timeline-weather-api/
- Visual Crossing weather data documentation: https://www.visualcrossing.com/resources/documentation/weather-data/weather-data-documentation/
- Visual Crossing no-key terms: https://www.visualcrossing.com/resources/documentation/weather-api/free-weather-api-no-key/
- Visual Crossing pricing: https://www.visualcrossing.com/weather-data-pricing/
- Local spec sources: ~/workspace/weather-to-go-docs/SPEC.md, ~/workspace/weather-to-go-docs/STORE-DESCRIPTION.md, ~/workspace/owm-weather-970/README.md
