# Weather To Go Gap 9: Condition Normalization

Status: approved target Jan 1, 2027. Implementation/proof owed; not claimed live.
Date: Jan 1, 2027.
Scope: Open-Meteo, MET Norway, DWD through Bright Sky, NWS, OpenWeatherMap free and One Call, Pirate Weather.

## Conclusion

Current app is **partly normalized, not fully normalized**.

- Providers are mostly converted into OpenWeatherMap-like numeric `condId` values. Icon scene, background scene, wet/dry logic, and user-alert matching mostly read that numeric id.
- The displayed condition word is not always derived from that id. OpenWeatherMap uses provider `description`; NWS uses raw `shortForecast`; Pirate current uses provider `summary` when present. Same canonical id can therefore show different words by provider, and word can disagree with icon/background.
- Unknown or missing condition defaults to Cloudy or Overcast in several paths, not N/A.
- Some provider distinctions are lost inconsistently: Pirate sleet and wind, Open-Meteo freezing drizzle and thunder with hail, MET thunder precipitation type, NWS mixed rain/snow.
- Precip percent can override condition in current logic: `wetEntry` treats precip percent 50 or more as wet, and Today/Tomorrow `condWord` returns Rain at precip percent 50 or more even when condition is dry.
- Day/night handling is inconsistent: MET polar twilight becomes day, Pirate current `isDay` is always 1 in inspected code, Open-Meteo missing `is_day` defaults day, OpenWeatherMap missing icon defaults day.

Proposal: one canonical Weather To Go condition per period drives word, icon, background, Today, Tomorrow, Custom condition, Provider Consensus condition votes, and user-configured alert matching. Provider text never overrides canonical word/icon/background/alert semantics.

## Canonical Weather To Go conditions proposed

| Canonical id | Word shown | Icon | Background scene | Wet/dry/alert semantics |
|---|---|---|---|---|
| `CLEAR` | Clear | Sun day, moon night | Clear day/night | Dry, clear alert |
| `MOSTLY_CLEAR` | Mostly clear | Sun/moon with small cloud | Clear day/night or broken-cloud scene by day/night | Dry, clear alert |
| `PARTLY_CLOUDY` | Partly cloudy | Sun/moon with cloud | Broken clouds | Dry, cloudy alert |
| `MOSTLY_CLOUDY` | Mostly cloudy | Cloud with small sun/moon gap | Broken clouds | Dry, cloudy alert |
| `OVERCAST` | Overcast | Full cloud | Overcast/fog grey | Dry, cloudy and overcast alert |
| `FOG` | Fog | Cloud with fog lines | Overcast/fog grey | Dry for precip, fog alert |
| `MIST` | Mist | Cloud with light fog lines | Overcast/fog grey | Dry for precip, fog alert |
| `HAZE` | Haze | Cloud with haze lines | Haze scene | Dry for precip, fog/haze alert |
| `SMOKE_DUST_ASH` | Smoke/dust/ash wording must be one fixed word: **Hazy air** proposed | Cloud with haze lines | Haze scene | Dry for precip, fog/haze alert. Provider-only smoke, dust, sand, ash distinction collapsed, see below |
| `WINDY` | Windy | Wind lines, cloud optional | Broken clouds or clear by day/night | Dry, no precip alert |
| `DRIZZLE` | Drizzle | Cloud with fine drops | Rain | Wet, rain alert |
| `FREEZING_DRIZZLE` | Freezing drizzle | Cloud with fine drops and ice mark | Rain | Wet, rain and freezing alert |
| `RAIN` | Rain | Cloud with rain | Rain | Wet, rain alert |
| `RAIN_SHOWERS` | Rain showers | Cloud with shower drops, sun/moon optional | Rain | Wet, rain alert |
| `FREEZING_RAIN` | Freezing rain | Cloud with rain and ice mark | Rain | Wet, rain and freezing alert |
| `SLEET_MIXED` | Sleet | Cloud with rain/snow mix | Snow or rain scene: snow scene proposed | Wet, snow and rain alert |
| `SNOW` | Snow | Cloud with snow | Snow | Wet, snow alert |
| `SNOW_SHOWERS` | Snow showers | Cloud with snow showers | Snow | Wet, snow alert |
| `HAIL` | Hail | Cloud with hail dots | Thunderstorm or rain scene: thunderstorm scene proposed | Wet, hail alert |
| `THUNDERSTORM` | Thunderstorm | Cloud with lightning | Thunderstorm | Wet, thunderstorm alert |
| `THUNDER_HAIL` | Thunderstorm, hail | Cloud with lightning and hail dots | Thunderstorm | Wet, thunderstorm and hail alert |
| `PRECIP` | Precipitation | Cloud with mixed drops | Rain | Wet, rain alert. Only for provider generic precipitation with unknown type |
| `SQUALL` | Squall | Wind lines with cloud | Thunderstorm | Dry for precip unless provider also gives precip condition, severe-wind alert if added |
| `TORNADO` | Tornado | Funnel | Thunderstorm | Severe alert if added, not dry |
| `NA` | N/A | Neutral dash/cloud outline | Neutral scene, Free black unchanged | No wet/dry vote, no condition alert match |

Notes:

- Intensity light/moderate/heavy/violent/extreme collapses into the canonical condition above. Reason: watch word/icon/background/alert action is same; intensity can remain in precip amount/percent fields, not condition word. Freezing, hail, thunder, sleet/mixed, shower versus steady rain/snow are preserved because user action and alert meaning differ.
- `SMOKE_DUST_ASH` fixed word is a design decision needing Christopher approval. Alternative is separate canonical Smoke, Dust, Ash. Providers: only OpenWeatherMap distinguishes all three in verified tables; Pirate expanded distinguishes smoke/haze; NWS text may distinguish. Collapsing avoids three rare icon/background states, but loses health-relevant smoke wording.
- Squall/tornado alert rules do not exist in current alert rule set. Canonical ids preserve them so they are never shown as Haze or Dry. Adding user alert types is separate approval.

## Global rules proposed

