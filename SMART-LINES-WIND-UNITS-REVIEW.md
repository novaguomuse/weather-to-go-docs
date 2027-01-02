# Smart Today/Tomorrow Lines + Wind Units Review

Status: design review for Christopher approval. Not approved, not sent to Implementation, not live.
Date: Jan 1, 2027.

## 1. What exists today (verified in code)

### Segment34 (personal build, mfa-login source)

- Line 2 smart today, field 77, 17-char cap: abbreviated current condition + next precip transition within 48h.
  `WeatherDisplayHelper.formatSmartWeatherLineWet`, `RainForecast.THRESHOLD = 50`.
- Transition state is precip percent only: wet slot = pop >= 50. Condition word is current condition.
  Current wet/dry for choosing direction comes from stored wet flag, precip amount > 0, or OWM id 200-699.
- Duration: <= 2h shown in minutes rounded to nearest minute (`DRY 45M`), > 2h hours rounded to nearest (`RAIN 6H`).
- No transition in coverage: condition only, no error (legit kind 2 dry / kind 3 wet). Missing forecast: condition + `E05` or root error.
- Line 1 smart tomorrow, field 79, 15-char cap: `TMRW RAIN 5-9AM`, `TMRW RAIN 7PM`, else `TMRW <condition>`.
  Tomorrow window is daytime 05:00-22:00 local (or wake-1h to sleep), not full calendar day.
  Rain start = first wet slot in window (pop >= 50, or wet condition, or precip amount > 0). End = first dry slot after.
  Partial coverage rejected: slots must cover near both window edges.
- Provider steps feed the same transition list: One Call hourly, free 3-hour blocks. Transition time is slot start.

### Weather To Go (Wx.mc)

- `smartToday`: current abbreviated condition + `DRY nH` / `RAIN nH`, first future hourly entry whose wet/dry differs,
  searched up to now+24h, hours rounded up (ceil). No transition: `DRY 24H` / `WET 24H`. Missing hourly: `E05`.
- `smartTomorrow`: `TMRW <daily condition>` + wet window inside tomorrow calendar day (`4P-12A`), `RAIN ALL DAY`, or `DRY`.
  Wet window end assumes +1h per entry. Missing daily `E06`, missing hourly `E05`.
- Wet definition is condition only (`wetCond`: thunder, drizzle, rain, showers, freezing rain, sleet, snow,
  snow showers, hail, generic precip). Precip percent is ignored by both smart functions.
- `spotlight` (Now pill) is a third variant: `Dry nh`, `Rain nh` only if rain within 12h, else `Dry ahead`,
  else `Wet, no dry window`. This is the redundant Dry ahead Christopher rejected.
- Hourly entry model already carries validity: `hr: [dt,temp,condId,wind,windDeg,popPct,validEnd,popEnd,popSrc,isDay]`.
  MET 1h/6h/12h steps set validEnd accordingly. Smart functions do not use validEnd/popEnd yet.

### Conflicts to resolve before approval

| # | Conflict | Segment34 | Weather To Go | Risk |
|---|---|---|---|---|
| 1 | Wet definition | pop >= 50 | wet condition only | Overcast 80% pop: Segment34 says rain coming, WTG says dry 24h. Rain condition 10% pop: opposite |
| 2 | Today horizon | 48h transition | 24h | Line can promise beyond tomorrow line |
| 3 | Duration rounding | nearest, minutes <= 2h | ceil hours | `in 6h` can mean 5h05m or 6h55m depending app |
| 4 | Tomorrow window | 05:00-22:00 daytime | full calendar day | Rain 2am only: Segment34 dry, WTG rain window |
| 5 | No-transition wording | condition only | `DRY 24H` / `WET 24H` | 24H claims coverage that may end sooner |
| 6 | Event noun | always RAIN/DRY | always RAIN/DRY | Snow/thunder/fog transitions mislabeled Rain |
| 7 | Grammar | `OVERCAST RAIN 6H` | mockup `Today: Overcast, dry in 6h` | `dry in 6h` reads as dry starts in 6h, mockup meant dry lasts 6h |

## 2. Proposed unified logic (recommendation)

### 2.1 Definitions

- Precip event slot: wet canonical condition (Gap 9 wet set) OR pop >= 50.
  Pop does not rename the condition word (Gap 9 rule kept); it only starts/ends a precip event.
  Event noun comes from the wet condition when present, else generic `Rain`.
