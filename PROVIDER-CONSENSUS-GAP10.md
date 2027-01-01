# Weather To Go Gap 10: Provider Consensus

Status: removal approved Jan 1, 2027. Implementation/proof owed; not claimed live.
Date: Jan 1, 2027.

## Simple conclusion

Gap 10 is not only that some fields cannot be averaged. The deeper question is whether Provider Consensus should exist at all.

Current app shows one invented line, `Providers agree NN%`, at the bottom of the Pro Tomorrow screen. It does not show which providers were compared, what each provider said, the valid time, the rain-percent window, or whether the data is current. Christopher correction Jan 1, 2027: gaps and data must actually be shown to the user, and changing provider obviously changes conditions. That is expected.

Recommendation: **remove Provider Consensus completely** unless Christopher explicitly wants a real provider-comparison feature. Removal means no agreement score, no extra consensus fetches, no setting, no stored consensus, and no docs, store, hero, or preview claim. Places remains separate. Selected provider remains the only weather source shown, with no silent provider switch.

If Christopher wants comparison, do not repair the agree percent. Replace it with exact provider count, temperature range, same-window precip-percent range, and normalized condition votes. That is a larger feature with extra fetches, payload, cache, attribution, and layout cost.

## Where user sees it now

Exact current display:

- Pro Tomorrow screen only in inspected code.
- `Views.mc:1263-1270` draws one centered `FONT_XTINY` line at y=330, maximum width 340.
- If no Place 2, line is only `Wx.consensusText()`.
- If Place 2 exists, line is `Places text · Providers agree NN%`, combining two unrelated features on one line.
- Provider footer and page dots are drawn after screen content at `Views.mc:483-484`; footer y is h-82 and dots y is h-38 at `Views.mc:489-532`. On 454 px class screen this puts consensus, footer, and dots in one crowded bottom stack.
- `Wx.mc:3052-3061` returns `Providers agree NN%`, or `Provider agreement unavailable` when stored data is missing or provider count is below 2.
- Setting off does not hide stored text. `Views.mc:1263-1270` calls `consensusText()` unconditionally. Setting only gates new queueing in `OwmService.mc:939-941`.

Preview and store evidence:

- Current local Pro sheet `~/workspace/your_files/owm-weather-970/weather-to-go-pro-v110.png` shows Tomorrow watch with `Providers agree 82%` under Evening row.
- Current local hero `~/workspace/your_files/owm-weather-970/listing-v110/hero-1440x720-v110.jpg` shows same Tomorrow watch and `Providers agree 82%`. Hero bullet text does not name Provider Consensus.
- Current local Preview 02 `~/workspace/your_files/owm-weather-970/listing-v110/preview-02-pro-clear-720-v110.jpg` includes same Tomorrow watch, small but present.
- Current local Preview 06 `~/workspace/your_files/owm-weather-970/listing-v110/preview-06-tomorrow-720-v110.jpg` clearly shows `Providers agree 82%` under Evening row.
- Store draft `STORE-DESCRIPTION.md` does not mention Provider Consensus in inspected Jan 1, 2027 file. It still contains other superseded provider and government-alert claims, separate sync issue.
- Public docs do claim it: `index.html:2` lists provider consensus in Pro summary and Pro bullet; `README.md:5` lists it; `SPEC.md:49` lists it; `settings.html:36` lists `Provider consensus (Pro) On`.
- Private README claims it in multiple places, including Tomorrow Places plus Consensus line and trial defaults.

Therefore removal requires preview and hero regeneration, docs and settings sync, and private checklist sync. Store draft needs no consensus deletion, but must be rechecked before upload because listing copy and photos must agree.

## Current code behavior

### Fetch queue