1. Authoritative field per provider:
   - Open-Meteo: `weather_code`; `is_day` only day/night.
   - MET Norway: `symbol_code` base; `_day`, `_night`, `_polartwilight` only day/night state.
   - Bright Sky: `condition` for precip/fog/hail/thunder; `icon` only to resolve `dry` into Clear/Partly cloudy/Overcast/Windy and day/night. In MET Norway + DWD provider, Bright Sky condition/icon do **not** override MET condition; DWD through Bright Sky supplements precip percent only.
   - NWS: `shortForecast` pattern mapping below. Official schema has no closed enum; `icon` is deprecated URI string, do not parse it as authoritative condition.
   - OpenWeatherMap: first `weather[0].id` is primary; `icon` suffix `d`/`n` only day/night; `main` and `description` do not override.
   - Pirate Weather: `icon`; `summary` is human-readable text and does not override. Current request does not send `icon=pirate`, so default icon set is authoritative unless Christopher approves expanded set.
2. Unknown, missing, null, empty, future unmapped code/value, Pirate `none`: `NA`, word N/A, neutral icon/background, no wet/dry vote, no condition alert match. Never default Cloudy, Overcast, Clear, or Dry.
3. Precip percent and precip amount never override canonical condition. Cloudy with 80% precip chance remains Cloudy/Overcast as mapped, with blue 80% shown separately. Rain with 0% precip percent remains Rain. Best Window/dry-time may use precip percent as its own criterion, but must not rename condition to Rain or Dry.
4. Day/night changes icon variant and background only, not canonical word. Polar twilight is its own day/night state: proposed icon/background use night variant with twilight/sunset scene only if design approves; never silently treat as ordinary day.
5. Daily condition aggregation must use canonical ids with explicit priority, not first wet entry only. Proposed priority for a day summary: Tornado, Thunder hail, Thunderstorm, Hail, Freezing rain/drizzle, Sleet, Snow/showers, Rain/showers, Drizzle, Precip, Fog/mist/haze/smoke-dust-ash, Squall/windy, Overcast, Mostly cloudy, Partly cloudy, Mostly clear, Clear, N/A. Duration weighting is unresolved design choice; priority-only can make one thunder hour label whole day.
6. Provider Consensus condition votes use canonical id only, same location and valid time. N/A excluded from condition vote denominator.

## Open-Meteo: 29 WMO weather_code values

Official source: https://open-meteo.com/en/docs
Evidence: WMO Weather interpretation codes table lists 29 codes. API returns numeric codes only; client maps descriptions. Codes 96 and 99 only reported by models with explicit hail forecast such as DWD ICON or UKMO; other models report 95 and 97 for thunderstorms. Day/night separate `is_day` already requested current and hourly in code.

| weather_code | Official description | Canonical |
|---:|---|---|
| 0 | Clear sky | CLEAR |
| 1 | Mainly clear | MOSTLY_CLEAR |
| 2 | Partly cloudy | PARTLY_CLOUDY |
| 3 | Overcast | OVERCAST |
| 45 | Fog | FOG |
| 48 | Depositing rime fog | FOG |
| 51 | Light drizzle | DRIZZLE |
| 53 | Moderate drizzle | DRIZZLE |
| 55 | Dense drizzle | DRIZZLE |
| 56 | Light freezing drizzle | FREEZING_DRIZZLE |
| 57 | Dense freezing drizzle | FREEZING_DRIZZLE |
| 61 | Slight rain | RAIN |
| 63 | Moderate rain | RAIN |
| 65 | Heavy rain | RAIN |
| 66 | Light freezing rain | FREEZING_RAIN |
| 67 | Heavy freezing rain | FREEZING_RAIN |
| 71 | Slight snowfall | SNOW |
| 73 | Moderate snowfall | SNOW |
| 75 | Heavy snowfall | SNOW |
| 77 | Snow grains | SNOW |
| 80 | Slight rain showers | RAIN_SHOWERS |
| 81 | Moderate rain showers | RAIN_SHOWERS |
| 82 | Violent rain showers | RAIN_SHOWERS |
| 85 | Slight snow showers | SNOW_SHOWERS |
| 86 | Heavy snow showers | SNOW_SHOWERS |
| 95 | Thunderstorm | THUNDERSTORM |
| 96 | Thunderstorm with slight hail | THUNDER_HAIL |
| 97 | Heavy thunderstorm | THUNDERSTORM |
| 99 | Thunderstorm with heavy hail | THUNDER_HAIL |

Unknown code: NA. Missing code: NA, not code 3.

## MET Norway: 41 base symbol_code values, 83 returned strings calculated

Official sources:
- https://api.met.no/doc/locationforecast/FAQ
- https://github.com/metno/weathericons/
- https://github.com/metno/weathericons/blob/main/weather/legend.csv
- https://nrkno.github.io/yr-weather-symbols/

Evidence: MET FAQ points symbol meanings/icons to Weathericons repo. Raw legend.csv opened this run has header plus 41 symbol rows. Legend `Variants` flag: 21 bases have variants, 20 do not. Yr symbols page shows day/night/polartwilight variants for variant bases. Calculated returned `symbol_code` strings: 21 x 3 + 20 = 83. This calculation must be rechecked against live Locationforecast payloads before implementation, because legend flag alone does not prove every variant is emitted for every location/time.

Official spelling preserved: `lightssleetshowersandthunder` and `lightssnowshowersandthunder` have double s. In raw legend, `lightssleetshowersandthunder ` also appeared with trailing space in extraction; implementation must trim whitespace before matching and test both spellings. Do not silently correct to single s only.

Variant bases return base plus `_day`, `_night`, or `_polartwilight`. Non-variant bases return base only; day/night must come from time/sunrise/sunset or remain unknown, not default day.

