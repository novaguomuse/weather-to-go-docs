> Historical research, superseded Jan 1, 2027. Current truth: `DECISIONS.md` and `SPEC.md`. Do not use removed-provider, government-alert, old-default, or old-lock claims below as current behavior.

# Weather To Go provider spec: MET Norway + DWD rain percent, Visual Crossing BYOK

Status: approved direction Jan 1, 2027. Spec only. No code, upload, account creation, or public listing change is authorized by this file.

## Decision summary

1. **MET Norway + DWD rain %** is one selectable weather provider, not two user-facing providers.
2. It is the default no-key provider.
3. MET Norway supplies the main forecast. DWD MOSMIX through Bright Sky supplements precipitation probability in Europe.
4. **Visual Crossing** is added as a bring-your-own-key provider for Free and Pro, subject to the legal gate below.
5. No silent provider switching. The selected provider stays selected. A missing supplement or missing field is labeled honestly.
6. Blue always means precipitation chance percent. Precipitation amount is never colored or labeled as chance.

## Final provider order

Settings, hero, store description, and documentation use this order, default first:

| Order | Provider selector label | Key | Tier and limit |
|---:|---|---|---|
| 1 | MET Norway + DWD rain % | No key | Free and Pro. Default. DWD rain percent supplement in Europe. Outside Europe, MET only, rain percent may be missing outside Nordic coverage. |
| 2 | NWS | No key | Free and Pro. United States only. |
| 3 | Open-Meteo | No key | Free only. Locked in trial and paid Pro. |
| 4 | OpenWeatherMap | Bring your own key | Free and Pro. |
| 5 | WeatherAPI.com | Bring your own key | Free and Pro. Free plan hourly horizon must be labeled honestly. |
| 6 | Pirate Weather | Bring your own key | Free and Pro. |
| 7 | Visual Crossing | Bring your own key | Free and Pro after legal gate. No no-key direct-from-watch mode. |

Hero and store wording, concise version:

> Weather providers: MET Norway + DWD rain % default, no key. NWS no key, US only. Open-Meteo no key, Free only. OpenWeatherMap, WeatherAPI.com, Pirate Weather, and Visual Crossing use your own key.

Do not list provider names without the words **Weather providers** in hero or store copy. Everyday users must not need prior context to know these are weather sources.

## Provider 1: MET Norway + DWD rain percent

### User-facing naming

- Selector label: **MET Norway + DWD rain %**
- Settings help text: **No key. MET Norway forecast, DWD rain chance in Europe.**
- Provider footer when DWD probability is used: **MET Norway · Rain % DWD**
- Provider footer when DWD probability is not used: **MET Norway**
- Attribution in settings, store description, and public docs: **Weather data: MET Norway. Precipitation probability: Deutscher Wetterdienst (DWD), CC BY 4.0, via Bright Sky.**
- Do not expose Bright Sky as a separate selectable provider in version 1.
- Do not call the combined provider MET Norway alone in the selector. That hides the DWD supplement and repeats the rain percent bug in user-facing form.

### Default and region behavior

- Default provider for new installs: **MET Norway + DWD rain %**.
- Existing saved provider selections are preserved on update. Do not silently move a user to the new default.
- Europe: fetch MET main forecast and DWD rain percent supplement.
- Outside Europe: fetch MET main forecast only. Do not call Bright Sky for a location outside the implemented Europe bounding area.
- Outside Europe, use MET `probability_of_precipitation` only when the MET response actually contains it, for example Nordic coverage. Otherwise rain percent is `--`.
- Inside Europe, prefer DWD probability for precip percent fields. If DWD probability is missing, MET probability may be used only when present in the MET response. The footer must then not claim Rain % DWD for that cache.
- Never estimate rain percent from precipitation amount, condition icon, cloud cover, or symbol code.
- Never silently switch to NWS, Open-Meteo, Visual Crossing, or any BYOK provider when MET or DWD fails.

Europe bounding area is an implementation detail to prove with tests. It must include London, Madrid, Paris, Warsaw, Athens, Oslo, Berlin, Amsterdam, Prague, Vienna, Rome, and Lisbon. It must exclude South San Francisco. A bounding box is acceptable for deciding whether to attempt DWD, but station distance and returned probability decide whether DWD data is usable.

### MET Norway request

