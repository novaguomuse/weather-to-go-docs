# Weather To Go spec

Status: approved target Jan 1, 2027, with truth states in `DECISIONS.md`. Downloadable beta may differ until Implementation proof and upload approval.

## Product

- Name: Weather To Go, three words. First device: Garmin Forerunner 970. Connect IQ widget and glance.
- Simple first, dense opt-in only. Customization is Pro. Provider choice, refresh, and basic weather are free.
- Free background always black. Pro/trial dynamic backgrounds, presets including All black, custom hex advanced.
- Blue always precipitation chance percent. Amount labeled separately, never blue chance.
- Missing/incomplete field: N/A. Feels-like fallback to temperature is only explicit exception.
- Provider latest data requested now is not stale. Stale only overdue app cache.

## Screens

Free: Glance, Now, Hourly or 3-Hour, Daily, Trend, Air/UV, Alerts, Unlock Pro.
Trial Pro: Glance, Now, Today, Tomorrow, Hourly or 3-Hour, Daily, Trend, Air/UV, Custom, Alerts, Unlock Pro.
Paid Pro: same without Unlock Pro.

- Glance: feels-like temp plus condition; high/low plus blue precip %. Pro 4 customizable fields.
- Now: condition, temperature, decision pill, Precip, High/Low, Wind, Feels like.
- Today/Tomorrow: best time to go out, Morning/Afternoon/Evening rows, rain-all-day state when no dry time.
- Hourly: real hourly columns only for hourly data. OpenWeatherMap free uses actual 3-hour range columns. MET+DWD hourly columns stay hourly; six-hour rain percent merges only blue percent cell.
- Daily: high, low, blue precip %, actual provider horizon only, incomplete part N/A.
- Trend: Free 12h default; Pro 24h or custom range; graph ends at actual data.
- Air/UV: AQI scale labeled by provider/region; UV labeled including clear-sky when applicable; missing AQI/UV N/A, no fake Good/Low, missing UV no tick.
- Custom: 8 customizable fields.
- Alerts: user-configured Weather To Go alerts only. Free 1 configurable alert. Pro 7 customizable alerts with lead times. No government/external alerts.

## Providers, approved target

Default first: Open-Meteo default Free and Pro, no key. MET Norway + DWD rain % through Bright Sky, one no-key provider. NWS US hourly-only, no key. OpenWeatherMap BYOK. Pirate Weather BYOK.

- Gap 13 approved target: exactly one selected provider is requested across every screen, background refresh, Places, user alerts, AQI/UV separate endpoint, retry, pagination, cache refresh, and settings change. No consensus, comparison, fallback, substitute, prefetch, health-check, key-test, or Places-specific provider. MET Norway + DWD rain % is sole paired exception: DWD through Bright Sky supplements rain percent missing from MET only when that pair is selected. Every other selection means zero MET and zero DWD/Bright Sky requests.
- Blank, invalid, expired, capped, rate-limited, unsupported-region, or failing selected provider: clear error/N/A or explicitly stale same-provider/same-location cache only; zero substitute-provider requests and saved selection preserved.
- Provider switch increments fetch generation. No old-provider request after switch; old callbacks cannot store data or queue Places/AQI/alert/What Changed work. Cache and derived data carry provider and location identity; mismatched cache is invalidated or quarantined before display/comparison.
- Permutation host-assertion tests required for every selected provider, screen, tier, trigger, Places, alerts, AQI, blank/invalid/failure, cache, background, and ordered provider-switch pair. Any non-selected weather host fails. Implementation and device proof owed; not live.
- Main fetch setting 15/30/45/60 minutes. Separate endpoints fixed hourly.
- Internal deterministic screen-driven payload/fetch optimization. User does not configure payload size or fetch duration. Today/tomorrow first. No fake hourly/horizon.
- Internal cap 500 requests per provider per day. No user account-cap/billing warning.
- Never email, links, version, unique/hashed/random identifier in provider requests. MET/NWS User-Agent exactly `Weather To Go fr970`. Other providers no custom User-Agent if Connect IQ allows omission.
- Gap 9 approved target: canonical condition word/icon/background/alert semantics across providers; unknown/missing N/A; precip percent never overrides condition.
- Gap 10 approved target: Provider Consensus removed completely.
- Gap 11 timezone/DST approved target Jan 1, 2027: epoch internally; forecast-location timezone controls Hourly labels, Daily grouping, Today, Tomorrow, dayparts, Places, and sunrise/sunset; DST 23/25-hour days handled, repeated hour preserved, skipped hour not fabricated; watch timezone only verified current-location fallback; cache invalidates on provider/location/timezone identity change; missing calendar/sunrise/sunset N/A. Implementation and device proof owed; not live.

## Payment and public release

Pro price target $4.99 one-time. Payment vendor/integration not settled or live in this spec. Donation route unresolved, not public-ready. No upload without Christopher approval after complete unique app-page photo set accurate to simulator/watch.