| Base symbol_code | Official English | Variants | Canonical |
|---|---|---:|---|
| clearsky | Clear sky | day/night/polartwilight | CLEAR |
| fair | Fair | day/night/polartwilight | MOSTLY_CLEAR |
| partlycloudy | Partly cloudy | day/night/polartwilight | PARTLY_CLOUDY |
| cloudy | Cloudy | none | OVERCAST |
| lightrainshowers | Light rain showers | day/night/polartwilight | RAIN_SHOWERS |
| rainshowers | Rain showers | day/night/polartwilight | RAIN_SHOWERS |
| heavyrainshowers | Heavy rain showers | day/night/polartwilight | RAIN_SHOWERS |
| lightrainshowersandthunder | Light rain showers and thunder | day/night/polartwilight | THUNDERSTORM |
| rainshowersandthunder | Rain showers and thunder | day/night/polartwilight | THUNDERSTORM |
| heavyrainshowersandthunder | Heavy rain showers and thunder | day/night/polartwilight | THUNDERSTORM |
| lightsleetshowers | Light sleet showers | day/night/polartwilight | SLEET_MIXED |
| sleetshowers | Sleet showers | day/night/polartwilight | SLEET_MIXED |
| heavysleetshowers | Heavy sleet showers | day/night/polartwilight | SLEET_MIXED |
| lightssleetshowersandthunder | Light sleet showers and thunder | day/night/polartwilight | THUNDERSTORM |
| sleetshowersandthunder | Sleet showers and thunder | day/night/polartwilight | THUNDERSTORM |
| heavysleetshowersandthunder | Heavy sleet showers and thunder | day/night/polartwilight | THUNDERSTORM |
| lightsnowshowers | Light snow showers | day/night/polartwilight | SNOW_SHOWERS |
| snowshowers | Snow showers | day/night/polartwilight | SNOW_SHOWERS |
| heavysnowshowers | Heavy snow showers | day/night/polartwilight | SNOW_SHOWERS |
| lightssnowshowersandthunder | Light snow showers and thunder | day/night/polartwilight | THUNDERSTORM |
| snowshowersandthunder | Snow showers and thunder | day/night/polartwilight | THUNDERSTORM |
| heavysnowshowersandthunder | Heavy snow showers and thunder | day/night/polartwilight | THUNDERSTORM |
| lightrain | Light rain | none | RAIN |
| rain | Rain | none | RAIN |
| heavyrain | Heavy rain | none | RAIN |
| lightrainandthunder | Light rain and thunder | none | THUNDERSTORM |
| rainandthunder | Rain and thunder | none | THUNDERSTORM |
| heavyrainandthunder | Heavy rain and thunder | none | THUNDERSTORM |
| lightsleet | Light sleet | none | SLEET_MIXED |
| sleet | Sleet | none | SLEET_MIXED |
| heavysleet | Heavy sleet | none | SLEET_MIXED |
| lightsleetandthunder | Light sleet and thunder | none | THUNDERSTORM |
| sleetandthunder | Sleet and thunder | none | THUNDERSTORM |
| heavysleetandthunder | Heavy sleet and thunder | none | THUNDERSTORM |
| lightsnow | Light snow | none | SNOW |
| snow | Snow | none | SNOW |
| heavysnow | Heavy snow | none | SNOW |
| lightsnowandthunder | Light snow and thunder | none | THUNDERSTORM |
| snowandthunder | Snow and thunder | none | THUNDERSTORM |
| heavysnowandthunder | Heavy snow and thunder | none | THUNDERSTORM |
| fog | Fog | none | FOG |

MET `cloudy` maps OVERCAST, not MOSTLY_CLOUDY, because MET has fair/partlycloudy/cloudy as its cloud ladder and no separate overcast base in legend. Word must then be Overcast for consistency. This is a design choice to approve: alternative canonical MOSTLY_CLOUDY would make MET cloudy differ from Open-Meteo overcast and Pirate cloudy.

Thunder with rain/sleet/snow collapses precip type into THUNDERSTORM. Reason: thunder alert and background dominate; precip percent/amount still shown. Snow/sleet thunder distinction lost.

## DWD through Bright Sky: 7 condition values, 12 icon values

Official sources:
- https://brightsky.dev/docs
- https://api.brightsky.dev/openapi.json
- https://github.com/jdemaeyer/brightsky

Evidence: Bright Sky official OpenAPI schema opened this run defines `condition` enum exactly `dry, fog, rain, sleet, snow, hail, thunderstorm`, nullable. It defines `icon` enum exactly `clear-day, clear-night, partly-cloudy-day, partly-cloudy-night, cloudy, fog, wind, rain, sleet, snow, hail, thunderstorm`, nullable. Schema says both fields are calculated best effort from raw DWD fields, not taken as-is, and not all values available for all source types.

Important architecture rule: in MET Norway + DWD provider, MET symbol is main condition. Bright Sky condition/icon must not override MET condition. Table below is for completeness, tests, and any future standalone Bright Sky use only.

| Bright Sky condition | Canonical if used alone | Note |
|---|---|---|
| dry | Resolve from icon below; if icon missing/unknown, NA | Dry alone does not distinguish clear/partly/overcast/wind |
| fog | FOG |  |
| rain | RAIN | No shower/drizzle/freezing distinction |
| sleet | SLEET_MIXED |  |
| snow | SNOW | No shower distinction |
| hail | HAIL |  |
| thunderstorm | THUNDERSTORM |  |
| null/missing/unknown | NA |  |

| Bright Sky icon | Canonical if used alone | Day/night |
|---|---|---|
| clear-day | CLEAR | day |
| clear-night | CLEAR | night |
| partly-cloudy-day | PARTLY_CLOUDY | day |
| partly-cloudy-night | PARTLY_CLOUDY | night |
| cloudy | OVERCAST | from time/sun, else unknown |
| fog | FOG | from time/sun, else unknown |
| wind | WINDY | from time/sun, else unknown |
| rain | RAIN | from time/sun, else unknown |
| sleet | SLEET_MIXED | from time/sun, else unknown |
| snow | SNOW | from time/sun, else unknown |
| hail | HAIL | from time/sun, else unknown |
| thunderstorm | THUNDERSTORM | from time/sun, else unknown |
| null/missing/unknown | NA | unknown |

Mismatch rule if ever standalone: precip/fog/hail/thunder `condition` wins over dry/cloud icon. Example condition rain + icon clear-day = RAIN. Condition dry + icon rain = RAIN, because icon is more specific and dry is generic; log/test as provider mismatch. Condition dry + icon wind = WINDY. Condition fog + icon wind = FOG.


## NWS: no closed official condition/icon list in schema

Official sources:
- https://www.weather.gov/documentation/services-web-api
- https://api.weather.gov/openapi.json

Evidence: NWS docs say points endpoint returns `forecast` for 12-hour periods and `forecastHourly` for hourly periods over next seven days, grid resolution about 2.5 km, User-Agent required. Official OpenAPI schema opened this run defines forecast period `shortForecast` as type string, description "A brief textual forecast summary for the period", with no enum. It defines `icon` as type string, format uri, deprecated true, description "A link to an icon representing the forecast summary", with no enum. Icon path parameters in schema are also plain strings with no enum, and icon services are deprecated.

Conclusion: **NWS has no closed official condition/icon vocabulary in the official docs/schema checked.** Do not claim exhaustive NWS list. Map `shortForecast` by ordered patterns, unknown to NA. Do not parse deprecated icon URL as authoritative.