- Use MET Norway Locationforecast 2.0.
- Preferred endpoint for this provider: `complete`, because compact does not provide all needed fields, including apparent temperature in tested samples.
- Coordinates truncated to maximum 4 decimal places.
- Send an identifying User-Agent with app name and contact or project URL if Connect IQ allows the header. If Connect IQ cannot set it, record that as a device proof risk and test the exact watch request. Do not claim compliance from simulator success.
- Cache MET separately from DWD. Respect MET cache guidance where the platform exposes it. Do not repeat identical MET requests more often than the app refresh setting and provider cache rules allow.
- Required MET fields where present: air temperature, apparent air temperature, relative humidity, dew point, pressure, wind speed, wind direction, wind gust, cloud cover, symbol code, precipitation amount, probability of precipitation, ultraviolet index clear sky, sunrise and sunset if supplied by the selected MET product or derived by existing app logic.
- Feels-like fallback: if apparent temperature is missing, show current temperature as feels-like. This is Christopher's Jan 1, 2027 decision. Do not show `--` for feels-like when current temperature exists.
- Other missing fields show `--` or an error code. Never blank, never invented.

### MET complete versus compact tradeoff

| Choice | Gain | Cost | Decision |
|---|---|---|---|
| MET compact | Smaller payload, about 39.9 KB in Jan 1, 2027 South San Francisco test | Feels-like missing in tested sample, fewer fields | Reject as main endpoint for this provider |
| MET complete | Feels-like present in tested London and South San Francisco samples, more fields, Nordic probability when present | Larger payload, about 62.4 KB in Jan 1, 2027 South San Francisco test, about 56 percent larger than compact | Use, with scanner parsing and device memory proof |

Payload numbers above are test samples, not guarantees. Implementation must measure exact bytes for London, Madrid, Paris, Warsaw, Athens, South San Francisco, and Oslo, in simulator and on the Forerunner 970.

Memory rules:

- Parse with the existing TEXT_PLAIN scanner approach. Do not expand the full JSON into a dictionary on device.
- Extract only fields the app stores. Discard raw payload after parsing.
- Store compact arrays for hourly and daily values. Do not store duplicate provider objects.
- Report peak memory, free memory, response code, payload bytes, parse time if measurable, and cache size for MET complete alone, DWD alone, and MET plus DWD together.
- Simulator pass is not device proof.

### Bright Sky DWD request

Bright Sky is the JSON access layer for DWD open data. Official Bright Sky terms say no API key is required and Bright Sky is free to use for all purposes, with DWD Terms of Use applying to retrieved data.

Request rules:

- Endpoint family: Bright Sky `/weather` hourly records.
- Parameters: latitude, longitude, date, last_date, `max_dist=100000`, timezone handling proved by tests.
- `max_dist=100000` is a hard cap. Reject probability from any source station farther than 100 km.
- Check both main source distance and fallback source distance for probability fields. A nearby main station does not make a distant fallback probability local.
- Prefer `precipitation_probability`, the hourly probability.
- If hourly probability is null, use `precipitation_probability_6h` only as a labeled 6-hour probability.
- Never repeat one 6-hour value across six hourly columns as if each hour had that exact hourly probability.
- Cache DWD separately from MET, with its own timestamp, station distance, probability type, and expiry.
- DWD probability does not need 15-minute refresh. Refresh no more often than needed for MOSMIX updates and app refresh. Implementation must choose and document a cache interval, then prove stale labeling.
- If Bright Sky fails, times out, returns no usable station within 100 km, or returns null probability, keep the MET forecast and show rain percent `--` unless MET probability is present.
- Bright Sky failure must not blank the whole provider, change the selected provider, or trigger a silent fallback provider.
- Do not use Bright Sky as the main forecast in version 1. Tested samples outside Germany often had null relative humidity and no feels-like, UV, or AQI.

### Hourly, Daily, Today, Tomorrow, Graph labeling

Probability type must travel with the data through cache and screens.

