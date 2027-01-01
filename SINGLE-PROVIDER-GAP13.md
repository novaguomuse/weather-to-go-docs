# Weather To Go Gap 13: Single Selected Provider Requests

Status: approved target Jan 1, 2027. Christopher approved Gap 13 and instruction was sent to Implementation. Implementation, permutation host tests, and device proof owed; not live. Design audit below records pre-approval current-code findings.
Scope inspected: `~/workspace/owm-weather-970/source/*.mc`, `resources/settings/settings.xml`, `resources/settings/properties.xml`, `resources/strings/strings.xml`, current tests.

## Conclusion

Current code violates Christopher's rule.

Rule: settings select exactly one weather provider. Only that selected provider may be requested. No other weather provider in any combination or permutation, on any screen, background refresh, Places, alerts, AQI, cache retry, fallback, blank/invalid key, failure, or provider switch.

Verified violations:

1. Provider Consensus queues other providers after a non-OWM main fetch.
2. Blank-key OpenWeatherMap, WeatherAPI.com, or Pirate Weather silently resolves to MET Norway, so selected provider is not requested provider.
3. Invalid provider value silently resolves to MET.
4. Provider switch mid-fetch lets old-provider requests continue and store data, then reruns new provider. During that interval, requests do not match current setting.
5. Cached current/hourly/daily/Places/What Changed/consensus data lack complete provider identity, so another provider's old data can be shown or compared after switching.
6. Legacy WeatherAPI.com remains selectable and fetchable despite approved removal.
7. Current tests explicitly expect consensus and blank-key MET fallback. No test asserts requested hosts.

Gap 10 removal, if implemented completely, removes violation 1 only. It does not fix blank-key fallback, switch race, cache identity, or legacy provider removal.

## Provider settings and enum

Current code constants, `Wx.mc:29-34`:

| Value | Constant | Settings label | Host |
|---:|---|---|---|
| 0 | `P_MET` | MET Norway, no key | `api.met.no` |
| 1 | `P_OWM` | OpenWeatherMap, own key | `api.openweathermap.org` |
| 2 | `P_NWS` | NWS, US only, no key | `api.weather.gov`, plus stored `forecastHourly` URL returned by NWS points |
| 3 | `P_OM` | Open-Meteo Free only, no key | `api.open-meteo.com` |
| 4 | `P_WA` | WeatherAPI.com, own key | `api.weatherapi.com` |
| 5 | `P_PW` | Pirate Weather, own key | `api.pirateweather.net` |

Settings list is one single-choice list, `resources/settings/settings.xml:8-17`. Default property is `0`, `resources/settings/properties.xml:36`. Labels are `resources/strings/strings.xml:122-127`.

Approved target differs from current code: Open-Meteo default Free and Pro, MET Norway + DWD rain percent as one selected provider, WeatherAPI.com removed. Current code still has MET default, Open-Meteo Free-only lock, plain MET, WeatherAPI.com.

### MET + DWD sole exception, confirmed

Christopher confirmed Jan 1, 2027: MET Norway + DWD rain percent through Bright Sky is the only exception, treated as a pair. DWD supplements rain percent missing from MET. It is one selectable provider, but two network services/hosts:

- MET Norway: `api.met.no`
- DWD through Bright Sky: Bright Sky host

Literal one-provider/one-host rule would forbid DWD supplement. Confirmed narrow exception:

> When, and only when, selected provider is MET Norway + DWD rain %, requests may go to MET Norway and DWD through Bright Sky. DWD is rain-percent supplement only. No DWD/Bright Sky request for any other selected provider. No MET request for any other selected provider.

No other pair or exception is allowed. Every other selected provider means zero MET requests, zero DWD/Bright Sky requests, and zero requests to every other non-selected provider. Current code has no Bright Sky/DWD request call site, so this is approved-target design, not current-code behavior.

## Network request inventory

Only two low-level network call sites exist, both in `OwmService.mc`:

- JSON GET: `OwmService.mc:236-243`
- TEXT_PLAIN GET: `OwmService.mc:245-254`

Every weather URL below passes through one of those helpers. No direct `Communications.makeWebRequest` exists in `App.mc`, `Views.mc`, `Wx.mc`, or `Tests.mc`.

