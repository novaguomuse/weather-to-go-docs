# Weather To Go 1.0.11 device bugs, Jan 1, 2027 12:44 PST

Design diagnosis. Christopher approved bugs 1-5 fix plan Jan 1, 2027 12:46 PST, including custom about 250 ms ease-out transition prototype because native Garmin slide has no duration/easing setting and UP/DOWN transition is too fast. Approved target, not live. Implementation and Forerunner 970 device proof owed. No code edited by Design.

Photo: `workspace/user/files/f15c9698-94d1-44df-a32e-8866e7775ab4_8_0x3w.jpg`

Repo inspected: private Weather To Go code commit `118baa7` (1.0.11). Current repo HEAD later only hero-copy tool commit; app code inspected at `118baa7`.

Christopher reports:

1. Transparent icon background works, icon can scale larger to maximize square.
2. Glance data fields still missing.
3. Open-Meteo made app crash E04.
4. Changing provider to OpenWeatherMap in settings, app still shows Open-Meteo. Same other providers.
5. UP/DOWN transition is better but too fast. Native Garmin slide has no speed/frame/duration setting; custom about 250 ms ease-out prototype approved only with render/frame/device proof.

## Executive root causes

| # | Verified root cause / strongest evidence | Unverified remainder |
|---|---|---|
| 1 | Launcher glyph occupies only 41x38 px inside 65x65 canvas, alpha bbox x12..53, y16..54. About 63% width, 58% height. Transparent background correct, glyph undersized. | Exact system inset/clipping on fr970 glance list until device screenshot after scale. |
| 2 | Real glance path is not proven by simulator seed. Seed draws `drawGlanceBox` in foreground full-screen view. Real glance startup references non-glance-annotated `Wx` and unannotated `scheduleBackground()` from glance `onStart`; `Scene` is glance-annotated but references `Wx` constants. Also provider mismatch/E04 deletes `cur`, so glance has no fields. Photo shows neither fields nor loading/error text, so real glance draw/lifecycle/cache frame fails or is stale. | Exact fr970 exception, glance dc dimensions/offset, cached frame, storage contents. Needs real glance simulator/device log. |
| 3 | E04 is app error `E_CURRENT`, current/main fetch failed, not Garmin crash code. Open-Meteo request asks 8 forecast days, current 13 fields, hourly 8 arrays, daily 6 arrays, response parsed as JSON Dictionary. Code comment itself says Open-Meteo payload 20,702 B pretty JSON and never expand dictionary on device, yet 1.0.11 does exactly that. Likely device response-too-large/OOM/parse-null path. | Exact detail in parentheses, e.g. -402/-403/200, not supplied. Cannot claim exact transport cause without detail/log. |
| 4 | Provider switch refresh gate broken. `onSettingsChanged()` only refreshes if stored `fetchSettingsKey` exists and differs; initial key never seeded, so first change can do nothing. Settings changed while app closed do not call `onSettingsChanged()` per Garmin docs; reopen refresh suppressed by fresh `fts`/attempt. Footer/source label reads cached `meta[0]`, not selected provider, so old Open-Meteo label persists until successful new fetch. Cache identity check only runs inside fetch start. | Whether Christopher changed settings while app running, glance, or closed; exact property value after sync. Code defects explain all three. |

## 1. Icon scale

### Verified

- Manifest launcher icon: `manifest.xml:3`, `launcherIcon="@Drawables.LauncherIcon"`, fr970 only.
- Drawable: `resources/drawables/drawables.xml:2`, `launcher_icon.png`, no scope. System glance-list icon is launcher icon.
- Asset at `118baa7`: 65x65 RGBA.
- Alpha bbox: `(12,16,53,54)` exclusive max, glyph 41x38 px.
- Transparent pixels: 3,192. Opaque pixels: 1,033.
- Margins: left 12, right 12, top 16, bottom 11.
- Glance in-content asset `glance_icon.png`: 56x56 RGBA, alpha bbox `(6,8,50,48)`, glyph 44x40. It is not drawn in current `drawGlanceBox`; system launcher icon is sole icon.
- Photo confirms transparent/no black square, small glyph centered left in glance band.