Live payload limitation this run: browser text fetch of an NWS hourly gridpoint URL returned HTTP 403, consistent with User-Agent requirement for text fetch. It was not retried through another route. Prior Jan 1, 2027 live tests in design context verified forecastHourly periods include temperature, condition text/icon, precip probability, dew point, humidity, wind speed text/direction, detailed forecast, daytime flag. Observed pattern table below is therefore pattern mapping, not exhaustive vocabulary.

Pattern order matters. Match case-insensitive substrings in this order; first match wins. Chance/slight/likely/possible wording does not change canonical condition; precip percent remains separate blue field. This preserves provider forecast condition while avoiding precip percent override.

| Priority | shortForecast pattern contains | Canonical | Note |
|---:|---|---|---|
| 1 | tornado | TORNADO |  |
| 2 | hurricane, tropical storm | SQUALL | Unresolved: no verified canonical tropical condition proposed; do not label Tornado |
| 3 | thunder | THUNDERSTORM | Includes thunderstorms, thunder showers |
| 4 | freezing rain | FREEZING_RAIN | Before rain/snow |
| 5 | freezing drizzle | FREEZING_DRIZZLE | Before drizzle |
| 6 | rain and snow, snow and rain, rain/snow, wintry mix, mixed precip | SLEET_MIXED | Before snow/rain |
| 7 | sleet, ice pellets | SLEET_MIXED |  |
| 8 | hail | HAIL | If thunder also present, priority 3 already chose THUNDERSTORM; thunder+hail text pattern unresolved |
| 9 | blizzard, snow showers, snow shower, flurries | SNOW_SHOWERS for showers/flurries; SNOW for blizzard | Blizzard wind distinction collapsed to SNOW, unresolved |
| 10 | snow | SNOW |  |
| 11 | rain showers, rain shower, showers | RAIN_SHOWERS | Plain showers assumed rain only if no snow/sleet/thunder above; unresolved |
| 12 | drizzle | DRIZZLE |  |
| 13 | rain | RAIN |  |
| 14 | fog | FOG | Includes patchy fog, areas of fog |
| 15 | mist | MIST |  |
| 16 | smoke, dust, ash, sand | SMOKE_DUST_ASH |  |
| 17 | haze | HAZE |  |
| 18 | windy, breezy, blustery | WINDY | Only if no precip/fog/sky condition above; NWS text often combines sky plus wind, unresolved |
| 19 | overcast | OVERCAST |  |
| 20 | mostly cloudy | MOSTLY_CLOUDY | Before cloudy |
| 21 | partly cloudy, partly sunny | PARTLY_CLOUDY |  |
| 22 | mostly sunny, mostly clear | MOSTLY_CLEAR | Before sunny/clear |
| 23 | sunny, clear | CLEAR |  |
| 24 | cloudy | OVERCAST | NWS cloudy alone treated overcast for consistency with MET/Pirate cloudy; design choice |
| 25 | hot, cold, warm, cool only | NA | Temperature words are not condition |
| 26 | anything else, missing, empty | NA | Never Cloudy default |

NWS icon codes from third-party lists were not used as proof and are not mapped here. If implementation later samples live forecastHourly icon URLs with approved User-Agent, it may add an observed-code appendix, labeled observed and non-exhaustive, but canonical condition must still come from shortForecast pattern unless Christopher approves icon parsing despite deprecation.

## OpenWeatherMap free and One Call: 55 condition ids, 9 icon families

Official source: https://m.openweathermap.org/api/weather-conditions?collection=reference

Evidence: official table opened this run lists 55 ids. Note says more than one weather condition can occur and first weather condition in API response is primary. Icon list has 9 families with day/night suffix: 01 clear sky, 02 few clouds, 03 scattered clouds, 04 broken clouds, 09 shower rain, 10 rain, 11 thunderstorm, 13 snow, 50 mist. Free and One Call use same weather id/main/description/icon structure in prior verified docs; implementation must still test both payload shapes.

Day/night: icon suffix `d` day, `n` night. Missing/unknown suffix: day/night unknown, not default day. Icon family does not override id. Example id 511 freezing rain has snow icon 13d in official table; canonical is FREEZING_RAIN, not SNOW.

| id | main | Official description | Icon family | Canonical |
|---:|---|---|---|---|
| 200 | Thunderstorm | thunderstorm with light rain | 11 | THUNDERSTORM |
| 201 | Thunderstorm | thunderstorm with rain | 11 | THUNDERSTORM |
| 202 | Thunderstorm | thunderstorm with heavy rain | 11 | THUNDERSTORM |
| 210 | Thunderstorm | light thunderstorm | 11 | THUNDERSTORM |
| 211 | Thunderstorm | thunderstorm | 11 | THUNDERSTORM |
| 212 | Thunderstorm | heavy thunderstorm | 11 | THUNDERSTORM |
| 221 | Thunderstorm | ragged thunderstorm | 11 | THUNDERSTORM |
| 230 | Thunderstorm | thunderstorm with light drizzle | 11 | THUNDERSTORM |
| 231 | Thunderstorm | thunderstorm with drizzle | 11 | THUNDERSTORM |
| 232 | Thunderstorm | thunderstorm with heavy drizzle | 11 | THUNDERSTORM |
| 300 | Drizzle | light intensity drizzle | 09 | DRIZZLE |
| 301 | Drizzle | drizzle | 09 | DRIZZLE |
| 302 | Drizzle | heavy intensity drizzle | 09 | DRIZZLE |
| 310 | Drizzle | light intensity drizzle rain | 09 | DRIZZLE |
| 311 | Drizzle | drizzle rain | 09 | DRIZZLE |
| 312 | Drizzle | heavy intensity drizzle rain | 09 | DRIZZLE |
| 313 | Drizzle | shower rain and drizzle | 09 | RAIN_SHOWERS |
| 314 | Drizzle | heavy shower rain and drizzle | 09 | RAIN_SHOWERS |
| 321 | Drizzle | shower drizzle | 09 | DRIZZLE |
| 500 | Rain | light rain | 10 | RAIN |
| 501 | Rain | moderate rain | 10 | RAIN |
| 502 | Rain | heavy intensity rain | 10 | RAIN |
| 503 | Rain | very heavy rain | 10 | RAIN |
| 504 | Rain | extreme rain | 10 | RAIN |
| 511 | Rain | freezing rain | 13 | FREEZING_RAIN |
| 520 | Rain | light intensity shower rain | 09 | RAIN_SHOWERS |
| 521 | Rain | shower rain | 09 | RAIN_SHOWERS |
| 522 | Rain | heavy intensity shower rain | 09 | RAIN_SHOWERS |
| 531 | Rain | ragged shower rain | 09 | RAIN_SHOWERS |
| 600 | Snow | light snow | 13 | SNOW |
| 601 | Snow | snow | 13 | SNOW |
| 602 | Snow | heavy snow | 13 | SNOW |
| 611 | Snow | sleet | 13 | SLEET_MIXED |
| 612 | Snow | light shower sleet | 13 | SLEET_MIXED |
| 613 | Snow | shower sleet | 13 | SLEET_MIXED |
| 615 | Snow | light rain and snow | 13 | SLEET_MIXED |
| 616 | Snow | rain and snow | 13 | SLEET_MIXED |
| 620 | Snow | light shower snow | 13 | SNOW_SHOWERS |
| 621 | Snow | shower snow | 13 | SNOW_SHOWERS |
| 622 | Snow | heavy shower snow | 13 | SNOW_SHOWERS |
| 701 | Mist | mist | 50 | MIST |
| 711 | Smoke | smoke | 50 | SMOKE_DUST_ASH |
| 721 | Haze | haze | 50 | HAZE |
| 731 | Dust | sand/dust whirls | 50 | SMOKE_DUST_ASH |
| 741 | Fog | fog | 50 | FOG |
| 751 | Sand | sand | 50 | SMOKE_DUST_ASH |
| 761 | Dust | dust | 50 | SMOKE_DUST_ASH |
| 762 | Ash | volcanic ash | 50 | SMOKE_DUST_ASH |
| 771 | Squall | squalls | 50 | SQUALL |
| 781 | Tornado | tornado | 50 | TORNADO |
| 800 | Clear | clear sky | 01 | CLEAR |
| 801 | Clouds | few clouds: 11-25% | 02 | MOSTLY_CLEAR |
| 802 | Clouds | scattered clouds: 25-50% | 03 | PARTLY_CLOUDY |
| 803 | Clouds | broken clouds: 51-84% | 04 | MOSTLY_CLOUDY |
| 804 | Clouds | overcast clouds: 85-100% | 04 | OVERCAST |

