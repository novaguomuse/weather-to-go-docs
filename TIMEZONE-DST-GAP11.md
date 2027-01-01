# Weather To Go Gap 11: Timezone and DST

Status: approved target Jan 1, 2027. Christopher approved this exact proposal and instruction was sent to Implementation. Implementation and device proof owed; not live.

Date checked: 2027-01-01 America/Los_Angeles.

## Recommendation in one sentence

Store every instant as Unix epoch seconds UTC, store the forecast coordinates and provider timezone identity once per forecast, and convert epoch to calendar fields with Garmin `Time.Gregorian.localMoment(Position.Location, Time.Moment)` for the forecast location, never with the watch timezone unless the forecast is verified to be the current watch location and conversion is unavailable.

This is the standard resolution: epoch for ordering, duration, alerts, cache age, and valid periods; forecast-location timezone rules for Today, Tomorrow, Daily, Hourly labels, dayparts, sunrise and sunset labels, and date grouping.

## Verified platform capability

Garmin official Connect IQ docs opened live 2027-01-01:

- `Toybox.Time.Gregorian.info(moment as Time.Moment or Time.LocalMoment, format)` returns `Gregorian.Info`.
- `Toybox.Time.Gregorian.localMoment(location as Position.Location, moment as Time.Moment)` returns `Time.LocalMoment` or Null and creates a LocalMoment from a Moment and a Location.
- `Toybox.Time.LocalMoment` represents a point in time at a specific location and keeps timezone information. It exposes total offset, timezone offset without DST, DST offset, `isDaylightSavingsTime`, and UTC `value`.
- `Toybox.System.ClockTime` represents current watch local time and exposes `dst` and `timeZoneOffset` in seconds.
- Local Garmin SDK 9.3.1 docs for `Gregorian.localMoment` say the Location determines timezone offset and daylight saving time rules, list Forerunner 970 as supported, and say API Level 3.3.0. The app manifest is `minApiLevel="4.2.0"` and product `fr970` in `~/workspace/owm-weather-970/manifest.xml:3-5`.
- The SDK example converts a UTC Moment at latitude 38.85391, longitude -94.79630 with `Gregorian.localMoment`, then reads forecast-location fields with `Gregorian.info(local, Time.FORMAT_SHORT)`.

Limits that remain unproven until simulator and device tests:

- Whether `localMoment` returns Null for ocean, polar, disputed-border, or invalid coordinates.
- Whether its timezone database matches every provider IANA timezone at political boundaries.
- Whether simulator timezone behavior matches Christopher's Forerunner 970.
- Garmin does not expose an IANA timezone name in the opened LocalMoment API. Do not invent one. Store provider-supplied IANA name separately when available.

## Current code findings

### Storage has no timezone identity

- `Wx.mc:8-13`: compact shapes store current timestamp, sunrise, sunset, hourly `dt`, and daily `dt`, but no timezone name, UTC offset, valid-period end, forecast-location identity, or location source.
- `OwmService.mc:864-930`: main cache stores `cur`, `hr`, `dy`, `src`, fetch times, air, MET next, and related fields, but does not bind the forecast to coordinates plus timezone identity as one cache key.
- `OwmService.mc:875-884`: Place 2 summary stores timestamp, temp, condition, pop, and coordinate key only. No provider, timezone, local date, sunrise, or sunset.
- `OwmService.mc:438-453`: previous forecast summary stores fetch time and pop values only. No provider, location, or timezone identity.

Result: derived Daily, Today, Tomorrow, What Changed, and Places data can survive travel, manual-coordinate change, provider change, Place change, or watch timezone change without complete invalidation.

### Location source is lost

- `OwmService.mc:130-168`: manual lat/lon override wins, then Garmin Weather observation location, then Position, then stored `loc`.
- The chosen source is not stored.

Result: code cannot distinguish current GPS location, manual coordinates in another timezone, stale stored location, and Place 2 coordinates. Calendar grouping therefore uses watch-local time for all of them.

### Provider parsers keep epoch but drop timezone