- Consensus jobs queue only after a successful non-OpenWeatherMap main provider parse reaches `queueJobs()` at `OwmService.mc:925-929`.
- `queueJobs()` returns immediately when not foreground at `OwmService.mc:933-934`.
- Consensus requires Pro tier, `consensusOn` true, and memory mode not Lite at `OwmService.mc:939-941`.
- Selected provider summary is reused from stored current array at `OwmService.mc:942-943`: `[temp10, popPct, condId]`.
- Candidate list is MET, NWS, OpenWeatherMap, Open-Meteo at `OwmService.mc:944-945`.
- Selected provider is skipped at `OwmService.mc:947`.
- OpenWeatherMap candidate is skipped without key at `OwmService.mc:949-951`.
- Open-Meteo candidate is always skipped at `OwmService.mc:952`, even in Free where Open-Meteo was previously allowed. This conflicts with Jan 1, 2027 decision Open-Meteo enabled Free and Pro and default.
- Pirate Weather and WeatherAPI are not consensus candidates. WeatherAPI removal is approved for Weather To Go; Pirate remains approved provider but is absent from consensus.
- NWS candidate uses crude latitude and longitude bounding box at `OwmService.mc:953-957`, not exact coverage.
- MET candidate is skipped while `metNext` cache time is in future at `OwmService.mc:962-971`. Cached MET summary is not reused as a vote; provider simply disappears from count.
- Places job queues after consensus jobs at `OwmService.mc:974-981`, using selected provider and Place 2 coordinates. Places is not consensus and must not be removed by Gap 10 removal.
- Jobs run sequentially through `nextJob()` at `OwmService.mc:983-1012`.
- If selected provider is OpenWeatherMap, main fetch uses task chain and inspected code never calls `queueJobs()` from that path. Consensus and Places therefore do not refresh when OpenWeatherMap is selected. Old consensus can remain displayed.
- If selected provider is MET and main MET cache hits, `start()` finishes before `queueJobs()` at `OwmService.mc:84-107`. Consensus does not refresh on that cycle.

### Summary fields and valid time

- Summary shape is only `[temp10, pop, condId]` per provider at `Wx.mc:3063-3065`.
- No provider id, location key, fetched time, provider valid time, precip window, condition word, wind, or field source is stored in summary.
- Current array semantics are defined at `Wx.mc:8-13`: temp Celsius x10, condition id, precip percent at index 12.
- Parsers stamp current array time as fetch `now`, not provider valid time. Examples: OpenWeatherMap One Call `Wx.mc:108-125`, free current `Wx.mc:187-211`, MET text `Wx.mc:2664-2672`, NWS text `Wx.mc:2738-2746`, Open-Meteo `Wx.mc:2933-2958`.
- MET and NWS current period is first period with start at or after `now - 3600`, so temp and condition can describe a period that began up to one hour ago.
- Open-Meteo current temp is current model value, but precip percent is copied from first retained hourly entry at `Wx.mc:2946-2948`. That hourly precip percent is preceding-hour probability under approved Gap 1 semantics.
- MET precip percent comes from chosen next 1, 6, or 12 hour section in text parser at `Wx.mc:2628-2650`. Window is discarded.
- NWS precip percent is current hourly period probability at `Wx.mc:2714-2727`.
- OpenWeatherMap consensus candidate uses free current endpoint at `OwmService.mc:603-608`, not One Call and not free forecast. Free current parser does not read a precip probability from response. It copies old stored current precip percent at `Wx.mc:187-191`. That old value can belong to selected provider, previous provider, previous location, or previous fetch. This is a correctness bug, not a valid OpenWeatherMap vote.
- OpenWeatherMap selected main summary has same issue: One Call current and free current parsers copy old precip percent at `Wx.mc:105-109` and `Wx.mc:187-191`, instead of using aligned hourly or 3-hour forecast period.
- Pirate current precip percent is parsed in `OwmService.mc:814-836`, but Pirate is never fetched as consensus candidate. It can only contribute when selected main provider.
- Condition vote uses numeric `condId` only through wet versus dry classification. Gap 9 research found current condition normalization incomplete and unknown defaults to cloudy in several paths. Consensus condition meaning therefore depends on Gap 9 approval and implementation.

### Storage and stale behavior

- Consensus storage shape is `[ts,n,agreePct,tempSpread10,popSpread]` at `Wx.mc:3050-3051`.
- Temp spread and precip spread are stored but never displayed.
- `consensusText()` ignores timestamp age, location, selected provider, provider identities, and setting state at `Wx.mc:3052-3061`.
- New consensus writes only when at least 2 summaries exist at `OwmService.mc:984-990`.
- If fewer than 2 summaries succeed, old consensus remains. It is not cleared or marked N/A.
- If user moves, changes provider, turns setting off, loses key, or providers fail, old agree percent can remain.
- Place 2 summary does store coordinate key and display checks it at `Wx.mc:3110-3157`. Consensus has no equivalent location check.
- Provider latest data is not stale under Christopher Jan 1, 2027 correction. Problem here is different: app cache can be overdue or from another location, and display does not say so.