### Exact fix plan

1. Regenerate launcher glyph from vector/high-res source, not upscale 65px raster.
2. Target alpha bbox inside 65x65: x2..63, y5..61 approximately, glyph about 61x56, preserving aspect ratio, 2px minimum side inset, no clipping/antialias cutoff.
3. Scale factor from current glyph: width 61/41 = 1.49x; height 56/38 = 1.47x. Use uniform about 1.48x.
4. Keep RGBA transparent corners/background. Store cover remains separate solid black background.
5. If glance in-content icon ever restored, same bbox rule inside its canvas; preferred no duplicate icon.
6. Tests: dimensions, RGBA, alpha bbox, corners alpha 0, glyph not touching edge, visual 65px on black/white, real fr970 glance-list photo.

Approval decision: maximize glyph with 2px inset recommended.

## 2. Glance fields missing

### Verified code path

- `source/App.mc:13-19`: `initialize()` and `onStart()` glance-annotated. `onStart()` calls `Wx.ensureProviderMigration()` and `scheduleBackground()`.
- `source/Wx.mc:18`: `module Wx` has no `(:glance)` annotation.
- `source/App.mc:70-100`: `scheduleBackground()` has no glance annotation and calls `Wx.bgDelaySec`, `Wx.refreshMin`, `Wx.nextAlertDue`.
- `source/Views.mc:11-12`: `module Scene` glance-annotated.
- `source/Views.mc:48,51-67,105-113,140-176`: Scene references `Wx.SCENE_*` and `Wx.sceneFor`, pulling non-glance module into glance scope.
- `source/Views.mc:236-342`: `GlanceView` glance-annotated, reads Storage `cur`, draws feels/condition and high/low/precip. If `cur` missing/short, draws Weather To Go plus Loading/E-code.
- `resources/drawables/drawables.xml:3`: GlanceIcon now `scope="glance"`, but current draw box does not draw it.
- `source/Views.mc:478-484`: simulator seed state draws glance box inside foreground `WeatherView`, full 454 canvas, seeded data. This does not prove real glance lifecycle, memory, annotations, system icon layout, or storage.
- `source/OwmService.mc:72-75`: provider/location cache mismatch calls `Wx.invalidateCache()` before fetch, then stores new meta. `Wx.invalidateCache()` deletes `cur/hr/dy/air/meta` etc (`source/Wx.mc:393-398`). Failed E04 therefore leaves glance no `cur`.
- Photo: system icon visible, content area blank. No Loading, no E04, no fields. That contradicts expected missing-cache text if real `drawGlanceBox` completed.

### Official Garmin constraints

- Glance mode limited memory, 32KB most devices; `:glance` annotation indicates modules/classes necessary in glance mode.
  - https://developer.garmin.com/connect-iq/articles/core-topics/Glances.html
- Resource scope default foreground; glance resources available glance+foreground, foreground only foreground.
  - https://developer.garmin.com/connect-iq/core-topics/resources
- Storage/web requests supported in glance, but quick load and background CPU recommended.

### Root-cause conclusion

Verified defects:

1. Glance startup dependency graph is not glance-clean: glance `onStart` -> non-glance `Wx` + unannotated scheduler; glance `Scene` -> non-glance `Wx`.
2. Simulator proof was foreground seed, not real glance.
3. E04/provider switch deletes last-good `cur` before replacement succeeds, guaranteeing missing fields after failure.
4. Missing-cache fallback text exists in code but did not appear in photo, so real glance execution/cache frame differs from seed. Exact runtime failure unverified.

Do not claim one exact exception without device/simulator glance log.

### Exact fix plan

1. Make glance dependency graph minimal and glance-annotated:
   - `GlanceView` standalone text drawing, no `Scene`, no `Wx`, no bitmap load.
   - `App.onStart` in glance mode does no migration, no scheduler, no provider work. Or extract tiny glance-annotated storage reader only.
   - Foreground/background lifecycle owns migration/scheduling/fetch.