| Provider path | Current behavior | Gap |
|---|---|---|
| OpenWeatherMap One Call current | `Wx.mc:92-126` stores fetch `now`, sunrise and sunset epoch. It ignores provider `dt`, `timezone`, and `timezone_offset` if present. | Current valid time can look newer than provider data. Timezone identity lost. |
| OpenWeatherMap One Call hourly | `Wx.mc:128-142` stores `dt` epoch. | No valid end, timezone identity, or location binding. |
| OpenWeatherMap One Call daily | `Wx.mc:144-164` stores daily `dt` epoch. | Daily wall-clock convention is assumed by later display, not normalized to a forecast-location date. |
| OpenWeatherMap free current | `Wx.mc:167-212` stores fetch `now`, sunrise and sunset epoch. It ignores provider `dt` and numeric `timezone`. | Offset identity lost. Fixed offset is not a DST rule. |
| OpenWeatherMap free forecast | `Wx.mc:215-258` stores three-hour `dt` epoch, then groups Daily by `dt - (dt % 86400)`, which is UTC midnight, and stores UTC noon. | Wrong local day for most locations. Example: 8PM PST Jan 1, 2027 is 4AM UTC Jan 2, 2027, so evening weather is grouped as Jan 2. |
| MET dictionary | `Wx.mc:2340-2440` parses ISO time to epoch, then `deriveDaily` by watch-local day. | Forecast-location day is wrong for manual or Place coordinates outside watch timezone. |
| MET text | `Wx.mc:2601-2683` parses ISO time to epoch, then `deriveDaily` by watch-local day. | Same issue. |
| NWS text and dictionary | `Wx.mc:2684-2854` parses `startTime` offset to epoch, ignores `endTime`, then `deriveDaily` by watch-local day. `OwmService.mc:611-638` reads only `forecastHourly` from points and ignores point `timeZone`. | Valid period and IANA timezone identity lost. |
| Open-Meteo | `OwmService.mc:593-602` correctly requests `timezone=auto` and `timeformat=unixtime`. `Wx.mc:2869-3050` stores unixtime epoch, ignores returned `timezone`, `utc_offset_seconds`, `timezone_abbreviation`, and current valid time, then `deriveDaily` by watch-local day. | Good epoch request, missing timezone identity and forecast-location grouping. |
| Pirate Weather | `OwmService.mc:766-842` stores hourly and daily `time` epoch and first daily sunrise/sunset. It ignores top-level `timezone`, `offset`, and `currently.time`, and stores fetch `now` as current timestamp. | IANA identity and provider valid time lost. Daily high/low windows are not midnight-to-midnight. |
| Bright Sky DWD | No Bright Sky or DWD parser exists in current `source/*.mc`; grep on 2027-01-01 found only color comments containing “bright”. | New parser must parse offset-bearing ISO timestamps to epoch and must not use presentation timezone as calendar truth unless verified. |

### Watch-local calendar helpers

- `Wx.mc:342-361`: `hour12` and `hour12Short` use `Time.Gregorian.info(new Time.Moment(dt), ...)` with no Location, so labels are watch-local.
- `Views.mc:722-738`: Hourly and Daily labels use watch-local Gregorian info.
- `Wx.mc:362-387`: `localMidnight` and `tomorrowStart` are watch-local. `tomorrowStart` uses local midnight plus 90,000 seconds, then snaps, which can find a 25-hour fall-back day start only when watch timezone equals forecast timezone.
- `Wx.mc:395-426`: Smart Tomorrow uses watch-local tomorrow boundaries.
- `Wx.mc:894-896`: score-window darkness uses watch-local hour.
- `Wx.mc:977-1102`: ranked slots set daypart bounds as watch-local midnight plus fixed 5, 12, 17, and 21 hours in epoch seconds.
- `Wx.mc:1104-1115`: Today range uses watch-local midnight plus fixed 5 and 21 hours.
- `Wx.mc:1117-1140`: earlier-today merge uses watch-local day and caps retained entries at 24. A fall-back day can need 25 hourly entries.
- `Wx.mc:1194-1223`: `daySegments` uses fixed `dayStart + 86400` and six-hour epoch buckets. This is wrong for 23-hour and 25-hour DST days and for wall-clock segments.
- `Wx.mc:1246-1300`: Tomorrow dayparts use fixed epoch bounds from watch-local tomorrow midnight.
- `Views.mc:1221-1224`: Tomorrow best range uses tomorrow start plus fixed 5 and 21 hours.
- `Views.mc:1090-1113`: next-dry classification uses watch-local today plus fixed 86,400 and 172,800 seconds. DST and other-timezone dates can shift.
- `Wx.mc:2245-2271`: `deriveDaily` groups by watch-local midnight and stores daily timestamp as local midnight plus 43,200 seconds. On a DST day that is 11AM or 1PM local, although the date label may still match. Daily high, low, and pop come only from stored hourly entries, so partial days can look complete.