Unknown id: NA. Missing weather array/id: NA. Secondary weather conditions ignored for canonical condition because official note says first is primary; if secondary is tornado/thunder/hail while primary is rain, that is provider mismatch example to test, not silently promote without approval.

## Pirate Weather: 11 default icons plus none, 30 expanded icons

Official source: http://docs.pirateweather.net/en/dev/API/data-blocks/

Evidence: official docs opened this run list default icon values `clear-day, clear-night, thunderstorm, rain, snow, sleet, wind, fog, cloudy, partly-cloudy-day, partly-cloudy-night`, may include `hail` in future, rare `none` means Not Available. Expanded `icon=pirate` adds 30 values listed below. Docs say smoke and haze may move to default set in future. Summary is human-readable text; docs point to translations repository Appendix A for possible summary values. Canonical condition must come from icon, not summary.

Current code request inspected: `OwmService.mc:585-593` sends units si, extend hourly, version 2, aqiunits us, exclude flags,summary. It does not send `icon=pirate`. Expanded table is therefore future-proofing only unless Christopher approves adopting expanded icons.

Pirate icon semantics from official docs: currently/hourly precip icon if probability at least 25% and amount thresholds met; ice/freezing rain shown as sleet in default set; mixed shown as sleet unless expanded icons; thunderstorm replaces precip icon when stability score high enough or lightning rule for currently; default smoke/mist/haze use fog icon; wind icon at wind speed at least 6.7056 m/s if no higher-priority condition; cloudy cloud cover greater than 87.5%; partly cloudy greater than 37.5% and at most 87.5%; clear at most 37.5%.

| Default icon | Canonical | Day/night |
|---|---|---|
| clear-day | CLEAR | day |
| clear-night | CLEAR | night |
| thunderstorm | THUNDERSTORM | from time/sun, else unknown |
| rain | RAIN | from time/sun, else unknown |
| snow | SNOW | from time/sun, else unknown |
| sleet | SLEET_MIXED | from time/sun, else unknown. Default sleet may mean ice/freezing rain or mixed per docs |
| wind | WINDY | from time/sun, else unknown |
| fog | FOG | from time/sun, else unknown. Default fog may include smoke/mist/haze per docs |
| cloudy | OVERCAST | from time/sun, else unknown |
| partly-cloudy-day | PARTLY_CLOUDY | day |
| partly-cloudy-night | PARTLY_CLOUDY | night |
| none | NA | unknown |
| hail | HAIL | Future only per docs; map if received, do not claim current default |
| missing/unknown | NA | unknown |

Expanded `icon=pirate` additional values, only if adopted:

| Expanded icon | Canonical | Day/night / note |
|---|---|---|
| mostly-clear-day | MOSTLY_CLEAR | day |
| mostly-clear-night | MOSTLY_CLEAR | night |
| mostly-cloudy-day | MOSTLY_CLOUDY | day |
| mostly-cloudy-night | MOSTLY_CLOUDY | night |
| possible-rain-day | NA | Possible is not Rain; precip percent shown separately. Unresolved design choice |
| possible-rain-night | NA | Possible is not Rain |
| possible-snow-day | NA | Possible is not Snow |
| possible-snow-night | NA | Possible is not Snow |
| possible-sleet-day | NA | Possible is not Sleet |
| possible-sleet-night | NA | Possible is not Sleet |
| possible-precipitation-day | NA | Possible is not Precipitation |
| possible-precipitation-night | NA | Possible is not Precipitation |
| possible-thunderstorm-day | NA | Possible is not Thunderstorm |
| possible-thunderstorm-night | NA | Possible is not Thunderstorm |
| precipitation | PRECIP | Generic type unknown |
| drizzle | DRIZZLE |  |
| light-rain | RAIN | Intensity collapsed |
| heavy-rain | RAIN | Intensity collapsed |
| flurries | SNOW_SHOWERS |  |
| light-snow | SNOW | Intensity collapsed |
| heavy-snow | SNOW | Intensity collapsed |
| very-light-sleet | SLEET_MIXED | Intensity collapsed |
| light-sleet | SLEET_MIXED | Intensity collapsed |
| heavy-sleet | SLEET_MIXED | Intensity collapsed |
| breezy | WINDY | Intensity collapsed |
| dangerous-wind | WINDY | Intensity collapsed; severe wording lost, unresolved |
| mist | MIST |  |
| haze | HAZE |  |
| smoke | SMOKE_DUST_ASH |  |
| mixed | SLEET_MIXED |  |