2. Preserve last-good glance snapshot separately, e.g. `glanceCur` with provider/location/fetch identity. Provider mismatch/E04 must not delete it before replacement succeeds. Label stale/provider if needed.
3. Missing snapshot draws explicit Loading/E-code in real glance. Never blank.
4. Verify dc width/height/origin in real fr970 glance simulator and device. Text must start right of system icon if dc includes icon area; if dc is content-only 299x130, x=8 is correct. Do not assume.
5. Tests:
   - Real simulator glance list, not seed foreground.
   - Empty storage, valid cache, E04 cache preserved, provider switch pending, stale cache.
   - Static annotation dependency audit: glance entry references only glance-annotated code/resources.
   - Device photo after install, after E04, after provider switch, after background wake.

## 3. Open-Meteo E04

### Exact E04 meaning

- `source/Wx.mc:23`: `E_CURRENT = 4`.
- `source/Wx.mc:2149-2157`: E04 text `E04 Current fetch failed`, with raw detail if stored: `E04 fetch failed (<detail>)`.
- `source/OwmService.mc:984-990`: main provider parsed null -> E04 unless NWS 404, 401/403 bad key, 429 cap.
- Therefore E04 means Open-Meteo main request returned non-200, null data, or parse returned null. It is not by itself proof app crashed. If app actually exited, separate crash/watchdog evidence needed.

### Verified Open-Meteo request/parse risk

- Request `source/OwmService.mc:626-636`:
  - `https://api.open-meteo.com/v1/forecast`
  - current 13 fields
  - hourly 8 arrays
  - daily 6 arrays
  - `forecast_days = Wx.forecastDays()`, Full tier 8 (`source/Wx.mc:2417-2428`)
  - JSON response type through `request()` (`source/OwmService.mc:254-262`)
- Parse `source/Wx.mc:3055-3175`: Dictionary expansion, hourly up to 168 stored, daily parse, deriveDaily.
- Contradiction: `source/Wx.mc:3050-3053` comment says live payload 20,702 B pretty JSON even near-empty, never expand as dictionary on device. 1.0.11 expands dictionary.
- Separate Air Quality request after main success (`source/OwmService.mc:680-687`) adds another JSON request, but E04 is main current, not E07 Air.
- Cache deleted before fetch on provider/location mismatch (`source/OwmService.mc:72-75`), so E04 also blanks glance/screens.

### Unverified exact transport detail

Need exact E04 detail from watch screen/log:

- `-402`: response too large, code comment `source/Wx.mc:2124-2127`.
- `-403`: out of memory, same comment.
- `200`: HTTP success but parse null.
- Other negative: Communications transport error.
- HTTP 4xx/5xx: provider/server response.

Christopher message says E04 only. Exact cause cannot be verified from that alone.

### Exact fix plan

1. Reproduce on fr970 simulator/device with same location/settings, capture response code/detail, payload bytes, memory headroom, parse result.
2. Reduce Open-Meteo payload deterministically screen-driven:
   - Request only fields screens use.
   - Split current/today/tomorrow/hourly/daily/air if needed.
   - Cap forecast days/hours to actual screen need and device-safe payload, no fake horizon.
   - Prefer TEXT_PLAIN scan parser for large hourly/daily arrays, as code comment intended, or smaller JSON chunks.
3. Parse defensively: null/type/length checks every array element; parse failure stores E04 detail 200 plus parse stage.
4. Preserve last-good cache until replacement parse succeeds. E04 shows stale data plus error, not blank.
5. Tests:
   - Live Open-Meteo South San Francisco payload fixture, byte count.
   - Simulator fr970 foreground/background, Free/Pro, provider switch to Open-Meteo.
   - Null/missing/short arrays, HTTP errors, -402/-403 simulated.
   - Device proof E04 gone or exact detail shown with stale fields preserved.

## 4. Provider setting change still shows Open-Meteo

### Verified mapping

- Settings list `resources/settings/settings.xml:8-15`:
  - Open-Meteo value 3
  - MET value 0
  - NWS value 2
  - OpenWeatherMap value 1
  - Pirate value 5