| Call site | URL/host | Provider | Trigger/job | Same-selected only? |
|---|---|---|---|---|
| `OwmService.mc:270` | `api.openweathermap.org/data/2.5/weather` | OWM | Main free current | Yes, if OWM truly selected |
| `OwmService.mc:275` | `api.openweathermap.org/data/4.0/onecall/current` | OWM | Main One Call current | Yes |
| `OwmService.mc:280` | `api.openweathermap.org/data/2.5/forecast` | OWM | Main free 3-hour forecast | Yes |
| `OwmService.mc:310` | `api.openweathermap.org/data/2.5/weather` | OWM | One Call failure fallback to OWM free current | Yes, same provider |
| `OwmService.mc:339` | `api.openweathermap.org/data/2.5/air_pollution` | OWM | Main AQI separate endpoint | Yes, same provider |
| `OwmService.mc:361` | `api.openweathermap.org/data/4.0/onecall/timeline/1day` | OWM | Main today high/low | Yes |
| `OwmService.mc:401` | `api.openweathermap.org/data/4.0/onecall/timeline/1h` | OWM | Main hourly pages | Yes |
| `OwmService.mc:488` | `api.openweathermap.org/data/4.0/onecall/timeline/1day` | OWM | Main daily pages | Yes |
| `OwmService.mc:550` | `api.met.no/weatherapi/locationforecast/2.0/compact` | MET | Main, consensus, or Place 2 depending job kind | No for consensus; blank-key fallback also no |
| `OwmService.mc:567` | Stored NWS `forecastHourly` URL | NWS | Main, consensus, or Place 2, cached points result | No for consensus |
| `OwmService.mc:571` | `api.weather.gov/points/{lat},{lon}` | NWS | Main, consensus, or Place 2 points lookup | No for consensus |
| `OwmService.mc:576` | `api.weatherapi.com/v1/forecast.json` | WeatherAPI | Main or Place 2 | Legacy provider; blank key resolves MET instead |
| `OwmService.mc:585` | `api.pirateweather.net/forecast/{key}/{lat},{lon}` | Pirate | Main or Place 2 | Blank key resolves MET instead |
| `OwmService.mc:594` | `api.open-meteo.com/v1/forecast` | Open-Meteo | Main or Place 2 | Yes in current dispatch, except switch race/cache |
| `OwmService.mc:605` | `api.openweathermap.org/data/2.5/weather` | OWM | Consensus or Place 2 summary when dispatch provider is OWM | No for consensus when OWM not selected |
| `OwmService.mc:636` | NWS `forecastHourly` URL from points response | NWS | Follows points lookup | No for consensus |
| `OwmService.mc:648` | `api.weather.gov/points/{lat},{lon}` | NWS | Retry after cached hourly URL 404 | Same provider as job; violation only if job was consensus |
| `OwmService.mc:999` | `api.weather.gov/alerts/active` | NWS | Government alerts job after NWS main | Same selected provider, but feature approved for removal |

No current Bright Sky/DWD, Visual Crossing, QWeather, KiezelPay, or other weather host call site exists.

### Non-weather network/functionality

- Garmin location: `Weather.getCurrentConditions().observationLocationPosition` and `Position.getInfo()` in `OwmService.mc:140-166`. Code uses location only, not Garmin weather fields. This is not a weather-provider request by app code. Platform may maintain location internally; app does not request Garmin weather data.
- Payment: Unlock screen draws QR/text for `kzl.io/code` and `kzl.io/unlock`, `Views.mc:1317-1350`. No app network request, no `openURL`, no KiezelPay API call found.
- Settings unlock/restore strings contain URLs, `strings.xml:119-120`. No request call site.

## Trigger inventory

Screens do not fetch individually. One fetch populates stored data for all screens.