- Dry slot: non-wet condition AND (pop < 50). Pop missing (N/A) with non-wet condition: dry-unknown,
  cannot prove a dry transition or all-day dry. Wet condition with pop missing: still wet.
- Hysteresis against flip-flop: a transition counts only if the new state holds for the next slot too,
  or the slot is the last covered slot. One isolated wet hour inside dry (showers) still counts if its
  condition is wet; one isolated pop >= 50 hour with dry condition does not start an event alone.
  Unverified choice: Christopher may prefer any single hour counts. Flagged in decisions.
- Transition time = start of first slot in new state. With 3h/6h steps the true start is inside the block;
  wording uses block start clock, never fake precision. See provider step table.
- Duration text: under 90 min `in 45m`; 90 min to 12h `in 6h` rounded to nearest hour, minimum 2h;
  over 12h clock time carries meaning, duration still shown for Tomorrow (`in 14h, 8am`).
  `for` = state lasts that long. `in` = state starts after that long. Never mix.
- Clock format follows existing rule: `8am`, `9pm`, no space. 24h watch setting: `08:00` / `21:00` (decision).
- Today horizon: rest of today local calendar day. Tomorrow horizon: tomorrow local calendar day.
  A transition after midnight belongs to Tomorrow line, not Today line.
- All day: Tomorrow only, event/dry covers 00:00-24:00 with full coverage. Today equivalent is `rest of day`.
  Partial coverage can never claim all day or rest of day.

### 2.2 Today decision table (Pro smart line 1)

Current state = current condition + current slot pop. Remaining = now to local midnight.

| # | State now | Rest of today | Line | Example |
|---|---|---|---|---|
| T1 | Dry | Dry to midnight, full coverage | `Today: <Cond>, dry rest of day` | Today: Overcast, dry rest of day |
| T2 | Dry | Precip starts at T, then anything | `Today: <Cond>, <event> in <dur>, <clock>` | Today: Overcast, rain in 6h, 9pm |
| T3 | Dry, late evening | Precip starts after midnight | T1 wording; Tomorrow line carries it | Today: Clear, dry rest of day |
| T4 | Wet (rain) | Dry starts at T today | `Today: Rain, dry in <dur>, <clock>` | Today: Rain, dry in 2h, 5pm |
| T5 | Wet | Wet to midnight, full coverage | `Today: Rain rest of day` | Today: Rain rest of day |
| T6 | Wet snow/thunder/fog-precip | Dry starts T | `Today: Snow, dry in <dur>, <clock>` | Today: Snow, dry in 3h, 6pm |
| T7 | Dry | Snow/thunder starts T | event noun specific | Today: Cloudy, snow in 4h, 7pm |
| T8 | Fog/mist/haze, dry | Fog clears or precip starts | fog is dry for precip; clearing is not a precip transition, show next precip or T1 with Fog head | Today: Fog, dry rest of day |
| T9 | Dry | Fog starts T, no precip | `Today: Clear, fog in <dur>, <clock>` only if no precip event sooner | Today: Clear, fog in 5h, 11pm |
| T10 | Wet | Wet type changes rain to snow, no dry gap | `Today: Rain, snow in <dur>, <clock>` | Today: Rain, snow in 3h, 8pm |
| T11 | Dry | Coverage ends before midnight, no event seen | `Today: <Cond>, dry to <clock>` coverage end, no rest-of-day claim | Today: Overcast, dry to 10pm |
| T12 | Wet | Coverage ends before midnight | `Today: Rain to <clock>` | Today: Rain to 10pm |
| T13 | Any | Hourly missing | `Today: <Cond>, N/A` plus footer/error surface, never fake dry | Today: Overcast, N/A |
| T14 | Condition N/A | Any | `Today: N/A` | Today: N/A |
| T15 | Dry | Pop >= 50 single isolated hour, dry condition | No event (hysteresis); T1/T11 | Today: Overcast, dry rest of day |
| T16 | Dry condition, pop >= 50 sustained | Event starts T | `Today: Overcast, rain in <dur>, <clock>` | Today: Overcast, rain in 3h, 6pm |

Note T2 replaces mockup `dry in 6h`. If Christopher wants duration-of-dry instead of rain-start,
alternative grammar: `Today: Overcast, dry for 6h, rain 9pm`. Longer; see lengths.

### 2.3 Tomorrow decision table (Pro smart line 2)

Tomorrow = next local calendar day 00:00-24:00 in forecast-location timezone (Gap 11).