## Current code audit

Files inspected Jan 1, 2027:
- `~/workspace/owm-weather-970/source/Wx.mc`
- `~/workspace/owm-weather-970/source/OwmService.mc`
- `~/workspace/owm-weather-970/source/Views.mc` for icon and Today/Tomorrow word logic

### What is already normalized

- Storage shape uses numeric condId in current, hourly, daily entries: `Wx.mc:9-12` in prior grep, hourly `[dt,temp,condId,wind,windDeg,popPct]`, daily `[dt,high,low,condId,popPct]`.
- OpenWeatherMap id is stored directly through `condId` at `Wx.mc:69-74`.
- MET, NWS, Open-Meteo, Pirate are converted to OpenWeatherMap-like ids by `metCond` `Wx.mc:2213-2240`, `nwsCond` `Wx.mc:2430-2467`, `omCond` `Wx.mc:2862-2878`, `pwCond` `OwmService.mc:747-763`.
- Background scene reads condId ranges in `sceneFor` `Wx.mc:1481-1492`: 200s thunder, 300s-500s rain, 600s snow, 701/741 fog, other 700s haze, 800 clear day/night, 804 overcast, else clouds.
- Icon drawing reads scene plus condId in `Views.mc:151-228`: clear day sun, clear night moon, 801-802 day sun behind cloud, rain drops, thunder bolt, snow dots, fog/haze lines. No distinct icons for drizzle, freezing, sleet, hail, mist, smoke/dust/ash, wind, squall, tornado, N/A.
- User alert matching reads condId in `conditionMatches` `Wx.mc:3208-3218`: wet, dry, clear 800/801, cloudy 802-804, thunder 200s, snow 600s, fog 701/741. No hail, freezing, sleet-specific, mist/haze, wind, squall, tornado rules.

### Gaps and mismatches in current code

| Area | Evidence | Problem |
|---|---|---|
| OpenWeatherMap missing condition | `condId` returns 803 if weather missing/id missing `Wx.mc:69-74`; `desc` returns Cloudy if weather missing, Clear sky if description missing `Wx.mc:75-80` | Missing becomes Broken clouds id with Cloudy or Clear sky word. Word/icon/background can disagree. Must become NA |
| OpenWeatherMap word | Current/free parsers store `desc(data)` provider description, e.g. `Wx.mc:107-110`, `Wx.mc:178-181` | Same id can show provider wording, not canonical word. Example 801 few clouds vs MET fair vs Pirate partly cloudy inconsistency |
| Abbreviation | `abbrev` `Wx.mc:285-307` uses ranges and description substrings heavy/moderate/light | 511 freezing rain becomes RAIN variant, 611 sleet becomes SNOW, 701/741 FOG, other 700s HAZE including squall/tornado, unknown CLOUDY |
| Wet/dry | `wetCond` 200-699 `Wx.mc:309-311`; `wetEntry` wet or pop >= 50 `Wx.mc:312-314` | Tornado 781 and squall 771 are dry. Precip percent overrides dry condition for transitions |
| Today/Tomorrow word | `condWord` `Views.mc:1038-1044` returns Rain if pop >= 50 or wet, Dry if pop 0, Clear if 800, else Cloudy | Direct precip-percent override. Snow/thunder/fog can be renamed Rain; clear with pop 0 renamed Dry |
| Scene/icon | `sceneFor` `Wx.mc:1481-1492`, icon `Views.mc:151-228` | Drizzle/freezing/sleet/hail/wind/tornado/N/A have no distinct scene/icon. 801 mostly clear and 802 partly cloudy share clouds scene; 803 mostly cloudy also clouds |
| MET mapping | `metCond` `Wx.mc:2213-2240` substring thunder/snow/sleet/rain; cloudy returns 804 with word Cloudy; unknown returns 803 Cloudy | Word Cloudy with overcast id. Thunder precip type lost. Sleet showers and sleet same. Polar twilight treated day because only `_night` sets night |
| MET missing symbol | Parser defaults missing summary/symbol to cloudy at `Wx.mc:2378-2381` and text parser equivalent in prior grep | Missing becomes Overcast id, not NA |
| NWS mapping | `nwsCond` `Wx.mc:2430-2467` order thunder, snow/flurr, sleet/freezing, rain/shower/drizzle, fog, haze/smoke, mostly sunny/clear, partly, mostly cloudy, cloudy/overcast, sunny/clear, else 803 with raw shortF | Rain and snow becomes Snow. Freezing rain becomes Sleet id 611. Chance/slight rain becomes light rain id. Unknown becomes Broken clouds id with raw provider word. Wind/hail/tornado/hurricane/blizzard/mist/dust not handled |
| NWS missing shortForecast | Parsers default shortF to Cloudy `Wx.mc:2711-2713`, `Wx.mc:2787-2789` in prior grep | Missing becomes Cloudy/Overcast, not NA |
| Open-Meteo mapping | `omCond` `Wx.mc:2862-2878`: 51-57 drizzle, 61/80 light rain, 63/81 rain, 65/82 heavy rain, 66/67 freezing rain, 71-77/85/86 snow, 95+ thunderstorm, else 803 Cloudy | Freezing drizzle 56/57 loses freezing. Snow showers become Snow. Thunder hail 96/99 loses hail. Unknown becomes Cloudy |
| Open-Meteo missing code | Hourly missing code defaults 3, current missing code defaults 3, missing is_day defaults 1 in parser around `Wx.mc:2923-2935`, `Wx.mc:2960-2965` | Missing condition becomes Overcast, missing day/night becomes day |
| Open-Meteo current fallback | If current missing, cur uses hourly condId but word Cloudy and isDay 1 around `Wx.mc:2990-2998` | Word/icon/background mismatch |
| Pirate mapping | `pwCond` `OwmService.mc:747-763` handles clear, partly, cloudy, rain, snow, thunderstorm, fog; null/unknown returns 803 Cloudy | Sleet, wind, none, expanded icons become Cloudy. Partly cloudy maps 801 few/mostly clear, while Open-Meteo partly maps 802 and MET partly maps 802. Cloudy maps 804 Overcast |
| Pirate word/day | Current desc from summary if present `OwmService.mc:773-775`, `OwmService.mc:815-817`; isDay expression always returns 1 around `OwmService.mc:823-828` | Summary can disagree with icon id. Night clear/partly can render day background/icon |
| Daily aggregation | `deriveDaily` `Wx.mc:2242-2269` keeps first condition unless later wet replaces dry | One wet hour can label day; thunder/hail/freezing priority not explicit; N/A not handled |
| Consensus | `consensusFromSummaries` `Wx.mc:3063-3090` wet votes from condId, agree percent invented from temp/pop spread and wet disagreement | Gap 10 issue, but condition vote must use canonical id and exclude NA after Gap 9 approval |
| WeatherAPI branch | `waCond` and parser still in `OwmService.mc:668-736` | Out of Gap 9 provider scope because WeatherAPI removal ordered; stale branch must not be used as condition source |