Fixed epoch offsets from midnight are not wall-clock boundaries after a DST transition. Example: on a spring-forward day, midnight plus 12 hours epoch is 1PM wall time if the offset increased by one hour after midnight. Dayparts must be constructed as local wall times and converted boundary by boundary.

### ISO parsing

- `Wx.mc:2178-2212`: `isoEpoch` parses fixed-position ISO date/time and optional offset at fixed positions.
- It has no fractional-seconds handling, no timezone abbreviation handling, and no range validation for month, day, hour, minute, second, or offset.
- If no offset is present, it treats the value as UTC.
- `Tests.mc:694-696` checks epoch zero and one offset equivalence only.

Proposal: reject or mark N/A any provider timestamp that is not epoch, `Z`, or explicit numeric offset, unless the provider official docs define another exact format and tests cover it. Never guess a missing offset as forecast-local time.

### OpenWeatherMap request boundaries

- `OwmService.mc:230-234`: `dayStart` subtracts watch-local clock fields once, with no snap loop. Near DST midnight it can be wrong.
- `OwmService.mc:356-375`: Today request starts at watch-local `dayStart`, count 1.
- `OwmService.mc:386-437`: hourly pages start at current epoch hour floor and advance by page size times 3,600 seconds. Epoch paging is correct for hourly instants.
- `OwmService.mc:477-518`: daily pages start at watch-local `dayStart`; later starts add page size times 86,400 seconds. Across DST, daily page starts drift in wall-clock time and can request the wrong local day boundary.

Proposal: daily request starts must be forecast-location local midnights converted to epoch, one date at a time. Do not add 86,400 seconds to get the next local date.

### Places, What Changed, alerts, sunrise, sunset, cache age

- Places: `Wx.mc:3120-3155` stores Place 2 name, lat, lon and summary coordinate key only. Display is current summary only. If Places later shows local time, date, sunrise, sunset, Today, or Tomorrow, it needs forecast-location timezone identity.
- What Changed: `Wx.mc:3089-3109` compares max pop over the next 43,200 epoch seconds with a previous summary that has no provider, location, or timezone identity. Provider or location change can compare unlike forecasts.
- Alerts: `Wx.mc:3226-3253` computes `fire = eventEpoch - lead * 60`. That epoch arithmetic is correct. `Wx.mc:3256-3303` dedupes by rule and event epoch and prunes by epoch. `App.mc:51-80` and `App.mc:105-192` schedule by epoch fire time. Watch-local hour is used only for background delay policy.
- Sunrise and sunset mood: `Wx.mc:1493-1506` uses epoch windows from 45 minutes before to 30 minutes after. That is correct if provider epochs are correct and belong to the forecast location and date.
- Missing sunrise or sunset is stored as 0 in several parsers, for example `Wx.mc:117-118` and `Wx.mc:199-202`. Mood requires both values greater than 0. Display must be N/A, not 0 and not dash dash.
- Cache age: `Wx.mc:2043-2053` and `Views.mc:500-516` use epoch differences. That part is timezone-independent.
- Foreground stale check: `App.mc:83-94` uses fetch epoch difference, which is correct for age, but it does not check provider, location, or timezone identity.
- Cap day: `Wx.mc:1901-1909` uses `now / 86400`, a UTC day. That is acceptable only if the internal cap is explicitly defined as UTC day. It must not be described as local day.
- Background tasks: `Wx.mc:1910-1929` and `App.mc:181-188` use watch-local hour and a watch-local today start. Night delay policy can remain watch-local because it is about user disturbance. Today high/low freshness must use forecast-location date identity, not watch date.

## Official provider timestamp and timezone fields

Official docs opened live 2027-01-01. Search snippets were not used as proof.