| Trigger | Code | Behavior |
|---|---|---|
| App open | `App.mc:22-31`, `App.mc:83-94` | Foreground refresh if cache older than refresh interval. Tasks `[1,4,5,2]`. |
| Settings changed | `App.mc:40-45` | Schedules background, forces foreground refresh if view exists. This is settings-save/preview trigger. |
| Enter key, non-Today/Tomorrow | `Views.mc:1609` | Forces foreground refresh. |
| Swipe/page change | `Views.mc:1615-1616` | Page change only, no request. |
| Glance | `App.mc:34-36`, `Views.mc:221-269` | Draws stored data, no request. |
| Background temporal event | `App.mc:102-191` | Alert check from cache first. If no alert fires, starts service with background tasks. |
| Background tasks | `Wx.mc:1919-1933` | Current always; AQI task if over 60 min; today task if over 3h/prior day; night current only. |
| User alerts | `App.mc:51-80`, `App.mc:143-179` | Wake scheduling and firing from cached current/hourly. No separate provider request. Background refresh may fetch selected/effective provider before later alert evaluation. |
| Places | `OwmService.mc:973-980` | After non-OWM main success, foreground Pro queues Place 2 with `_provider`. Same effective provider, second location. |
| Provider Consensus | `OwmService.mc:938-971` | After non-OWM main success, foreground Pro queues other providers. Direct violation. |
| Government alerts | `OwmService.mc:935-937`, `999-1003` | After NWS main success, queues NWS alerts. Same provider, removed feature. |
| What Changed | `Wx.mc:3089-3108` | Reads stored `prev` and current hourly. No request. Provider identity missing. |
| Custom/Today/Tomorrow/Hourly/Daily/Graph/Air/Alerts/Unlock | Views read storage | No direct request except Enter refresh and app-open/settings refresh. |

Important asymmetry: OWM main chain never calls `queueJobs()`. Therefore current consensus, Places, and government-alert jobs run only after non-OWM main provider success in `handleProviderParsed()`, `OwmService.mc:930-932`. If OWM selected, consensus does not fetch in current code, but Tomorrow can still display old consensus from prior provider. Places also does not refresh Place 2 when OWM selected. That is stale-data/functionality inconsistency, not extra-provider request for OWM main.

## Screen x trigger x selected provider x hosts matrix

Legend: `S` = selected provider host only. `S+other` = violation. `Cache` = no request, stored data may be stale/other provider. Foreground refresh means app open stale, settings change, or Enter.

| Screen/function | Swipe/open screen | Foreground refresh, Free | Foreground refresh, Pro | Background refresh | Notes |
|---|---|---|---|---|---|
| Glance | Cache | S, except blank-key MET fallback | S+other if non-OWM consensus queued | OWM/Open-Meteo S; MET/NWS/WA/PW no fetch | Glance itself never requests |
| Now | Cache | S, except blank-key fallback | S+other if non-OWM consensus queued | Same as Glance | What Changed may compare old provider |
| Today | Cache | Pro screen, not Free | S+other if non-OWM consensus queued | Same | Places summary may be old provider |
| Tomorrow | Cache, shows consensus text `Views.mc:1263-1271` | Pro screen, not Free | S+other if non-OWM consensus queued; OWM selected cache consensus only | Same | Main Gap 13 concern |
| Hourly | Cache/drag | S, except blank-key fallback | S+other if non-OWM consensus queued | Same | No per-screen fetch |
| Daily | Cache/drag | S, except blank-key fallback | S+other if non-OWM consensus queued | Same | No per-screen fetch |
| Graph/Trend | Cache | S, except blank-key fallback | S+other if non-OWM consensus queued | Same | No per-screen fetch |
| Air/UV | Cache | OWM AQI same host; other providers no AQI request current code | S+other if non-OWM consensus queued | OWM AQI task same host; Open-Meteo main only; others no fetch | Planned separate AQI must stay same selected provider |
| Custom | Cache | Pro screen, not Free | S+other if non-OWM consensus queued | Same | Fields read stored data |
| Alerts, user-configured | Cache | S, except blank-key fallback | S+other if non-OWM consensus queued | Alert fire cache; refresh OWM/Open-Meteo only | No alert-specific provider |
| Alerts, government | Cache | NWS only same host | NWS main plus consensus other providers | No gov job background because queueJobs foreground only | Remove feature |
| Places | Cache | Pro only | Place 2 same effective provider; consensus may add others | No Places job background | OWM selected Place 2 not queued current code |
| Unlock Pro | Cache/QR | No weather request from screen; app-open refresh still S/other as above | Same | No payment request | Kiezel text/QR only |
| Settings change | Force refresh | S, except blank-key fallback | S+other if non-OWM consensus queued | Schedules background | No settings preview request separate from refresh |

### Selected-provider host matrix, current code