- Property default `resources/settings/properties.xml:34`: provider 3, Open-Meteo.
- Constants `source/Wx.mc:32-37`: MET 0, OWM 1, NWS 2, OM 3, legacy removed 4, Pirate 5.
- `Wx.provider()` `source/Wx.mc:2238-2241`: reads property, valid value preserved, invalid -> Open-Meteo.
- Migration `source/Wx.mc:2263-2281`: only invalid provider resets Open-Meteo. Valid OWM/MET/NWS/Pirate not reset.
- Mapping itself is correct.

### Verified refresh defects

1. First-change no-op:
   - `source/App.mc:42-65`: `fetchSettingsKey()` includes provider/keys/location/refresh.
   - `onSettingsChanged()` reads stored `fetchSettingsKey`, overwrites it, refreshes only if `prev != null && prev != key`.
   - No code seeds `fetchSettingsKey` on install/start/open. First settings change after install/upgrade can have `prev == null`, so no generation bump, no fetch.
2. Closed-app settings change:
   - Garmin official AppBase docs: `onSettingsChanged()` called when settings changed by Garmin Connect Mobile while app is running.
   - If changed while closed/glance, reopen relies `getInitialView()` -> `refreshForeground(false)` (`source/App.mc:22-32`).
   - `refreshForeground(false)` returns if `fts` fresh or last attempt fresh (`source/App.mc:102-113`), without checking selected provider vs cached meta provider.
3. Footer labels cache, not selection:
   - `Wx.sourceLabel()` `source/Wx.mc:2294-2297`: label from `meta[0]` if meta exists, else selected provider.
   - `Wx.attribution()` same meta-first (`source/Wx.mc:2298-2310`).
   - Footer `source/Views.mc:532-534` uses `sourceLabel()`.
   - Therefore footer correctly labels old cached Open-Meteo data, but user sees provider change ignored because no new fetch/cache replacement occurred.
4. Cache identity only checked at fetch start:
   - `OwmService.start()` reads selected provider, cacheMatches, invalidates mismatch (`source/OwmService.mc:57-75`).
   - If refresh gate prevents start, mismatch never detected.
5. E04 worsens loop:
   - Open-Meteo attempt sets `lastAttemptTs`, deletes cache, stores meta Open-Meteo before fetch (`source/OwmService.mc:72-75`), fails E04.
   - Switch OWM: first-change/closed-app gate may not force fetch; reopen attempt freshness can suppress; footer meta still Open-Meteo.

### Exact fix plan

1. Seed/compare fetch settings key on every app start/open, not only settings change.
2. Provider/key/location identity is fetch trigger independent of refresh interval:
   - On open/resume/settings change, if selected provider != meta provider, or key/location identity changed, force one coalesced fetch.
   - Cosmetic settings still 0 HTTP.
3. `onSettingsChanged()`: if prev null, treat as changed when selected identity differs from cache meta; never silently overwrite key without action.
4. Footer during pending switch: show selected provider plus stale/loading/error state, or label cached data explicitly stale. Do not present old provider as current selection.
5. Preserve last-good cache until new provider parse succeeds; quarantine by provider/location identity.
6. Generation gate: old provider callbacks cannot store after switch.
7. Tests every permutation:
   - Open-Meteo -> OWM/MET/NWS/Pirate and reverse.
   - Settings changed while app running, closed, glance.
   - First change after fresh install/upgrade with no fetchSettingsKey.
   - Fresh fts/lastAttempt, E04 prior attempt, blank/invalid key.
   - Footer/attribution/glance update only after successful selected-provider fetch, pending state explicit.
   - Host assertions: only selected provider requested, MET+DWD sole pair exception.

## Consolidated fix order

1. Provider-switch identity gate and last-good cache preservation. This unblocks OWM and glance fields.
2. Open-Meteo payload reduction/TEXT scan and E04 detail reproduction.
3. Real glance dependency cleanup and real glance simulator/device proof.
4. Icon glyph scale to 2px inset.
5. Full simulator gate, complete unique app-page photos, Christopher approval before upload, device proof after install.

## Device proof required