### Formula

`consensusFromSummaries()` at `Wx.mc:3063-3090`:

1. Finds temperature low and high.
2. Finds precip-percent low and high among values at least 0.
3. Counts wet-condition votes.
4. Starts agree at `100 - tempSpreadC10 / 2`.
5. Subtracts `popSpread / 2` when any precip percent exists.
6. Subtracts 20 when some but not all conditions are wet.
7. Clamps 0 to 100.

Examples:

- Temperature spread 2 C, meaning temp10 spread 20, subtracts 10 points.
- Temperature spread 10 C subtracts 50 points.
- Precip-percent spread 40 subtracts 20 points.
- One wet provider among three subtracts another 20 points.
- Missing precip percent is excluded from spread, but provider still counts in total n and wet vote denominator.
- If all precip percents missing, formula can still produce high agree percent from temperature and condition only.
- If one provider has precip percent and others missing, precip spread is zero because only one valid value exists. Display still implies provider agreement.
- No provider publishes this score. No calibration, probability meaning, or user action threshold exists.

Current code does not average temperature or precip percent. Audit title says consensus averaging invalid, but exact current defect is invented agree percent from spreads and wet vote. Averaging would also be invalid for several fields if added.

### Tests

- Only direct consensus test is `Tests.mc:821-830`.
- It checks three summaries produce non-null result, agree percent above 50, and one summary returns null.
- No test for exact formula boundaries, missing precip, different windows, stale storage, location change, setting off, provider identities, OpenWeatherMap old precip copy, selected OpenWeatherMap queue path, MET cache disappearance, NWS outside coverage, Pirate inclusion, Open-Meteo inclusion, Places interaction, request cap, or display fit.

## Why agree percent is not useful

1. It hides actual disagreement. `82%` does not tell user whether providers differ by 1 degree, 30 precip points, rain versus clear, or all three.
2. It mixes unlike units. Celsius spread, precip-percent spread, and wet vote are converted to points by arbitrary weights.
3. It compares unlike precip windows. One-hour, 3-hour, 6-hour, and 12-hour probabilities are not same event.
4. It compares unlike valid times. Current model step, current hour, next hour, and old copied precip can be mixed.
5. It hides provider count per field. Total n can include providers with missing precip.
6. It hides which providers were eligible. Blank BYOK key, NWS region, MET cache, memory mode, foreground state, and selected provider path change the set silently.
7. It can be stale or from another location.
8. It duplicates expected provider difference. User selected one provider. Other providers differing is normal and does not prove selected provider wrong.
9. It sits on Tomorrow screen but compares current summaries, not tomorrow forecast. That placement is misleading. A current-condition agreement score does not validate tomorrow Morning, Afternoon, or Evening recommendation.
10. It costs extra fetches and payload parsing for one vague number. Screen-driven fetch rule says fetch only data screens use. If line is removed, those fetches have no screen purpose.

## Field comparability if feature remains

Rule: compare only same location, same valid period, same field definition, same accumulation or probability window, same scale, and known provider identity. Show count per field. Missing is N/A and excluded from that field denominator. Never count missing precip as 0.