| Selected setting | Main foreground hosts | Extra foreground Pro hosts | Background hosts | Violation |
|---|---|---|---|---|
| MET | `api.met.no` | Consensus: NWS if US bounds, OWM if key present. Open-Meteo skipped. Place 2 MET. | None, foreground only | Yes, consensus |
| OWM with key | `api.openweathermap.org` only | None queued current code | `api.openweathermap.org` | No extra host; stale consensus/Place 2 possible |
| OWM blank key | `api.met.no` | Consensus NWS; OWM skipped blank key | None because effective MET foreground only | Yes, selected OWM but MET/NWS requested |
| NWS | `api.weather.gov` forecast + alerts | Consensus MET if cache expired, OWM if key present. Place 2 NWS. | None | Yes, consensus |
| Open-Meteo Free | `api.open-meteo.com` | Consensus MET if cache expired, NWS if US, OWM if key present. Place 2 Open-Meteo. | `api.open-meteo.com` | Yes, consensus |
| Open-Meteo Pro/trial/test | None, E11 lock `OwmService.mc:59-63` | None | None | No request, but approved target says enable Pro |
| WeatherAPI with key | `api.weatherapi.com` | Consensus MET/NWS/OWM as above. Place 2 WeatherAPI. | None | Yes, consensus and legacy provider |
| WeatherAPI blank key | `api.met.no` | Consensus NWS | None | Yes, selected WA but MET/NWS |
| Pirate with key | `api.pirateweather.net` | Consensus MET/NWS/OWM as above. Place 2 Pirate. | None | Yes, consensus |
| Pirate blank key | `api.met.no` | Consensus NWS | None | Yes, selected PW but MET/NWS |
| Invalid value | `api.met.no` | Consensus as MET | None | Yes, silent MET |

Consensus candidate list is exactly `[MET,NWS,OWM,Open-Meteo]`, then Open-Meteo always skipped, `OwmService.mc:944-952`. WeatherAPI and Pirate are never consensus candidates. Candidate OWM skipped if OWM key blank. Candidate NWS skipped outside rough US bounds. Candidate MET skipped inside 3h MET cache. Therefore extra hosts vary by selected provider, key presence, location, cache, tier, memory mode, foreground state.

Consensus conditions: non-OWM main success, foreground, Pro tier, `consensusOn=true`, memory mode not Lite, `OwmService.mc:938-942`. Default `consensusOn=true`, `properties.xml:65`.

## Violations ranked

### 1. Provider Consensus cross-provider requests

`queueJobs()` adds kind `0` jobs for every candidate except selected/effective provider, `OwmService.mc:944-971`. `nextJob()` dispatches those jobs through `fetchProvider(job provider)`, `OwmService.mc:1005-1008`. This directly violates rule.

Examples:

- MET selected, US location, OWM key present, MET cache expired: MET + NWS + OWM.
- NWS selected, OWM key present: NWS forecast + NWS alerts + MET + OWM.
- Open-Meteo selected, US, OWM key present: Open-Meteo + MET + NWS + OWM.
- Pirate selected: Pirate + MET/NWS/OWM.
- WeatherAPI selected: WeatherAPI + MET/NWS/OWM.

Tomorrow display is only visible symptom, `Views.mc:1263-1271`. Fetch happens after any foreground refresh, regardless current screen.

Fix invariant: remove consensus jobs, setting, storage, display. No replacement comparison fetch.

### 2. Blank-key silent provider fallback

`Wx.provider()` returns MET when selected WeatherAPI/Pirate key blank, `Wx.mc:2077-2085`. `effectiveProvider()` returns MET when selected OWM key blank, `Wx.mc:2101-2106`. Comments explicitly call this fallback, `Wx.mc:2091-2096`.

This violates selected-provider rule even though only one provider may be requested. User selected OWM/WA/PW; app requests MET without changing setting.

Fix invariant: blank key for selected BYOK provider = clear error/N/A, zero weather requests. Never effective provider substitution. Saved selection preserved.

### 3. Provider switch mid-flight race

`start()` if `_inflight` stores rerun and returns, `OwmService.mc:42-49`. Old fetch continues through all queued tasks/jobs. Callbacks store old-provider data. `finish()` starts rerun with new settings, `OwmService.mc:189-206`.

Violation window: user changes provider from A to B while A in flight. App continues requesting A, possibly consensus C/D, after setting says B. Then requests B. One settings-change episode requests multiple providers.

Also `_provider`, `_jobProvider`, `_lat`, `_lon`, `_key` are mutable instance state with no generation token. Callback does not verify provider/location/settings generation still current before storing or queueing next job.