| Screen | Hourly probability present | Only 6-hour probability present | No probability |
|---|---|---|---|
| Glance | Blue precip percent | Blue percent with 6h label if space allows, otherwise provider footer or settings note must disclose 6h. Do not present as hourly in docs. | `--` |
| Now | Precip percent for current or next hour | Label `6h` next to percent | `--` |
| Hourly | Each hour shows its hourly percent | Show percent only on the 6-hour block start, or show a labeled 6h band. Other hours show `--` for precip percent. Never copy the value to all six hours. | `--` |
| Daily | Daily precip percent derived from hourly values by documented rule | Daily precip percent may use 6-hour blocks by documented rule, labeled in docs and provider note | `--` |
| Today and Tomorrow | Best window scoring may use hourly probability | Scoring may use 6-hour blocks, but reason text must not claim hour-level dry timing from 6-hour data | Rain scoring unavailable, do not invent dry window |
| Graph | Precip bars by hour | Precip bars only for 6-hour blocks, labeled 6h, or omit bars and label missing hourly precip | No precip bars, label missing |
| Alerts | Rain start and dry alerts may use hourly probability | Do not fire hour-precise rain start or dry alerts from 6-hour probability alone. Label alert unavailable or use condition transition only if separately proved. | No probability alert |

Daily aggregation rule must be written in code comments, private README, and public providers page before upload. Recommended rule: daily precip percent is the maximum probability block in that local day, because users read daily percent as chance of precipitation that day. If implementation chooses another rule, design must approve it before upload.

### Known city evidence to retest

Jan 1, 2027 tests, to be repeated by implementation:

| City | Expected DWD behavior | Required proof |
|---|---|---|
| London | Hourly probability partial, then null. 6-hour probability present. | Hourly columns must not fake hourly values after hourly becomes null. 6h label visible. |
| Madrid | Hourly probability present. Station about 13.5 km in earlier test. | Hourly percent fills. Humidity gap does not affect MET main forecast. |
| Paris | Hourly probability present in earlier test. | Hourly percent fills. |
| Warsaw | Hourly probability null, 6-hour probability present. | 6h fallback labeled. No repeated hourly values. |
| Athens | Local hourly probability missing, distant fallback beyond 100 km in earlier test, 6-hour present. | Distant hourly fallback rejected. Local 6h used or `--`. |
| South San Francisco | Outside Europe. No DWD call. MET rain percent missing in earlier test. | Rain percent `--`, feels-like from MET complete or current temp fallback, no silent NWS switch. |
| Oslo | MET probability may be present. DWD supplement may also return data. | Footer attribution matches actual probability source. |

## Provider 7: Visual Crossing BYOK

### User-facing naming

- Selector label: **Visual Crossing**
- Settings help text: **Your own key. Free and Pro.**
- Key field label: **Your Visual Crossing API key (optional, own key)**
- Provider footer: **Visual Crossing**
- Attribution near weather data, in settings, store description, and public docs: **Weather data provided by Visual Crossing Weather**
- Attribution must be visible where Visual Crossing data is displayed. A credits-only page is not enough. If watch space cannot fit full attribution on every screen, implementation must propose the smallest visible attribution that fits inside the circle on Now and Glance, plus full attribution in settings and store description, and design must approve before upload.

### Access mode

- BYOK only. The user enters their own Visual Crossing API key.
- No embedded developer key.
- No no-key direct-from-watch mode.
- Reason: Visual Crossing no-key access is commercial-use allowed only within shared application-level limits. Distributed applications must not use a separate anonymous allowance for each user, device, or installation. Direct anonymous access from individual installations is for genuinely free, non-commercial applications with prior written approval. Weather To Go has paid Pro, so no-key direct-from-watch is not approved.
- Blank key: selecting Visual Crossing shows a clear error, for example `E01 Add Visual Crossing key`. It must not trap the user, blank all weather, erase the saved selection, or silently switch provider.
- Invalid key, quota exceeded, and network failure need distinct error codes or labels. Never blank or UNKNOWN.

### Legal gate before public paid release

Visual Crossing free plan commercial use is allowed, and the registered free plan is 1,000 records per day. However, official Visual Crossing guidance also says free usage allowances apply to the application as a whole and cannot be increased by having individual users make requests using their own API keys, accounts, or anonymous access, unless the application is entirely free with no revenue model and receives an exemption.

Weather To Go is not entirely free because Pro is paid. Therefore:

- Implementation may build Visual Crossing BYOK for beta and device proof.
- Public paid release must not market Visual Crossing BYOK until one of these is documented:
  1. Written Visual Crossing permission for BYOK in a Free plus paid Pro Garmin app.
  2. A licensed Visual Crossing arrangement that covers this use.
  3. Removal of Visual Crossing from the public paid listing.