| Provider | Official timestamp fields | Forecast-location timezone or offset | DST behavior and required conversion |
|---|---|---|---|
| Open-Meteo | `timeformat=unixtime` timestamps are seconds since 1970-01-01 00:00 UTC. Current object has valid `time`. | `timezone=auto` resolves timezone from coordinates. Response returns resolved timezone identifier, abbreviation at request time, and `utc_offset_seconds`. | Official docs say `utc_offset_seconds` is resolved at request time and fixed throughout the response, including across DST transitions. ISO timestamps and daily boundaries use that fixed offset and ignore DST changes inside the range. For DST-aware local times, request unixtime and convert using returned `timezone` in the application. Keep unixtime, store IANA name once, never use fixed offset as a DST rule, and derive Daily from hourly epoch across transitions. |
| MET Norway | Locationforecast timestamps are UTC. Symbols and precipitation are period data for next 1, 6, or 12 hours. | Inspected official FAQ does not supply forecast-location timezone. It says local conversion needs country, timezone, DST determination, and UTC plus timezone plus DST, and suggests a place database such as GeoNames. | Parse UTC ISO to epoch. Store valid period end from next_1_hours, next_6_hours, or next_12_hours where used. Use Garmin LocalMoment from coordinates for calendar grouping. If LocalMoment fails, calendar fields are N/A for manual or Place location. |
| Bright Sky DWD | `/weather` returns hourly records for `date` to `last_date`. `date` and `last_date` are ISO 8601 and may contain time and UTC offset. Record `timestamp` is ISO 8601 date-time, example `2023-08-07T12:30:00+00:00`. | `tz` is a tz database name for presentation and for parsing `date` and `last_date` unless explicit offsets are present. If `tz` is omitted but `date` has an explicit offset, that offset is used as timezone. Otherwise default is UTC. | Request in UTC or with explicit offsets, parse timestamp to epoch, and do not let Bright Sky presentation timezone define app calendar grouping unless it is the verified forecast-location IANA timezone. Bright Sky does not replace MET timezone identity in MET plus DWD. |
| NWS | Points returns `forecastHourly` for hourly periods over the next seven days. Forecast period `startTime` and `endTime` are date-time values for the valid period. | Point schema includes `timeZone` string. Observation station and zone schemas use `iana-time-zone-identifier` format. Current code ignores point `timeZone`. | Store point `timeZone` when present. Parse both start and end to epoch. Preserve repeated fall-back hours through different offsets. Use forecast-location calendar grouping. Recheck points periodically because office and grid mapping can change. |
| OpenWeatherMap free | 5-day forecast `list.dt` is Unix UTC. `list.dt_txt` is ISO UTC. `city.sunrise` and `city.sunset` are Unix UTC. | `city.timezone` is shift in seconds from UTC. Inspected official free forecast docs do not provide an IANA timezone name. | Store numeric offset as request-time identity only. It is not a future DST rule. Use Garmin LocalMoment from coordinates for calendar grouping. Group three-hour blocks by forecast-location local date, never UTC date. |
| OpenWeatherMap One Call | Current, hourly, and daily `dt` are Unix UTC. Current and daily sunrise and sunset are Unix UTC and may be absent in polar midnight sun or polar night. | `timezone` is timezone name for requested location. `timezone_offset` is shift in seconds from UTC. | Store IANA name once and offset as request-time check. Normalize daily record to forecast-location calendar date. Official field list does not state daily `dt` wall-clock convention such as local noon or UTC noon, so do not assume it. Validate daily date against sunrise or sunset local date when present; if conflict cannot be resolved, Daily date is N/A. |
| Pirate Weather | `time` is when the data point begins in UNIX time. Currently is current time, minutely aligns to top of minute, hourly aligns to top of hour, daily aligns to midnight of current day in current timezone. Daily sunrise and sunset are UNIX time. | Top-level `timezone` is timezone name for requested location and determines hourly and daily block starts and summaries. `offset` is timezone offset from UTC in hours at requested time. | Store IANA name once. Do not use request-time `offset` as a future DST rule. Normalize daily by forecast-location date. Daily high is 6:01AM to 6:00PM local, low is 6:01PM to 6:00AM local, max and min are 12:00AM to 11:59PM local, summary and icon use 6:00AM to 6:00AM local for normal forecast requests. For calendar Daily high/low, use `temperatureMax` and `temperatureMin` when present; do not rename daytime high and overnight low as calendar high/low. |