Fix invariant: every fetch generation captures selected provider, location identity, key identity/version, tier/mode. Before every request and before every store/queue, verify generation is still current. If provider changed, cancel logically: no further old-provider requests, ignore old callbacks, do not store, do not queue Places/AQI/alerts/consensus. Then start new selected provider once. If platform cannot cancel in-flight HTTP request already sent before switch, that already-sent request is unavoidable, but no subsequent old-provider request or data use is allowed. Test must distinguish sent-before-switch from sent-after-switch.

### 4. Cache and derived data lack provider identity

Storage keys `cur`, `hr`, `dy`, `hrToday`, `prev`, `consensus`, `place2sum`, `govText`, `air` do not consistently carry provider + location + fetch generation.

Evidence:

- Main non-OWM stores `src=_provider`, `OwmService.mc:910`, but hourly/daily arrays themselves have no provider identity.
- OWM current stores `src=P_OWM`, `OwmService.mc:328`; hourly/daily storage in `storeHourly()`/`storeDaily()` has no provider check, `OwmService.mc:439-476`, `515-519`.
- `hrToday` merges earlier today from old hourly regardless provider, `OwmService.mc:460-468`, `900-908`.
- `prev` What Changed summary has timestamp/pop only, no provider/location, `OwmService.mc:441-458`; comparison `Wx.mc:3089-3108` does not check provider.
- `consensus` storage has timestamp/count/agree/spreads only, no selected provider/location, `Wx.mc:3050-3087`; Tomorrow displays it regardless current provider, `Views.mc:1263-1271`.
- `place2sum` has timestamp/temp/cond/pop/coordinate key, no provider, `OwmService.mc:876-885`; `placesText()` checks coordinate only, `Wx.mc:3132-3157`.
- `govText` cleared for non-NWS main success, `OwmService.mc:911-913`, but can remain during failed/blank-key/switch states.
- Air storage set `[now,-1]` for non-OWM main, `OwmService.mc:917-918`; OWM AQI stored without provider identity, `OwmService.mc:344-354`.

Result: no extra request, but screens can show/compare another provider's cached data after switch/failure. This violates spirit and data provenance: selected provider only should supply displayed weather, except explicitly labeled stale cache from same selected provider/location.

Fix invariant: every cached weather record carries provider ID, location identity, fetch timestamp, generation. On provider/location change, invalidate or quarantine mismatched cache before display/derived calculations. What Changed compares only same provider + same location. Places summary only same selected provider + Place coordinates. Consensus deleted.

### 5. Legacy WeatherAPI selectable/fetchable

Settings still lists WeatherAPI value 4, code still fetches `api.weatherapi.com`, parser remains. Approved decision removed WeatherAPI from Weather To Go. Legacy saved value 4 must migrate to approved default or clear error without requesting WeatherAPI or silently requesting MET, according to migration spec. It must never remain a hidden extra provider.

### 6. Invalid provider silent MET

`Wx.provider()` maps out-of-range to MET, `Wx.mc:2075-2076`. Corrupt/legacy setting should produce clear error or explicit approved migration, not silent MET request.

### 7. Places asymmetry and stale summary

Places job uses `_provider`, so no cross-provider request in steady state, `OwmService.mc:973-980`. But:

- Only non-OWM main queues Places. OWM selected does not refresh Place 2.
- Blank-key effective provider means Place 2 uses MET, not selected BYOK.
- Stored Place 2 summary lacks provider identity.
- Provider switch mid-flight can store old-provider Place 2, then new provider main; display mixes providers.

Fix: Place 2 always same selected provider as main, or N/A/error. No Place-specific provider setting unless Christopher explicitly approves separate selection, which would contradict current rule.

### 8. AQI separate endpoint risk

Current OWM AQI is same provider host, allowed. Other providers currently store AQI missing, no separate request. Approved Gap 2 adds separate AQI endpoints. Invariant must allow only same selected provider's AQI service:

- OWM selected: OWM Air Pollution only.
- Open-Meteo selected: Open-Meteo Air Quality only.
- MET+DWD selected: MET Airqualityforecast only if approved exception includes it; no Open-Meteo AQI substitution.
- NWS selected: AQI N/A, no substitute provider.
- Pirate selected: AQI from Pirate payload only.

Any AQI fallback to another provider violates Gap 13.

### 9. Retry/fallback same-provider cases allowed

These do not violate single-provider rule if selected provider matches:

- OWM One Call failure to OWM free endpoints, `OwmService.mc:303-313`, `404-411`.
- OWM hourly/daily pagination, same host.
- NWS points to forecastHourly, cached URL retry to points, same NWS.
- MET cache skip, no request.
- Provider failure with no substitute: error/N/A/stale same-provider cache only.

Retry must never cross provider. Cap/rate-limit failure must never trigger another provider.

### 10. Background provider restriction is not fallback

`providerFetchAllowed()` allows background only OWM/Open-Meteo; MET/NWS/WA/PW foreground only, `Wx.mc:2113-2116`, enforced `OwmService.mc:69-82`. This causes no request for some selected providers in background, not other-provider request. Approved target may change fetch architecture, but invariant remains selected only.

## Exact invariant spec

### Definitions

- `selectedProvider`: exact value from settings after approved legacy migration. No effective-provider substitution.
- `allowedWeatherHosts(selectedProvider)`: exact host allowlist for that selection.
  - Open-Meteo: `api.open-meteo.com` forecast and, if Gap 2 implemented, Open-Meteo Air Quality host/path approved in spec.
  - MET+DWD: `api.met.no` plus DWD/Bright Sky host, sole confirmed pair exception.
  - NWS: `api.weather.gov` and NWS-returned forecast URL only if host validated as approved NWS host.
  - OWM: `api.openweathermap.org`.
  - Pirate: `api.pirateweather.net`.
  - WeatherAPI: none, removed.
- Weather request: any HTTP request whose purpose is current, forecast, hourly, daily, AQI/UV supplement, government/external alert, Places summary, consensus/comparison, provider validation, key validation, prefetch, retry, fallback, or settings preview.

### Invariants

1. For every weather request, `requestProvider == selectedProvider` at moment request is issued.
2. For every weather request, `requestHost in allowedWeatherHosts(selectedProvider)`.
3. Exactly one provider selection exists. No secondary, comparison, consensus, fallback, AQI-substitute, Places-specific, alert-specific, or background-specific provider selection.
4. Blank, invalid, expired, rate-limited, capped, locked, unsupported-region, or failing selected provider produces error/N/A/stale same-provider cache only. Zero requests to any other provider.
5. Places use selected provider for every place. Different coordinates allowed; different provider not allowed.
6. AQI/UV separate endpoint uses selected provider only. Missing AQI/UV is N/A.
7. User alerts evaluate selected-provider forecast/cache only. No alert-specific fetch to another provider.
8. What Changed compares selected-provider current fetch to prior selected-provider fetch at same location only.
9. Cache display and derived values require provider ID and location identity matching current selection/location, except explicitly labeled stale same-provider/same-location cache.
10. Provider switch increments fetch generation. No old-generation request may be issued after switch. Old-generation callbacks cannot store data, queue jobs, clear errors, or update Places/AQI/alerts/What Changed.
11. Settings change, app open, Enter refresh, background wake, retry, pagination, split payload, and separate endpoint calls all obey same allowlist.
12. No prefetch, warm-up, provider health check, key test, or settings preview request to non-selected provider.
13. Legacy/removed provider values never request legacy host and never silently request default. Migration behavior must be explicit, visible in settings/footer/error, and tested.
14. MET+DWD is the only multi-host selected provider and only exception. DWD/Bright Sky only supplements rain percent missing from MET, only when MET+DWD selected. No other pair/exception.
15. Garmin location and payment QR/text are not weather requests. Any future payment network call must be separately allowlisted and must not carry weather-provider fallback behavior.

### Request gate design

Implementation should centralize weather requests behind one gate that receives:

- selected provider snapshot
- fetch generation
- job kind: main, Place, AQI, retry, pagination
- location identity
- URL/host
- purpose

Gate rejects before `Communications.makeWebRequest` if provider/host/generation mismatch. Rejection is test-visible error, not silent fallback. Direct call sites bypassing gate fail static audit.

## Test coverage design

Tests must fail if any non-selected weather host is requested. Current tests do not capture network requests. They test consensus math, `Tests.mc:822-829`, blank-key MET fallback, `Tests.mc:997-1010`, provider labels/locks/fetch allowed, `Tests.mc:683-684`, `1005-1019`. Those expectations must change under Gap 13.

### Test harness