- Do not tell users that Visual Crossing BYOK is a way around application-level free allowance limits.
- Store description may list Visual Crossing only after the legal gate is cleared, or must label it beta or planned if Christopher explicitly approves that wording.

This legal gate is blocking for public paid release, not for spec, beta implementation, or Christopher device proof.

### Request shape

Use Visual Crossing Timeline Weather API with `include` and `elements` filtering. A bare request is forbidden because it returns too much data and burns records.

Required request controls:

- Location by latitude and longitude, truncated to a documented precision.
- `unitGroup` set explicitly. Do not rely on default units.
- `include` limited to needed sections, for example current, days, hours, alerts if proved.
- `elements` limited to fields the app stores.
- `contentType=json` unless flat JSON is proved smaller and parser-safe on device.
- Key sent only as the user's own key parameter required by Visual Crossing. Never log the key. Never put the key in docs, screenshots, crash text, or provider footer.
- No extra user-facing limitation settings. Refresh interval, record cap, forecast days, and forecast hours are handled internally within existing app settings.

Candidate elements to prove, not assume:

| Need | Visual Crossing element |
|---|---|
| Current and hourly temp | `temp` |
| Daily high and low | `tempmax`, `tempmin` |
| Feels like | `feelslike`, `feelslikemax`, `feelslikemin` |
| Condition | `conditions`, `icon` |
| Precip percent | `precipprob` |
| Precip amount | `precip`, `precipcover`, `preciptype` |
| Humidity | `humidity` |
| Dew point | `dew` |
| Pressure | `pressure` |
| Wind | `windspeed`, `winddir`, `windgust` |
| Cloud cover | `cloudcover` |
| Visibility | `visibility` |
| UV | `uvindex` |
| Sunrise and sunset | `sunrise`, `sunset`, `sunriseEpoch`, `sunsetEpoch` |
| Moon | `moonphase` |
| Alerts | alerts section if returned for the location and plan |

AQI is not assumed from Visual Crossing Timeline. If AQI is missing, Air screen shows AQI `--` or the existing labeled missing state. Do not fill AQI from another provider silently.

### Record limits and refresh

- Registered free plan: 1,000 records per day.
- Implementation must measure `queryCost` for the exact app-shaped request.
- A forecast request that returns many hourly and daily records may cost more than one record. Do not assume one request equals one record.
- Internal cap: stop Visual Crossing refresh before the user's free allowance is exhausted by Weather To Go alone. Recommended starting cap: maximum 200 Visual Crossing records per day from Weather To Go unless measured query cost proves a lower request count is needed. This cap is internal, not a new setting.
- Refresh interval uses existing app refresh setting, but Visual Crossing fetch must also respect record cap and cache age.
- Places, Provider Consensus, alerts refresh, and manual refresh all count toward the same internal cap.
- If cap is reached, keep cached data with age label and show quota error code on refresh. Do not silently switch provider.
- If the user has a paid Visual Crossing plan, the app still uses the same internal cap in version 1 unless Christopher approves a separate setting later.

## Settings order and save proof

Provider settings order at top of settings, after any production Unlock Pro section:

1. Provider
2. Your OWM API key (optional, own key)
3. Use OpenWeather One Call API
4. Your WeatherAPI.com API key (optional, own key)
5. Your Pirate Weather API key (optional, own key)
6. Your Visual Crossing API key (optional, own key)
7. Use Pro on or off, where production entitlement exists
8. Remaining settings

Rules:

- Provider selector default: MET Norway + DWD rain %.
- Blank alphaNumeric key fields must save successfully.
- Paste and save each key field, reopen settings, confirm value persisted without exposing the value in screenshots or logs.
- Change an unrelated setting after key save, save again, reopen, confirm provider and keys persist.
- Whole-form save and reopen proof is required in simulator and on Christopher's 970.
- AlphaNumeric risk: blank fields may render label only on Android, and some characters may be rejected. Test realistic key characters for OWM, WeatherAPI.com, Pirate Weather, and Visual Crossing. If a key cannot be pasted or saved, that provider is not done.
- Settings count and schema size must be recounted after adding Visual Crossing. Do not reuse old settings counts.