1. Glance list photo: larger transparent icon, fields visible, no blank band.
2. Open-Meteo selected: no E04, or exact E04 detail with stale fields preserved.
3. Switch Open-Meteo -> OWM in settings while app closed and while running: footer/data become OWM after one fetch, no Open-Meteo request.
4. Switch every other provider: footer/data/host match selection.
5. E04/failure after switch: last-good fields remain, error explicit, glance not blank.

## Sources

- Garmin Glances: https://developer.garmin.com/connect-iq/articles/core-topics/Glances.html
- Garmin Resources scope: https://developer.garmin.com/connect-iq/core-topics/resources
- Garmin AppBase onSettingsChanged: https://developer.garmin.com/connect-iq/api-docs/Toybox/Application/AppBase.html
- Repo commit `118baa7`, files/lines cited above.
- Photo `workspace/user/files/f15c9698-94d1-44df-a32e-8866e7775ab4_8_0x3w.jpg`.

## OWM regression: worked Dec 31, broken 1.0.11

Christopher Jan 1, 2027 12:47 PST: OpenWeatherMap was working yesterday, so this is a regression QA missed. Verified from git history. He is correct for settings changed while app was running.

### Exact regression commit

Commit `118baa7`, Jan 1, 2027 12:12 PST, `Weather To Go 1.0.11 providers Gap9/10/11/13 device fixes`, parent `e10ea94` 1.0.10 Jan 1, 2027 01:15 PST.

Three changes in that one commit combine:

1. **Provider default changed, approved but exposed the bug.** `resources/settings/properties.xml`: provider default `0` MET through 1.0.10 -> `3` Open-Meteo in 1.0.11. Settings list order became `3,0,2,1,5`. Fresh/no stored provider now starts Open-Meteo. Valid stored OWM `1` is preserved by migration; mapping did not break.
2. **Settings-change refresh changed from unconditional to unseeded-key gated.** Dec 31 1.0.1 `11ad177` through 1.0.10 `e10ea94`, `onSettingsChanged()` always called `refreshForeground(true)` when a non-seed view existed. Any provider change while app running forced a fetch, so OWM worked. In `118baa7`, new `fetchSettingsKey()` / Storage `fetchSettingsKey` gate refreshes only if `prev != null && prev != key`. Nothing seeds `fetchSettingsKey` on install, upgrade, `onStart`, or `getInitialView`. First fetch-affecting settings change after upgrade has `prev == null`, stores the new key, and does no generation bump and no fetch. That is the primary regression.
3. **Reopen suppression widened.** `118baa7` added `lastAttemptTs` suppression to `refreshForeground(false)`, in addition to existing fresh `fts` suppression. Open-Meteo E04 attempt therefore also blocks reopen retry/provider switch for the configured interval. Closed-app settings change never calls `onSettingsChanged()` while closed, and reopen does not compare selected provider with cached `meta[0]` before applying freshness gates.

### Why footer still says Open-Meteo

Footer/source label was already cache-first before 1.0.11: 1.0.10 `sourceLabel()` read Storage `src`; 1.0.11 reads `meta[0]`. Yesterday forced fetch reached `OwmService.start()`, selected OWM, and updated cache identity, so footer changed. In 1.0.11, new `cacheMatches()` and `invalidateCache()` also only run inside `OwmService.start()`. The broken settings gate prevents `start()` from running, so cache identity is never checked, old Open-Meteo `meta` remains, and footer correctly labels old cache while appearing to ignore the new selection. If `start()` had run, `storeMeta()` writes selected provider before fetch, so footer would switch to OWM even before success. Persistent Open-Meteo footer is therefore evidence the fetch chain never started, assuming the OWM property synced to the watch.

Cache identity and footer exposed the regression; neither is the primary cause. Primary cause is the unseeded `fetchSettingsKey` first-change no-op, with closed-app/fresh-cache and `lastAttemptTs` suppression as second path.

### Why 55 tests passed

1.0.10 had 51 `test*` functions. 1.0.11 added exactly 4, total 55: `testGap13HostsUaRefreshStale`, `testCanonicalConditions`, `testDwdMergedAndOwmBlocks`, `testTimezoneDstAndAirScale`. None tests the changed lifecycle behavior.

Verified QA holes at `118baa7`:

- No test references `fetchSettingsKey`, `onSettingsChanged`, `refreshForeground`, `cacheMatches`, or `sourceLabel`.
- `testSettingsChangeSimulation` is misnamed for this regression: it writes Properties directly, never changes provider, never calls `onSettingsChanged()`, never seeds/checks Storage, never asserts a fetch starts. It only proves property read-back and coordinate parsing.
- `testGap13HostsUaRefreshStale` tests pure `hostAllowed()` strings, User-Agent strings, refresh value, and stale arithmetic. It does not record actual requested hosts, start a provider switch, or prove only selected provider is requested.
- Migration tests prove valid OWM selection is preserved as a pure function. They do not prove selecting OWM triggers OWM fetch or updates footer/cache.
- `tools/settings_save_sim.py` is static XML/form validation: provider list/default and removed settings. It does not execute app lifecycle, Storage, settings callback, or HTTP.
- Simulator seed bypasses the bug: seed mode suppresses `refreshForeground()` and settings refresh; `SeedHook` directly writes provider, `cur/hr`, `src`, and mostly `meta`. State 31 writes provider OWM and `src` OWM but leaves `meta` Open-Meteo from seed data, so it does not even model a consistent completed OWM switch. Thirty-six seed screenshots prove rendering of injected states, not provider transition.
- No golden regression test reproduced Dec 31 behavior first: change provider while running -> forced fetch -> selected host -> footer/cache update. The optimization to make cosmetic settings 0 HTTP shipped without a lifecycle test for its own new gate.

### Mandatory regression matrix before next upload

Golden test first: at `118baa7`, first provider change with absent `fetchSettingsKey` must reproduce no-fetch failure; after fix, same test must start exactly one selected-provider chain. Also retain Dec 31 golden behavior: provider change while running forces fetch regardless of fresh cache.

| Dimension | Required cases |
|---|---|
| Ordered provider switches | All 20 ordered pairs among Open-Meteo, MET+DWD, NWS, OpenWeatherMap, Pirate; plus same-provider reselection |
| App state when setting changes | Foreground running, glance only, app closed then reopen, background wake, fetch already in flight |
| Storage before switch | `fetchSettingsKey` absent (fresh install and upgrade), present same, present different; no cache, matching cache, mismatched provider cache, mismatched location cache |
| Freshness | Fresh `fts`, stale `fts`, fresh `lastAttemptTs` after success, fresh `lastAttemptTs` after E04/failure, stale attempt |
| Key/location | Valid key, blank key, key changed only, One Call toggled, location changed only, cosmetic setting only |
| Result | Success, E04/transport failure, blank-key E01, provider HTTP error |

Assertions every applicable case:

1. Fetch-affecting identity change starts exactly one coalesced chain; cosmetic change starts zero HTTP.
2. Actual requested-host log contains only selected provider hosts; MET+DWD is sole pair exception. Pure `hostAllowed()` assertions do not count.
3. Old-provider in-flight callback cannot store data, footer, glance, Places, AQI, or What Changed after switch.
4. Footer/attribution/glance show selected provider pending state immediately, then selected provider data after success; failure preserves last-good fields explicitly stale, never presents old provider as current selection.
5. Cache `meta`, `src`, air, Places, prev/What Changed identity all match selected provider/location after success; mismatch quarantined, not silently reused.
6. Fresh cache and fresh failed attempt never suppress provider/key/location identity change.
7. First change after fresh install and after upgrade from 1.0.10 both work with absent `fetchSettingsKey`.
8. Closed-app change works on reopen; glance-only change works on next glance/background/foreground according to provider fetch rules, with explicit pending/stale state.
9. Simulator fr970 lifecycle test, not seed injection, plus Forerunner 970 device proof for at least Open-Meteo -> OWM running, Open-Meteo -> OWM closed/reopen, OWM -> MET+DWD, and one blank-key provider. Device proof records footer photo and requested-host evidence available from app diagnostics/log; simulator pass is not device proof.

No next upload approval request until this matrix passes or every unrun case is listed as unverified with blocker. Implementation reports exact matrix count pass/fail, not only total unit tests.