- Fake transport records every attempted request: timestamp/order, generation, selected provider snapshot, job provider, host, path template, job kind, location identity, trigger, tier, foreground/background. Do not record raw API keys.
- Static test scans source for `makeWebRequest`, URL literals, host literals. Fails on unapproved host or direct bypass of request gate.
- Simulator/device network log assertion uses same host allowlist. Device proof must show actual requested hosts, not only stored data.
- Each test starts clean storage unless cache case explicitly seeds provider-tagged cache.

### Permutation matrix

For each selected provider in approved set:

- Open-Meteo
- MET+DWD confirmed pair exception
- NWS
- OWM free
- OWM One Call
- Pirate
- Legacy WeatherAPI value
- Invalid provider value

For each trigger:

- app open stale cache
- app open fresh cache
- settings change same provider
- settings change different provider
- Enter refresh on every screen
- swipe through every screen
- Glance view
- background temporal refresh day/night
- alert wake with alert due/not due
- Place 2 configured/not configured
- AQI separate endpoint due/not due
- cache hit/expired
- retry/pagination/split payload

For each tier/mode:

- Free
- trial Pro
- paid Pro
- test Pro
- Use Pro on/off
- memory Full/Reduced/Lite

For each failure:

- blank key
- invalid key 401/403
- 404 unsupported region
- 429/cap reached
- timeout/network error
- malformed payload
- partial payload
- separate AQI endpoint failure
- Place 2 failure
- main success, secondary job failure

Assertion every case: recorded weather hosts subset of `allowedWeatherHosts(selectedProvider)`. Stronger assertion where fetch expected: at least one selected-provider request and zero non-selected. Where blank/invalid/legacy/locked: zero weather requests.

### Screen coverage

For each selected provider and tier, visit Glance, Now, Today, Tomorrow, Hourly, Daily, Graph, Air/UV, Custom, Alerts, Unlock. Swipe all, drag Hourly/Daily, Enter refresh each screen. Assert no non-selected host. Tomorrow specifically asserts no consensus job/storage/text. Air asserts AQI host same selected or N/A. Places on Today/Tomorrow asserts Place 2 host same selected.

### Provider switch race

- Start provider A fetch, hold callback.
- Change setting to B.
- Release A callbacks one by one, including main success that would queue Places/AQI.
- Assert no A request issued after switch timestamp, A data not stored/displayed, no A Places/AQI job queued, B fetch starts once, B hosts only after switch.
- Repeat every ordered pair A != B among approved providers. Include OWM free/One Call as separate modes.
- Repeat switch during pagination, NWS points lookup, AQI separate endpoint, Place 2 job, retry.

### Cache identity

Seed cache from provider A/location X. Select provider B/location X, then B/location Y, then A/location Y. Assert screens show N/A/error or fetch B/Y only; never A weather, A Place summary, A What Changed baseline, A AQI, A government text. Same provider/location stale cache may show only if labeled stale under approved stale rule.

### Blank/invalid/failure no fallback

For OWM/Pirate blank key, invalid key, cap, 429, timeout, malformed: assert zero MET/NWS/Open-Meteo/Pirate/OWM non-selected requests, selection unchanged, error/N/A shown. Legacy WeatherAPI value: zero WeatherAPI and zero silent MET unless explicit approved migration state is shown and selected value actually changed.

### MET+DWD exception tests

Confirmed exception tests:

- MET+DWD selected: hosts subset `{api.met.no, Bright Sky host}`; DWD only rain-percent purpose.
- Every other selected provider: zero `api.met.no`, zero Bright Sky.
- DWD failure: MET data remains, rain percent N/A; no Open-Meteo/NWS/OWM substitute.
- MET failure: no DWD-only weather substitution unless spec explicitly defines partial behavior; no other provider.


### Device proof

Forerunner 970 proof per selected provider: foreground refresh, background refresh where allowed, Tomorrow, Places, Air/AQI, blank key, provider switch. Capture host log or instrumented debug counter by host. Simulator pass is not device proof.

## Approval decision

Christopher confirmed MET+DWD sole exception Jan 1, 2027: treated as a pair, DWD supplements rain percent missing from MET. Selected MET+DWD may request MET and DWD/Bright Sky only. Every other selected provider means zero MET, zero DWD/Bright Sky, and zero all non-selected providers. No other pair or exception.

Implementation scope after approval: remove consensus, remove blank-key/invalid fallback, remove WeatherAPI, add request gate/generation/cache identity, Places/AQI same-provider, host-assertion tests, simulator and 970 device proof. Documentation updates remain Design-owned.