| Field | Comparable? | Exact rule |
|---|---|---|
| Temperature | Yes, range only | Same valid hour or period. Show low-high and n. Median optional, average not needed. Current model step versus hourly period must align. |
| Normalized condition | Yes, votes only | Gap 9 canonical condition only. Show counts by word. N/A excluded. Do not reduce to wet versus dry only. |
| Precip percent | Only within exact window | 1-hour group separate from 3-hour, 6-hour, 12-hour, daily. Show range and n per window. Never average. Never cross-window range. |
| Precip amount | Only within exact accumulation window and type | Rain, snow, ice, total liquid are different fields. Show range only when window and type match. Not worth extra fetch for footer. |
| Wind speed | Limited | Same valid period and comparable height or gust definition. NWS text range currently reduced to max in parser, so not directly comparable without parser change. Range only. |
| Wind direction | Limited | Circular value. Do not average degrees. Cardinal-sector votes only. Not worth footer space. |
| Humidity, dew point, pressure | Technically range | Same valid time. Low user value on Tomorrow screen. Do not fetch extra fields only for consensus. |
| Feels like | No | Formulas differ and approved fallback can substitute temperature. Comparing fallback temp with apparent temp is invalid. |
| Daily high and low | No for current consensus | Partial day, timezone, native daily versus derived hourly, and horizon differ. Tomorrow-specific comparison would need full tomorrow data from every provider. |
| UV | No | Actual UV, clear-sky UV, missing UV, and different valid times are not same field. |
| AQI | No | US AQI, Norway AQI, OpenWeatherMap 1 to 5, missing regional AQI are different scales and coverage. |
| Visibility | No | Caps and model or station definitions differ. |
| Cloud cover | Limited | Definitions and layers differ. Not worth footer space. |
| Sunrise and sunset | Technically yes | Astronomical values should agree closely. No decision value. Do not fetch for consensus. |
| Government alerts | No | Feature removed Jan 1, 2027. Do not reintroduce through consensus. |

Provider-specific eligibility under approved provider set:

| Provider | Consensus vote if feature remains | Main trap |
|---|---|---|
| Open-Meteo | One vote, Free and Pro, default selected provider reused | Current temp and hourly precip valid periods differ. Air Quality separate call must not be fetched for consensus. |
| MET Norway + DWD | One combined vote, not two | MET temp and condition; DWD precip supplement only. Precip window can be hourly or 6-hour span. MET cache and Expires rules can make vote older or unavailable. |
| NWS | One vote only where coverage succeeds | US only. Hourly payload large. Points lookup cached, hourly still fetched. No AQI or UV vote. |
| OpenWeatherMap free | One vote only with user key | Temp and condition can be current, precip percent is 3-hour forecast block. Do not use free current old precip copy. |
| OpenWeatherMap One Call | One vote only with user key and One Call enabled | Hourly precip percent can join 1-hour group. Count every call against cap. No user billing warning per Christopher decision. |
| Pirate Weather | One vote only with user key | Trim payload to current and needed hourly fields. Do not fetch extend horizon only for consensus. AQI excluded. |

No silent provider switch: consensus fetch failure never changes selected provider, main forecast, Today, Tomorrow, alerts, or Places. Blank key means provider excluded. NWS outside coverage means excluded. MET cache means either reuse timestamped summary within provider rules or exclude and show count honestly.

## Options ordered biggest gain

| Rank | Option | User sees | Fetch and code cost | Recommendation |
|---:|---|---|---|---|
| 1 | Remove Provider Consensus completely | Tomorrow bottom line becomes Places only, or blank space if no Place 2. Selected provider data remains. | Deletes extra candidate fetches, setting, storage, formula, display, docs and preview claims. Places fetch remains. | Recommended. Biggest simplicity, battery, payload, privacy, and correctness gain. |
| 2 | Replace with exact current comparison | Example `4 providers · 48-52°` and `3 Cloudy · 1 Rain · Rain 20-80%` | Requires aligned summaries, provider identities, valid times, windows, cache, cap counting, attribution, layout, tests. | Only if Christopher explicitly wants provider comparison as Pro feature. |
| 3 | Tomorrow-specific provider comparison | Provider range for tomorrow dayparts or best window | Highest cost. Needs tomorrow hourly data from every eligible provider, daypart aggregation, timezone and DST rules, horizon handling. | Not recommended. Current summaries cannot support it honestly. |
| 4 | Keep agree percent but fix stale and missing rules | Same vague score, less stale | Still arbitrary score and extra fetches. | Reject. |
| 5 | Average provider values | One blended temp or precip percent | Hides disagreement and mixes definitions. | Reject. |

## Recommended exact design: removal

After Christopher approval only:

1. Remove `Providers agree NN%` and `Provider agreement unavailable` from Tomorrow screen.
2. Tomorrow bottom line shows Places text only when Place 2 exists. If no Place 2, show no consensus replacement line. Do not fill space with another vague score.
3. Remove consensus candidate jobs. Main selected provider fetch and Place 2 fetch remain.
4. Remove `consensusOn` setting from settings schema and docs. Preserve unrelated settings migration safely.
5. Remove consensus storage read and write. Old stored value ignored or cleared during migration. No deletion of user weather settings.
6. Remove formula and text functions if no other screen uses them.
7. Remove Provider Consensus claims from public docs, settings docs, spec, private README and checklist, hero, Preview 02, Preview 06, Pro sheet, and any store copy if later added.
8. Regenerate complete unique app-page photo set and show Christopher before upload approval.
9. Keep provider selector, selected provider attribution, Places, What Changed, Today, Tomorrow, and user-configured alerts unchanged unless separate approved gap changes them.
10. Tests prove no consensus fetch jobs, no setting, no display text, Places still works, selected provider does not switch, and Tomorrow layout has no overlap or outside-circle text.

Removal does not mean providers all agree. It means app shows selected provider honestly and does not spend user battery, data, API quota, and screen space on an undefined score.

## Alternative exact design if Christopher keeps comparison

Name it **Provider comparison**, not consensus. Consensus implies agreement or truth.

Display on Tomorrow screen is still questionable because comparison would be current, not tomorrow. Better placement is Now screen detail or Custom field, but both need layout approval. If kept on Tomorrow, label must say `Now` so user does not think it validates tomorrow.

Exact display proposal:

- Line 1: `Now · 4 providers · 48-52°`
- Line 2: `3 Cloudy · 1 Rain`
- Precip line only when at least 2 providers share exact window: `Rain 1h 20-80%` with percent range in blue.
- If precip windows differ: `Rain % N/A` or omit precip comparison. Do not combine 1-hour and 3-hour values.
- If fewer than 2 valid providers for a field: that field shows N/A or is omitted by approved layout. Missing never becomes 0.
- Provider identities available in settings or docs, not crowded watch footer. Watch shows count per field when counts differ, example `Temp 4 · Rain 1h 2`.
- Places gets separate line. Do not combine Places and comparison with middle dot on one line.

Layout constraints:

- Every measured text bounding box inside circle safe chord.
- Pairwise no overlap with Evening row, provider footer, page dots, or Places line.
- Precip percent blue on every background. Other text follows mood contrast rules.
- Long condition words tested: Thunderstorm, Freezing rain, Mostly cloudy, Provider comparison unavailable replaced by N/A.
- Free black, Pro dynamic moods, custom colors, provider footer on and off, Place 2 present and absent, 2 to 5 providers, missing fields, negative temperatures, 100% precip.
- Simulator screenshot diff and Forerunner 970 device photo proof required before upload approval.

Fetch and cache proposal if kept:

- Reuse selected provider main summary. Never refetch selected provider only for comparison.
- Other eligible providers fetched at most hourly, aligned to same valid hour. Main regular fetch remains user setting 15, 30, 45, or 60 minutes. Comparison is separate less-important work, fixed hourly like separate endpoint rule.
- Fetch only fields shown: temp, canonical condition, precip percent and window. No AQI, UV, feels-like, daily, government alerts, or extended horizon for comparison.
- MET plus DWD counts one vote. Respect MET cache, Expires, coordinate precision, and DWD hourly cache.
- NWS points URL cached by exact location. Hourly fetch counted. Outside coverage excluded.
- OpenWeatherMap free precip vote requires 3-hour forecast block. One Call precip vote requires aligned hourly period. Never copy old precip.
- Pirate request trimmed. No extend horizon only for comparison.
- Open-Meteo request trimmed to current and aligned hourly fields. No Air Quality call for comparison.
- Store provider id, location key, fetched time, valid start, valid end, temp, canonical condition, precip percent, precip window.
- Expire comparison when location changes, valid period ends, or cache overdue under approved stale rule. Provider latest data requested now is not stale merely because model step is older.
- Partial failure excludes failed provider and updates count. It does not keep old vote silently.
- Count main, separate endpoint, Places, and comparison requests against internal cap 500 per provider per day. Provider cache and rate rules may require fewer.

Realistic request estimate if kept:

- Main selected provider at 15-minute refresh: 96 requests per day.
- Separate hourly endpoint such as Air Quality: 24 per day.
- Place 2 selected provider hourly: 24 per day.
- Comparison other providers hourly: 24 per day per other provider. Selected provider reused.
- Selected provider total example: 96 + 24 + 24 = 144 per day, under 500 cap.
- Other provider total example: 24 comparison requests per day, under 500 cap.
- If comparison ran every 15 minutes, other providers would use 96 per day and selected provider example could reach 216 per day with main, Air Quality, and Place 2. Still under 500, but payload, battery, MET cache, and provider fair-use cost make hourly comparison better.
- Current code can queue candidate fetches on every foreground main refresh, with MET cache exception. Current OpenWeatherMap summary and Places free-current calls bypass `reserveCap()` because only One Call task paths call it at `OwmService.mc:274`, `357`, `391`, and `479`. Approved 500 cap is not implemented in inspected code; current cap code clamps to 200 at `OwmService.mc:170-183`.

## Audit and docs reconciliation

Audit Gap 10 at `PROVIDER-SCREEN-GAP-AUDIT.md:36` says compare same field, valid time, window, semantics, show provider count and spread, do not average precip percent or AQI. That remains correct if feature remains.

Audit is superseded in provider set and rules:

- WeatherAPI and Visual Crossing removed from Weather To Go.
- Open-Meteo enabled Free and Pro and default.
- MET plus DWD one provider.
- NWS hourly only.
- Government alerts removed, user alerts kept.
- Missing field shows N/A, not dash dash.
- Regular fetch 15, 30, 45, 60 minutes. Separate endpoints fixed hourly.
- Internal deterministic fetch optimization, today and tomorrow priority, screen-driven fetch.
- Internal cap 500 per provider per day.
- No user OpenWeatherMap billing warning.
- Provider latest data not stale; stale only app cache overdue.
- Gap 9 canonical condition pending Christopher approval.

Docs and previews still claim consensus and old provider rules. Sync only after Christopher chooses removal or exact comparison.

## Tests after approval

Removal tests:

1. Tomorrow with Place 2 shows Places only.
2. Tomorrow without Place 2 shows no agree line and no empty placeholder text.
3. Setting list has no Provider Consensus toggle. Existing settings save and reopen without losing provider, keys, Places, alerts, colors, or Use Pro state.
4. Fetch queue contains main and Place 2 jobs only. No MET, NWS, OpenWeatherMap, Open-Meteo, or Pirate candidate job for consensus.
5. Selected provider unchanged after other provider failure, blank key, NWS outside coverage, MET cache hit.
6. Old stored consensus does not display after upgrade, location change, provider change, or setting migration.
7. Hero, Preview 02, Preview 06, Pro sheet, docs, settings, spec, store description contain no Provider Consensus claim.
8. Simulator and device layout proof: Evening row, Places line, provider footer, dots, all moods, no overlap, inside circle.

Comparison tests if kept:

1. Same location and valid hour required. Different valid hour excluded.
2. Temp range and count exact in Fahrenheit and Celsius, negative values included.
3. Precip percent grouped by 1-hour, 3-hour, 6-hour, 12-hour windows. No cross-window range or average.
4. Missing precip excluded, count reduced, never 0.
5. Canonical condition votes exact, N/A excluded.
6. OpenWeatherMap free old precip copy cannot enter vote.
7. MET plus DWD one vote. DWD precip window preserved.
8. NWS outside coverage excluded. Blank BYOK keys excluded. Pirate included only with key. Open-Meteo included Free and Pro.
9. Location change clears comparison. Overdue cache shows N/A. Provider latest data not labeled stale.
10. Partial failure updates count and does not retain failed provider old vote.
11. Request counter includes main, separate endpoint, Places, comparison. Cap 500 per provider per day enforced. MET cache rules enforced.
12. Layout proof all moods, footer on and off, Places present and absent, long condition words, 100% blue precip range, no overlap, inside circle.

## Decisions for Christopher

1. Remove Provider Consensus completely, recommended, or keep exact Provider comparison?
2. If kept, place current comparison on Now, Tomorrow with `Now` label, or Custom field?
3. If kept, show precip comparison only for exact same window, with other windows N/A, or show separate window groups?
4. If kept, hourly comparison fetch acceptable, or every main refresh?
5. If removed, Tomorrow bottom line Places only or blank when no Place 2, recommended blank.

No implementation until Christopher approves one option. Approval means design sends exact chosen spec to Implementation Agent.