## Acceptance tests

Implementation is not done until all items pass or Christopher waives a named item in writing.

### Provider and city tests

- London: MET main forecast, DWD hourly partial, DWD 6h fallback labeled, no fake hourly repeat.
- Madrid: MET main forecast, DWD hourly probability fills.
- Paris: MET main forecast, DWD hourly probability fills.
- Warsaw: DWD hourly null, 6h fallback labeled.
- Athens: distant DWD hourly fallback rejected over 100 km, local 6h or `--`.
- South San Francisco: no DWD call, MET only, rain percent `--` if MET probability absent, no silent NWS switch.
- Oslo: probability source attribution matches actual source.
- Visual Crossing blank key: clear E01 style error, selection preserved, no trap.
- Visual Crossing valid own key: current, hourly, daily, precipprob, feelslike, humidity, dew, uvindex, visibility, pressure, sunrise, sunset populate where returned.
- Visual Crossing invalid key and quota exceeded: distinct error, cached data age labeled, no silent switch.

### Screen tests

For MET + DWD and Visual Crossing, check Glance, Now, Today, Tomorrow, Hourly, Daily, Graph, Air and UV, Custom, Alerts, Unlock Pro where shown.

- No text overlap.
- No text outside watch face circle.
- Blue only for precip chance percent.
- 6h label visible wherever 6-hour probability is shown as a value.
- Feels-like fallback to current temp when apparent temperature missing.
- Missing AQI, UV, humidity, dew point, visibility, pressure, sunrise, sunset, or alerts show labeled missing state, not blank.
- Provider footer matches actual data source.
- Attribution visible for MET Norway, DWD, and Visual Crossing as required.

### Payload, parser, and device tests

- Exact payload bytes for MET complete, Bright Sky DWD, and Visual Crossing app-shaped requests for each test city.
- TEXT_PLAIN acceptance on device, not only simulator.
- Response codes recorded for success, blank key, invalid key, quota, timeout, too large, out of memory, and content type failure.
- Peak memory and free memory recorded.
- Settings whole-form save and reopen on device.
- Simulator screenshots for same screens, moods, and seed data as approved photos, with diff list.
- Forerunner 970 device proof by Christopher or device photo.
- All app-page photos shown to Christopher before any upload approval request. Unique listing set only: Hero, Cover, Preview 01 Free, Preview 02 Pro, Preview 03 Moods, unless Christopher changes the set.
- No upload without Christopher explicit approval after photo review.

## Documentation sync

Before implementation is reported done, sync:

- This spec.
- `SPEC.md`
- `providers.html`
- `settings.html`
- `STORE-DESCRIPTION.md`
- Private implementation README and checklist.
- Hero and preview wording.
- Store listing provider list and attribution.

Docs must not claim Visual Crossing is live in the uploaded beta until implementation and device proof pass. Docs must not claim DWD rain percent is hourly everywhere in Europe.

## Official sources checked Jan 1, 2027

- Bright Sky: https://brightsky.dev/
- Bright Sky documentation: https://brightsky.dev/docs/
- DWD open data and terms entry point from Bright Sky: https://www.dwd.de/
- MET Norway Locationforecast documentation: https://api.met.no/weatherapi/locationforecast/2.0/documentation
- MET Norway Locationforecast data model: https://api.met.no/doc/locationforecast/datamodel
- Visual Crossing no-key documentation: https://www.visualcrossing.com/resources/documentation/weather-api/free-weather-api-no-key/
- Visual Crossing free plan use guidance: https://www.visualcrossing.com/resources/documentation/what-can-i-do-with-the-visual-crossing-weather-free-plan/
- Visual Crossing pricing: https://www.visualcrossing.com/weather-data-pricing/
- Visual Crossing Weather API overview: https://www.visualcrossing.com/weather-api/

## Open questions

Blocking for public paid release only:

1. Visual Crossing written permission or licensed arrangement for BYOK in a Free plus paid Pro app.
2. Open-Meteo legal gate already tracked separately. This spec does not clear it.

Not blocking spec or beta implementation:

1. Exact Europe bounding area for attempting DWD, to be proved by city tests.
2. Exact DWD cache interval, to be chosen by implementation and documented before upload.
3. Exact Visual Crossing internal record cap after measured `queryCost`.