## Standard resolution design

### Data model

Keep compact weather arrays, but add one metadata record per main forecast and one per Place summary. Do not store timezone strings per hour.

Proposed metadata fields:

| Field | Meaning |
|---|---|
| provider | Selected provider code that produced the forecast. |
| latE5, lonE5 | Forecast coordinates rounded to a stable integer key, for example degrees times 100000. |
| sourceKind | Current GPS, Garmin observation location, manual override, stored location, or Place. |
| tzName | Provider IANA timezone name when supplied, otherwise empty string. |
| providerOffsetSec | Provider request-time offset when supplied, otherwise missing sentinel. |
| fetchEpoch | When the app fetched the data. |
| validEpoch | Provider current valid time when supplied, otherwise fetch epoch labeled as fetch time internally. |
| watchOffsetSec, watchDstSec | Watch offset and DST at fetch, used only for fallback validity and cache invalidation. |
| dailyDateKeys | Forecast-location date key per daily record, for example YYYYMMDD integer, or derive from daily start epoch plus metadata coordinates. |

Hourly entry should add valid end epoch where the provider supplies or defines it:

- NWS: `endTime`.
- MET: start plus next_1_hours, next_6_hours, or next_12_hours period used.
- OpenWeatherMap free: start plus 3 hours for the three-hour block, displayed as a range.
- Bright Sky DWD: hourly record timestamp plus the precip probability window actually used, hourly or six-hour merged span.
- Open-Meteo, One Call hourly, Pirate hourly: start plus 1 hour only where the field definition supports that window; precip probability window remains provider-specific from Gap 1.

Daily entry should store forecast-location date key and, where derived from hourly, local day start epoch and next local day start epoch. Do not store a fake noon timestamp as identity.

### Conversion rules

1. Parse provider timestamps to epoch seconds UTC at the parser boundary.
2. Sort and dedupe by epoch and valid end, never by wall-clock label.
3. Convert epoch to forecast-location calendar fields with `Gregorian.localMoment(new Position.Location({:latitude => lat, :longitude => lon, :format => :degrees}), new Time.Moment(epoch))`, then `Gregorian.info(localMoment, format)`.
4. Construct local wall-clock boundaries, such as 5AM, noon, 5PM, 9PM, and midnight, by finding the epoch whose forecast-location fields match that date and wall time. Implementation may binary search or snap from an estimate, but tests must prove spring-forward, fall-back, date-line, and half-hour or 45-minute offset cases.
5. Never compute tomorrow as today plus 86,400 seconds. Tomorrow is the next forecast-location calendar date. Its length may be 23, 24, or 25 hours for one-hour DST changes, and other lengths are possible for historical or political changes.
6. Never compute dayparts as midnight plus fixed seconds across DST. Convert each wall-clock boundary separately.
7. Daily aggregation interval is forecast-location local midnight to next local midnight. Partial coverage is N/A for missing high, low, or precip percent parts, per Gap 3.
8. Provider daily records normalize to forecast-location date key. Do not assume UTC noon or local noon.
9. Sunrise and sunset epochs display in forecast-location timezone. Missing sunrise or sunset is N/A. Polar day and polar night must not fabricate sunrise or sunset.
10. Alert lead time remains epoch arithmetic: `fireEpoch = eventEpoch - leadMinutes * 60`. Message minutes remaining are `(eventEpoch - nowEpoch) / 60`, rounded by existing display rule.
11. Cache age and stale checks remain epoch differences. Identity checks are separate from age checks.

### Current location and watch timezone matching

Default rule: always use forecast-location conversion, even for current GPS location. This avoids special cases after travel, manual override, stored location, or watch timezone lag.

Watch timezone fallback is allowed only when all are true:

- Source kind is current GPS or Garmin observation location, not manual override, stored location, or Place.
- `localMoment` returns Null or conversion fails.
- Provider timezone identity or provider offset, when supplied, matches watch offset and DST state at fetch time.
- The forecast horizon does not cross a DST transition that would make watch and forecast rules diverge, or the app revalidates before crossing it.