## Common conditions and provider-only distinctions

Common across providers: Clear, Partly cloudy, Overcast/cloudy, Fog, Rain, Snow, Thunderstorm. These must have identical word/icon/background/alert semantics regardless provider.

Preserved distinctions:
- Mostly clear versus Partly cloudy versus Mostly cloudy versus Overcast: OpenWeatherMap cloud percent bands, MET fair/partly/cloudy, Open-Meteo mainly clear/partly/overcast, Pirate clear/partly/cloudy plus expanded mostly clear/mostly cloudy. Pirate default has no mostly clear/mostly cloudy, so Pirate clear includes up to 37.5% cloud cover per docs and Pirate partly includes up to 87.5%; that provider granularity difference remains, canonical word still consistent for returned value.
- Drizzle versus Rain versus Rain showers: Open-Meteo and OpenWeatherMap distinguish; MET rain showers distinguish shower, no drizzle; Pirate expanded drizzle; Bright Sky rain only; NWS text may distinguish.
- Freezing drizzle/rain: Open-Meteo and OpenWeatherMap 511 distinguish; NWS text may; Pirate default sleet may include ice/freezing rain per docs, so Pirate sleet cannot prove freezing rain.
- Sleet/mixed: MET, Bright Sky, Pirate, OpenWeatherMap, NWS text. Open-Meteo has no sleet code in table.
- Snow showers: Open-Meteo, MET, OpenWeatherMap, NWS text, Pirate expanded flurries.
- Hail and thunder hail: Open-Meteo 96/99, Bright Sky hail, Pirate future hail, NWS text hail. OpenWeatherMap table has no hail id.
- Mist/haze/smoke/dust/ash: OpenWeatherMap distinguishes; Pirate expanded mist/haze/smoke, default fog includes them; NWS text may; MET/Open-Meteo/Bright Sky fog only.
- Windy: Pirate wind, Bright Sky icon wind, NWS text windy/breezy. Other providers wind speed field does not create Windy condition.
- Squall/tornado: OpenWeatherMap only in verified closed tables; NWS text pattern may.

Collapsed distinctions:
- Intensity light/moderate/heavy/dense/violent/extreme/ragged: collapsed. Reason same action/alert/background; precip amount/percent separate.
- MET thunder with rain/sleet/snow and OpenWeatherMap thunder with rain/drizzle: collapsed to THUNDERSTORM. Reason thunder dominates safety/alert/background.
- Sleet showers to SLEET_MIXED: shower timing lost. Reason sleet type matters more than shower versus steady.
- Smoke/dust/sand/ash to SMOKE_DUST_ASH: collapsed pending Christopher decision. Reason rare, same icon/background; risk losing smoke health wording.
- Blizzard to SNOW, hurricane/tropical storm to SQUALL in NWS pattern table: collapsed pending decision because no verified closed provider table in scope gives those as canonical values. Do not present as exact equivalence.
- Pirate possible-* expanded icons to NA: certainty distinction preserved by not claiming condition. Precip percent still shown. Alternative mapping to base condition would violate precip percent does not override condition principle in reverse.

## Mismatch examples implementation must test after approval

1. OpenWeatherMap id 511, description freezing rain, icon 13d: word Freezing rain, freezing icon/background rain, not Snow.
2. OpenWeatherMap id 801 few clouds, MET fair_day, Open-Meteo code 1 mainly clear, Pirate expanded mostly-clear-day: all Mostly clear, same icon/background/alert.
3. Pirate partly-cloudy-night, MET partlycloudy_night, Open-Meteo code 2 is_day 0, OpenWeatherMap 802 icon 03n: all Partly cloudy night.
4. MET cloudy, Pirate cloudy, Bright Sky icon cloudy, Open-Meteo code 3, OpenWeatherMap 804: all Overcast.
5. Cloudy/Overcast canonical with precip percent 80: word remains Overcast, blue 80% separate, Today/Tomorrow row must not rename Rain solely from percent.
6. Rain canonical with precip percent 0: word remains Rain, blue 0% separate, dry-time logic must not rename Dry solely from percent.
7. Snow canonical with precip percent 80: word Snow, not Rain.
8. Thunderstorm canonical with precip percent 0: word Thunderstorm, thunderstorm alert matches.
9. Unknown Open-Meteo code 4, unknown OpenWeatherMap id 999, unknown MET symbol, unknown Pirate icon, Pirate none, Bright Sky null condition/icon, NWS shortForecast "Hot": N/A, neutral icon/background, no wet/dry vote, no alert match.
10. Missing condition fields in every provider parser: N/A, never Cloudy/Overcast/Clear.
11. MET clearsky_polartwilight, fair_polartwilight, rainshowers_polartwilight: canonical condition correct, day/night state polar twilight, not ordinary day.
12. MET lightssleetshowersandthunder_night and lightssnowshowersandthunder_day with double s, plus trailing-space variant: Thunderstorm, correct night/day.
13. NWS "Rain And Snow", "Snow And Sleet", "Freezing Rain", "Chance Rain Showers", "Mostly Cloudy", "Mostly Sunny", "Patchy Fog", "Blowing Dust", "Windy", unknown text: canonical per pattern table, raw text not shown as condition word.
14. Pirate sleet, wind, none, summary "Light Rain" with icon cloudy: Sleet, Windy, N/A, Overcast respectively; summary never overrides.
15. Bright Sky condition dry + icon clear-night = Clear night; condition rain + icon clear-day = Rain; condition dry + icon wind = Windy; MET+DWD mode Bright Sky rain does not override MET clearsky.
16. OpenWeatherMap weather array primary rain, secondary thunderstorm: canonical Rain unless Christopher approves severe secondary promotion; test documents behavior.
17. Daily aggregation with clear morning, one thunder hour, rain evening: daily canonical follows approved priority/duration rule, not first wet only.
18. Provider Consensus same valid time Clear + Mostly clear + N/A: condition votes counted by canonical id, N/A excluded, no agree percent from condition alone.