| # | Tomorrow pattern | Line | Example |
|---|---|---|---|
| M1 | Dry all day, full coverage | `Tomorrow: <dominant cond>, dry all day` | Tomorrow: Clear, dry all day |
| M2 | Precip all day, full coverage | `Tomorrow: <event> all day` | Tomorrow: Rain all day |
| M3 | Dry, then precip starts T | `Tomorrow: <event> in <dur>, <clock>` | Tomorrow: Rain in 14h, 8am |
| M4 | Precip at 00:00, dry starts T | `Tomorrow: <event> until <clock>, then dry` | Tomorrow: Rain until 5am, then dry |
| M5 | Precip window T1-T2 inside day | `Tomorrow: <event> <clock>-<clock>` | Tomorrow: Rain 8am-2pm |
| M6 | Multiple precip windows | First window only; Today/Tomorrow screens carry detail | Tomorrow: Rain 8am-11am |
| M7 | Snow/thunder/fog event | Event noun specific | Tomorrow: Snow in 20h, 10am |
| M8 | Dry, fog morning only | `Tomorrow: Fog until <clock>, then <cond>` | Tomorrow: Fog until 9am, then clear |
| M9 | Coverage starts after 00:00 or ends before 24:00 | No all-day claim; state known window | Tomorrow: Rain 8am-2pm |
| M10 | No tomorrow coverage | `Tomorrow: N/A` | Tomorrow: N/A |
| M11 | Daily exists, hourly missing | `Tomorrow: <daily cond>, N/A` | Tomorrow: Rain, N/A |
| M12 | Pop missing all day, conditions dry | Dry claim allowed from condition only? Recommendation: `dry all day` only if conditions dry and pop present < 50 or provider has no pop field at all (NWS/MET outside coverage); label decision | Tomorrow: Clear, dry all day |

Duration in M3 is from now, clock is tomorrow local. Both shown because 14h alone does not give wake-up time.

### 2.4 Provider step handling

| Provider step | Transition time shown | Duration shown | All-day allowed |
|---|---|---|---|
| 1h (Open-Meteo, MET 1h, NWS, Pirate, OWM One Call) | Slot start clock | Nearest hour / minutes under 90m | Yes, full coverage |
| 3h (OWM free) | Block start clock | Nearest hour, can be off up to 3h; clock is block start | Yes, blocks cover day |
| 6h pop span (MET+DWD merged) | Condition step governs event; pop span alone cannot start event inside span, event start = span start only if condition also wet or next condition slot wet | Same | Only with condition coverage |
| 6h/12h condition step (MET far horizon) | Step start clock | Nearest hour | Tomorrow usually inside 1h horizon; if not, M9 |
| Missing pop, wet condition | Condition slot start | Normal | Wet all day yes; dry all day per M12 |

Never interpolate a transition inside a block. Never repeat a 3h block as three hourly transitions.

### 2.5 Timezone and DST

- Day boundaries, clocks, all-day: forecast-location timezone via `localMoment` (Gap 11), epoch arithmetic internally.
- DST spring forward: tomorrow is 23h; all day still 00:00-24:00 wall clock. Skipped 2am never shown as transition clock;
  a slot starting in skipped hour cannot exist in epoch terms, its wall label is the first valid time after.
- DST fall back: tomorrow 25h, repeated 1am hour preserved as two slots; clock label `1am` ambiguous,
  duration text disambiguates. No special suffix proposed.
- Date line / travel: Today/Tomorrow follow forecast location, not watch timezone, when they differ.
- Late evening partial day: T1/T5 `rest of day` even if only 1h remains. At 11:55pm dry: `dry rest of day`
  is technically true and useless; alternative under 2h remaining: merge into Tomorrow emphasis.
  Recommendation: keep both lines, no merge, predictable layout. Decision flagged.

### 2.6 Free vs Pro

| Tier | Now summary | Smart lines |
|---|---|---|
| Free | One line `<Cond> · feels <temp>` black background | None |
| Trial Pro | Pro layout | Today + Tomorrow lines |
| Paid Pro | Pro layout | Today + Tomorrow lines |
| Pro test toggle off | Free layout | None, settings preserved |

Smart-line computation is precomputed in snapshot; zero work during drag/button frames (precompute principle).

### 2.7 Text lengths (mockup card, 28px target)

Card inner width in v4 mockup fits about 30 chars at 28px before auto-shrink. Longest proposed lines:

| Line | Chars |
|---|---|
| Today: Overcast, dry rest of day | 32 |
| Today: Overcast, rain in 6h, 9pm | 32 |
| Today: Freezing rain, dry in 2h, 5pm | 36 |
| Tomorrow: Clear, dry all day | 28 |
| Tomorrow: Rain until 5am, then dry | 34 |
| Tomorrow: Thunderstorm in 14h, 8am | 34 |
| Tomorrow: Fog until 9am, then clear | 35 |

Rule: measured fit, shrink font before truncating; never truncate clock or event noun.
Abbreviate condition first (`Frzn rain`) only if measured overflow. Both lines same font size:
size chosen by longer line, so dry lines do not render smaller than rain lines (v4 defect).

## 3. Wind units

### 3.1 Current state

- Internal storage m/s x10 everywhere. Display tied to temperature units: Fahrenheit mode mph, Celsius mode km/h
  (`windDisplay`, Views/Wx). Settings `unitsMode`: Follow watch / Fahrenheit,mph / Celsius,km/h.
- No independent wind setting. A Celsius user in a knots/Beaufort/m/s region cannot choose.
- Connect IQ SDK 9.3.1 `DeviceSettings` verified field list has temperatureUnits, distanceUnits, paceUnits,
  elevationUnits, heightUnits, weightUnits. No wind-speed unit field exists. App must own the setting.
- Regional norms (design input, not code): US mph; UK mph; Germany/France/Spain km/h; Nordics/Netherlands m/s
  common in forecasts; marine/aviation knots; Beaufort in UK/Netherlands marine and some European forecasts.

### 3.2 Proposed setting

New setting `Wind unit`, independent of temperature:

| Value | Label | Conversion from m/s | Display |
|---|---|---|---|
| 0 | Follow units (default) | F mode mph, C mode km/h (current behavior, no migration surprise) | `SE 6 mph` |
| 1 | mph | x 2.23694 | integer |
| 2 | km/h | x 3.6 | integer |
| 3 | m/s | x 1 | 1 decimal under 10, integer 10+ (`3.4 m/s`, `12 m/s`) |
| 4 | knots | x 1.94384 | integer, label `kn` |
| 5 | Beaufort | scale table below | `Bft 4`, no decimal, gust also Bft |

Beaufort thresholds (m/s upper bounds): 0:<0.5, 1:<1.6, 2:<3.4, 3:<5.5, 4:<8.0, 5:<10.8, 6:<13.9,
7:<17.2, 8:<20.8, 9:<24.5, 10:<28.5, 11:<32.7, 12:>=32.7.

Default decision: Follow units preserves current users. Alternative default Follow distance units
(statute mph / metric km/h) decouples from temperature; a Fahrenheit+metric-distance user changes.
Recommendation: Follow units as defined today, explicit options for everyone else.

### 3.3 Applies everywhere wind is shown

Now metric, Hourly wind row, Daily wind row, Custom Wind/Gust fields, Today/Tomorrow rows if wind shown,
alerts text with wind thresholds, Places if wind shown, glance if wind field chosen.
One formatter `windText(ms10, gustMs10, dirDeg)` in snapshot precompute; no per-screen conversion.
Missing wind: `N/A`, never `0 mph`. Calm 0 is real data: `0 mph` / `Bft 0`.
Direction unchanged 16-point compass. Gust shown only where current design shows it, same unit.

Length check: `SE 6 mph` 8, `SE 10 km/h` 10, `SE 3.4 m/s` 10, `SE 5 kn` 7, `SE Bft 4` 8.
Hourly/Daily columns must measured-fit `10 km/h` worst case at column width; unit may move to
column header once if cells overflow, decision at implementation mockup.

## 4. Decisions needed from Christopher

1. Wet definition hybrid (wet condition OR pop >= 50) vs Segment34 pop-only vs WTG condition-only.
2. Grammar: `rain in 6h, 9pm` (start) vs `dry for 6h, rain 9pm` (duration first).
3. Hysteresis: single isolated pop>=50 hour ignored, or counts.
4. Tomorrow full calendar day vs Segment34 daytime 05:00-22:00 window.
5. Fog start/clear as smart-line event, or precip only.
6. M12 dry-all-day when pop missing.
7. Late evening under 2h remaining: keep both lines or merge emphasis.
8. Wind default Follow units (temp-tied) vs Follow distance; Beaufort included or cut.
9. 24h clock format in smart lines when watch is 24h.