If those conditions are not met, calendar fields are N/A. Epoch-relative fields may still show, for example rain in 3 hours, alert in 30 min, and cache age.

### Places and manual coordinates

- Manual override and Place 2 always use their own coordinates for LocalMoment conversion.
- Today and Tomorrow for a Place mean that Place's local date, even if it differs from watch date by one calendar day.
- Place summary cache key includes provider, coordinates, source kind, timezone name or empty marker, and fetch epoch.
- If Place timezone conversion fails, show current temp and condition only if epoch identity is valid; date, local time, sunrise, sunset, Today, Tomorrow, and Daily are N/A.

### Missing timezone rule

- If provider supplies IANA timezone but Garmin conversion fails, do not use fixed offset beyond the instant it describes. Calendar grouping is N/A unless a tested transition table for that exact IANA zone is available.
- If provider supplies only fixed offset, use it as a consistency check at request time, not as a DST rule.
- If provider supplies no timezone, as with MET, use Garmin LocalMoment from coordinates. If that fails, manual and Place calendar fields are N/A; current GPS may use the watch fallback rule above.
- Never silently label watch-local time as forecast-location local time.

### DST cases

Spring forward, 23-hour day:

- One wall-clock hour does not exist. Do not fabricate a column or value.
- Hourly epoch sequence remains continuous. Labels jump over the skipped hour.
- Daily aggregation uses 23 hours of coverage for a complete day.
- Daypart boundaries after the transition convert from wall time, so noon is still noon.

Fall back, 25-hour day:

- One wall-clock hour repeats with two distinct epochs and different offsets.
- Preserve both entries in epoch order. The same label may appear twice.
- Do not dedupe by label, date plus hour, or local timestamp string.
- Daily aggregation uses 25 hours of coverage for a complete day.
- Earlier-today merge must retain up to 25 hourly entries for that date, plus provider step differences.

Date line:

- Forecast-location date may be one day ahead or behind watch date.
- Today, Tomorrow, Daily labels, sunrise, and sunset use forecast-location date.
- Cache identity includes coordinates and timezone identity so crossing the date line invalidates derived calendar data even if weather values are similar.

Travel and timezone change:

Invalidate derived Daily, Today, Tomorrow, What Changed, Places summary, and alert transition cache when any identity part changes:

- provider
- rounded forecast coordinates
- source kind
- provider timezone name
- provider offset state at fetch
- watch offset or DST state, if watch fallback was used
- manual override coordinates
- Place coordinates

Raw epoch hourly data may be reused only if provider, coordinates, source kind, and timezone identity are unchanged and cache age is still within the selected refresh interval. Otherwise refetch or show N/A for calendar fields.

### Sunrise, sunset, and mood

- Store sunrise and sunset as epoch or missing sentinel, never 0 as a real time.
- Display sunrise and sunset in forecast-location timezone.
- Mood window remains epoch based: 45 minutes before to 30 minutes after sunrise or sunset, clear or broken conditions only, severe weather overrides, Pro only.
- If sunrise or sunset belongs to a different forecast-location date than the current screen date, do not use it for that screen's label. Refetch or show N/A.
- Polar midnight sun and polar night: sunrise or sunset may be absent. Show N/A and do not infer day or night from watch timezone.

### Alerts

- Event detection uses epoch-ordered hourly entries and valid periods.
- Fire time is event epoch minus lead minutes.
- Dedupe key should include rule, event epoch, provider, rounded coordinates, and timezone identity, so travel or provider change does not suppress or duplicate the wrong alert.
- Prune fired keys by epoch.
- If forecast identity changes before fire time, recompute transitions from the new forecast. Do not fire from stale identity data.

### What Changed

- Previous summary must store provider, coordinates, source kind, timezone identity, fetch epoch, valid epoch, and the exact comparison window start and end epoch.
- Compare only when identity matches and windows overlap by epoch.
- If identity differs, show No earlier forecast or N/A according to existing copy rules. Do not compare unlike forecasts.

## Options if Garmin conversion is not enough

Garmin does provide coordinate-based LocalMoment conversion on Forerunner 970 according to official SDK docs, but it does not expose IANA name. If simulator or device tests show wrong offsets, Null results, or political-boundary mismatch, options are:

| Option | Gain | Cost or risk |
|---|---|---|
| Provider IANA name plus tested transition table for zones actually returned | Exact provider timezone identity | Storage and update burden; incomplete zone coverage becomes N/A |
| Provider daily boundaries only where official docs define them | Less conversion code | Inconsistent across providers; Open-Meteo daily boundaries ignore DST inside range |
| Fixed offset only | Smallest code | Wrong after DST transition; not acceptable for Today, Tomorrow, Daily, or dayparts across transition |
| Restrict manual and Place calendar screens to N/A when conversion fails | Honest and simple | Less useful for travel planning |
| Backend timezone lookup | Complete timezone database | Conflicts with lightest or zero-server preference, identifier rules, privacy, uptime, and cost |

Recommendation: use Garmin LocalMoment first, store provider IANA name when supplied for identity and audit, and fail calendar fields to N/A if conversion or identity validation fails. Do not add a backend for Gap 11.

## Memory and storage impact

- One metadata record per main forecast and one per Place summary.
- Timezone string stored once, typically a short IANA name, not per hour.
- Coordinates stored as two integers in metadata. Existing stored `loc` can be migrated or replaced after approval.
- Hourly valid end adds one number per hourly entry if stored. If memory tests fail, store valid end only for NWS, MET period data, OpenWeatherMap free three-hour blocks, and Bright Sky six-hour precip spans, and derive one-hour ends for true hourly providers.
- Daily date key adds one integer per daily entry, or daily start and end epochs add two integers per daily entry.
- No per-hour timezone string, no transition table in the recommended design.
- Exact byte impact is unverified until simulator memory tests measure it. Implementation must report headroom before and after.

## Simulator and device tests

Simulator gate must include:

1. OpenWeatherMap free grouping at 8PM PST Jan 1, 2027 equals Jan 2, 2027 UTC, grouped as Jan 1 local.
2. Manual coordinates in another timezone while simulator watch timezone remains America/Los_Angeles.
3. Place 2 across the date line, forecast date one day ahead and one day behind watch date.
4. America/Los_Angeles spring-forward day, 2027-03-14, 23-hour Daily aggregation, skipped hour not fabricated, noon daypart boundary still wall-clock noon.
5. America/Los_Angeles fall-back day, 2027-11-07, 25-hour Daily aggregation, repeated hour preserved twice in epoch order.
6. Half-hour and 45-minute offset locations, for example Asia/Kolkata and Asia/Kathmandu, with Hourly labels, Daily grouping, and dayparts.
7. Southern hemisphere DST, for example Australia/Sydney or Pacific/Auckland, where DST direction is opposite northern hemisphere.
8. Provider parser fixtures for Open-Meteo, MET, Bright Sky DWD, NWS, OpenWeatherMap free, OpenWeatherMap One Call, and Pirate with timezone fields present, missing, and conflicting.
9. NWS fall-back periods with same wall label and different offsets, both preserved, valid end stored.
10. MET next_1_hours, next_6_hours, and next_12_hours valid ends, with Daily grouping by forecast-location date.
11. Bright Sky request in UTC, timestamp offset parsed to epoch, presentation timezone not used as calendar truth.
12. Pirate daily normalization, temperatureMax and temperatureMin used for calendar high/low, daytime high and overnight low not renamed.
13. Open-Meteo fixed `utc_offset_seconds` across DST transition ignored for grouping; unixtime plus returned timezone identity used.
14. Sunrise and sunset missing, polar day, polar night, and sunrise or sunset on adjacent forecast-location date.
15. Alert lead time across spring forward and fall back, fire epoch equals event epoch minus lead, dedupe includes identity.
16. Cache invalidation on travel, watch timezone change, manual coordinate change, provider change, Place coordinate change, and source-kind change.
17. What Changed identity mismatch shows no comparison.
18. Settings save and reopen for manual coordinates, Place 2, provider, and Use Pro, with metadata migration from old cache.
19. Memory headroom before and after metadata, valid end, and daily date key storage.
20. No text overlap and no text outside watch face circle for repeated hour labels, date-line labels, N/A calendar fields, and Place local date labels.

Device proof on Christopher's Forerunner 970 must include:

- Current location in America/Los_Angeles with Open-Meteo default.
- Manual coordinates in another timezone, then back to current location.
- Place 2 in another timezone.
- Provider switch among Open-Meteo, MET plus DWD, NWS, OpenWeatherMap free or One Call, and Pirate, with calendar labels checked against forecast-location local time.
- Cache after travel or watch timezone change, simulated by manual coordinate and timezone setting change if travel is not available.
- Alert lead time test with a near transition or seeded forecast, without firing a false user alert.

Simulator pass is not device proof.

## Approved Gap 11 implementation proposal

Christopher approved this exact Gap 11 implementation proposal Jan 1, 2027:

1. Store all weather instants as Unix epoch seconds UTC.
2. Add one forecast metadata record per main forecast and Place summary with provider, rounded coordinates, source kind, provider IANA timezone name when supplied, provider request-time offset when supplied, fetch epoch, provider valid epoch when supplied, and watch offset and DST at fetch.
3. Use Garmin `Gregorian.localMoment(Position.Location, Time.Moment)` plus `Gregorian.info(LocalMoment, format)` for forecast-location calendar conversion for current, manual, stored, and Place coordinates.
4. Use watch timezone only as a fallback for verified current location when LocalMoment fails and provider identity or offset matches watch offset and DST, with no DST transition divergence in the horizon. Otherwise calendar fields are N/A.
5. Replace watch-local `hour12`, `localMidnight`, `tomorrowStart`, `daySegments`, `deriveDaily`, Today, Tomorrow, Hourly labels, Daily labels, next-dry classification, score darkness hour, and daypart bounds with forecast-location conversion.
6. Construct midnight and daypart boundaries as forecast-location wall times converted boundary by boundary. Never add 86,400 seconds to get tomorrow and never add fixed seconds from midnight to get noon, 5PM, or 9PM across DST.
7. Preserve repeated fall-back hour entries and do not fabricate skipped spring-forward hour entries.
8. Normalize provider daily records to forecast-location date key. Do not assume UTC noon or local noon. Partial Daily coverage is N/A for missing parts.
9. Parse and store valid period end for NWS, MET period data, OpenWeatherMap free three-hour blocks, and Bright Sky precip windows. Derive one-hour end only for true hourly fields.
10. Store provider timezone identity for Open-Meteo, NWS, OpenWeatherMap One Call, and Pirate. Store numeric offset only as request-time identity for OpenWeatherMap free and Pirate offset. MET and Bright Sky rely on coordinates plus LocalMoment; Bright Sky presentation timezone is not calendar truth.
11. Invalidate derived Daily, Today, Tomorrow, What Changed, Places summary, and alert transition cache on provider, coordinate, source-kind, timezone identity, manual override, Place, or relevant watch offset or DST change.
12. Keep alert lead times, cache age, stale checks, sunrise and sunset mood windows, and What Changed windows in epoch arithmetic. Add identity to alert dedupe and What Changed comparison.
13. Show missing sunrise, sunset, timezone conversion, or calendar grouping as N/A. Never show watch-local time as forecast-location local time.
14. Implementation reports exact behavior, simulator gate, memory headroom, and device proof separately; Design syncs spec, docs, store, hero, and settings documentation. Do not claim device proof from simulator pass.

## Sources opened live 2027-01-01

- Garmin Gregorian: https://developer.garmin.com/connect-iq/api-docs/Toybox/Time/Gregorian.html
- Garmin LocalMoment: https://developer.garmin.com/connect-iq/api-docs/Toybox/Time/LocalMoment.html
- Garmin ClockTime: https://developer.garmin.com/connect-iq/api-docs/Toybox/System/ClockTime.html
- Open-Meteo docs: https://open-meteo.com/en/docs
- MET Locationforecast FAQ: https://docs.api.met.no/doc/locationforecast/FAQ.html
- Bright Sky OpenAPI: https://api.brightsky.dev/openapi.json
- NWS API docs: https://www.weather.gov/documentation/services-web-api
- NWS OpenAPI: https://api.weather.gov/openapi.json
- OpenWeatherMap 5 day forecast: https://OpenWeatherMap.com/forecast5
- OpenWeatherMap One Call 3.0: https://openweathermap.org/api/one-call-3
- Pirate Weather Data Blocks: http://docs.pirateweather.net/en/dev/API/data-blocks/