## Tests implementation must run after approval

- Unit table tests: every row in Open-Meteo 29, MET 41 bases x variants, Bright Sky 7 condition + 12 icon, OpenWeatherMap 55, Pirate 11 default + none + future hail + 30 expanded. Assert canonical id, word, icon scene, background scene, wet/dry, alert matches, day/night state.
- NWS pattern tests: every pattern row, priority conflicts, chance/slight/likely prefixes, mixed precip, unknown, missing, hot/cold only.
- Parser tests: missing/null/unknown condition in current, hourly, daily for every provider; no Cloudy/Overcast/Clear default.
- Precip override tests: canonical dry/snow/thunder/fog with pop 0, 49, 50, 80, 100; canonical rain/snow/thunder with pop 0. Assert word/icon/background/alert unchanged; Best Window/dry-time criteria separate.
- Day/night tests: OpenWeatherMap d/n/missing suffix, Open-Meteo is_day 1/0/missing, MET day/night/polartwilight/no variant, Pirate day/night/no suffix, Bright Sky day/night/no suffix, NWS isDaytime true/false/missing.
- Screen tests: Glance, Now, Today, Tomorrow, Hourly, Daily, Custom condition, Alerts, Provider Consensus show same canonical word/icon for same period. No provider description/summary/shortForecast leakage as condition word.
- Alert tests: rain, dry, clear, cloudy, overcast, thunder, snow, hail, freezing, fog/haze rules if approved; N/A matches none; squall/tornado not dry.
- Simulator visual tests: every canonical condition day/night/polar twilight where applicable, Free black and Pro dynamic backgrounds, no text overlap, no text outside circle, longest words Freezing drizzle, Thunderstorm, hail, Precipitation, Mostly cloudy fit measured.
- Device proof on Forerunner 970 after simulator pass: at least Clear day/night, Partly cloudy, Overcast, Rain, Snow, Thunderstorm, Fog, N/A seeded or provider-switched proof. Simulator pass is not device proof.

## Official source URLs and evidence notes

| Provider | Official source opened this run | Exact evidence used |
|---|---|---|
| Open-Meteo | https://open-meteo.com/en/docs | WMO table 29 codes; numeric only, client maps descriptions; 96/99 hail model note |
| MET Norway | https://api.met.no/doc/locationforecast/FAQ ; https://github.com/metno/weathericons/ ; https://github.com/metno/weathericons/blob/main/weather/legend.csv ; https://nrkno.github.io/yr-weather-symbols/ | FAQ points to Weathericons; raw legend header + 41 rows; variants flag; Yr day/night/polartwilight variants; double-s spellings |
| Bright Sky / DWD | https://brightsky.dev/docs ; https://api.brightsky.dev/openapi.json ; https://github.com/jdemaeyer/brightsky | OpenAPI condition enum 7 nullable; icon enum 12 nullable; calculated best effort, not all values all source types |
| NWS | https://www.weather.gov/documentation/services-web-api ; https://api.weather.gov/openapi.json | forecastHourly hourly seven days; shortForecast string no enum; icon uri deprecated no enum; icon services deprecated |
| OpenWeatherMap | https://m.openweathermap.org/api/weather-conditions?collection=reference | 55 ids with main/description/icon; first condition primary; 9 icon families day/night |
| Pirate Weather | http://docs.pirateweather.net/en/dev/API/data-blocks/ | Default icon 11, future hail, rare none Not Available; expanded icon=pirate adds 30; summary human-readable, Appendix A pointer; icon semantics thresholds |

Search snippets were leads only. Third-party NWS icon code lists and third-party Bright Sky DTOs were not used as proof after official schema/docs were opened.

## Counts summary

| Provider | Verified count |
|---|---:|
| Open-Meteo | 29 weather_code values |
| MET Norway | 41 base symbol_code values; 83 returned strings calculated from 21 variant bases x 3 + 20 non-variant |
| Bright Sky condition | 7 values |
| Bright Sky icon | 12 values |
| NWS | No closed official list in docs/schema; pattern mapping only, not exhaustive |
| OpenWeatherMap | 55 condition ids; 9 icon families x day/night |
| Pirate Weather default | 11 icons + rare none; hail future only |
| Pirate Weather expanded | 30 additional icons if icon=pirate adopted |

## Unresolved or unverified items

- Christopher approval needed: canonical set, SMOKE_DUST_ASH fixed word versus separate Smoke/Dust/Ash, MET/Pirate/Bright Sky cloudy = Overcast, Pirate possible-* = N/A, NWS hurricane/tropical/blizzard collapse, daily aggregation priority versus duration weighting, polar twilight icon/background, adding hail/freezing/sleet/wind/squall/tornado alert types.
- MET 83 returned strings calculated from legend variants plus Yr variants; live Locationforecast emission of every variant not proven this run.
- MET raw legend extraction showed trailing space after `lightssleetshowersandthunder`; implementation must trim and test, but whether API emits trailing space is unverified.
- NWS live forecastHourly payload sampling this run blocked by HTTP 403 text fetch; no retry through another route. Pattern table is not exhaustive. Observed icon-code appendix not created because icon is deprecated and no closed list verified.
- Pirate summary Appendix A vocabulary not transcribed because summary must not override icon. If Christopher wants summary display elsewhere, separate research needed.
- Pirate expanded icons not currently requested; adopting `icon=pirate` needs approval and payload/parser/memory test.
- Bright Sky standalone mapping is completeness only. MET+DWD architecture keeps MET condition authoritative; any change needs Christopher approval.
- OpenWeatherMap free versus One Call same condition structure from prior verified docs; implementation must test both payload shapes after approval.
- Current code line citations are from Jan 1, 2027 inspection. Implementation must recheck lines before editing because code may change before approval.

## Approval gate

Do not send to Implementation until Christopher reviews and approves this Gap 9 spec. Approval means implementation may implement canonical mapping, unknown N/A, precip non-override, day/night handling, and tests above. Gap 10 Provider Consensus remains separate and not approved by Gap 9 approval unless Christopher explicitly says so.
