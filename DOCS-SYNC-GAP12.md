# Weather To Go Gap 12: Documentation Sync Ownership

Status: approved Jan 1, 2027 and executed for design-owned docs. Implementation proof, regenerated photos, and listing approval still owed.
Date: Jan 1, 2027.
Scope: Weather To Go design documentation, GitHub Pages, store description, hero, previews, listing assets, private implementation README/checklist claims, settings strings, and code claims that users or Christopher can see.

## Conclusion

Docs, GitHub Pages, store copy, hero/previews, settings, private README/checklist, and current code describe different app states.

Root cause is not one stale page. There is no enforced single source of truth, no change packet tying an approved Christopher decision to every affected surface, no implementation completion report contract, and no release gate that fails when stale claims remain.

Christopher clarification Jan 1, 2027 is the ownership rule for this proposal:

- Design Agent is the only agent who updates documentation and GitHub Pages.
- Implementation Agent never updates documentation.
- Implementation Agent only reports exact behavior changes, code, tests, simulator/device proof, version, commit, screenshots/photos, and unresolved differences.
- Hourly coordination, if approved, means Design checks Implementation reports/commits and updates docs. It never means Implementation edits docs.

## Approved decision baseline used for audit

Audit compared surfaces against these Jan 1, 2027 decisions:

- Open-Meteo default, Free and Pro.
- MET Norway + DWD rain percent through Bright Sky as one no-key provider.
- NWS US, hourly endpoint only; no daily endpoint, no raw grid.
- OpenWeatherMap free forecast uses actual 3-hour range columns; One Call hourly only when user selects One Call.
- MET + DWD: hourly columns remain hourly; only blue rain-percent cell merges across six hours when only six-hour percent exists; no extra label.
- WeatherAPI.com removed from Weather To Go.
- Visual Crossing skipped; no account, selector, key field, hero/store claim.
- Government/external alerts removed everywhere; user-configured Weather To Go alerts kept, Free 1 configurable alert, Pro 7 customizable alerts.
- Air Quality and UV: use provider payload when present; separate endpoint fixed hourly when needed; AQI scale labeled; missing AQI/UV = N/A, no fake Good/Low.
- Regular main fetch setting 15/30/45/60 minutes. Separate endpoint calls fixed hourly.
- Missing/incomplete field = N/A everywhere, replacing dash dash and Not provided. Feels-like fallback to temperature is the explicit exception.
- User never configures payload size or fetch duration. Internal deterministic screen-driven fetch optimization; today/tomorrow first; split smaller payloads when needed; no fake horizon/hourly.
- Never include email, links, version, unique/hashed/random identifier in provider requests. MET and NWS User-Agent exactly `Weather To Go fr970`; other providers no custom User-Agent if Connect IQ allows omission.
- Provider latest data requested now is not stale. Stale means app cache overdue because refresh failed or selected interval passed.
- Internal cap 500 requests per provider per day, all providers. No user-facing OpenWeatherMap account-cap or billing warning.
- Gap 9 condition normalization approved: one canonical condition word/icon/background/alert semantics across providers; unknown/missing N/A; precip percent never overrides condition.
- Gap 10 Provider Consensus removal approved: no Providers agree percent, no consensus fetches/setting/docs/store/preview claims. Tomorrow uses selected provider only.
- Gap 11 timezone/DST was pending at audit time; Christopher approved it Jan 1, 2027 after research. Docs label it approved target until implementation and device proof.

## Current repository state verified Jan 1, 2027

### Public docs repo

Local path: `~/workspace/weather-to-go-docs/`
Remote: `https://github.com/novaguomuse/weather-to-go-docs.git`
Live Pages: https://novaguomuse.github.io/weather-to-go-docs/

Git status at audit:

- Modified, uncommitted: `SPEC.md`, `STORE-DESCRIPTION.md`, `providers.html`, `settings.html`.
- Untracked design research: `CONDITION-MAPPING-GAP9.md`, `PROVIDER-CONSENSUS-GAP10.md`, `PROVIDER-SCREEN-GAP-AUDIT.md`, `PROVIDER-SPEC-MET-DWD-VISUAL-CROSSING.md`.
- Latest commit: `c3f3c91 Update store description help payment and presets`.
- Prior commits include `a99d4f7 Add approved store description`, `4e2fcc6 Sync docs to 1.0.8 previews and settings`.

Risk: local docs, committed docs, and live Pages are three different states. Modified local files already contain some Jan 1 provider-spec material, but still contain superseded WeatherAPI, Visual Crossing, government alerts, Open-Meteo Free-only, MET default, Provider Consensus, Forecast hours/days, and cap 200 claims. Untracked research files are not public source of truth and must not be treated as deployed docs.

### Private implementation repo

Local path: `~/workspace/owm-weather-970/`
Latest commit at audit: `e10ea94 Weather To Go 1.0.10 visual QA spacing hero moods`.
Git status at audit: modified `tools/make_v110_listing.py`; untracked screenshots/assets and tools.

Risk: private README/checklist is a long historical implementation log plus checklist. It contains current claims, superseded claims, and historical version notes in same file without a clear current-state header separating live truth from history. Design cannot safely copy claims from it without checking code, tests, version, and Christopher decisions.

## Stale inventory

### Live GitHub Pages

Live pages fetched Jan 1, 2027 about 10:21 PST.

| Surface | Stale claim | Approved truth | Evidence |
|---|---|---|---|
| Home | Provider consensus in Pro list | Gap 10 removal approved | Live home lines 4-5, 28 |
| Home | Status 1.0.3 uploaded, 1.0.8 built not uploaded | Later 1.0.10 built; Jan 1 upload instruction status unverified in design chat | Live home lines 7-8 |
| Home | MET Norway default | Open-Meteo default Free and Pro | Live home line 14 |
| Home | Open-Meteo Free only, locked for Pro | Open-Meteo Free and Pro, default | Live home line 14 |
| Home | Government alerts where provider supplies them | Government/external alerts removed | Live home line 16 |
| Home | 1.0.8 simulator previews | Current candidate/photos must match current build and approved unique app-page set | Live home line 34 |
| Providers | MET Norway default, no DWD supplement in live table | Open-Meteo default; MET + DWD one provider | Live providers line 10 |
| Providers | NWS government alert text available | Government alerts removed; NWS hourly only | Live providers lines 15-16 |
| Providers | Open-Meteo Free only, locked E11 | Open-Meteo Free and Pro, default | Live providers lines 18-19 |
| Providers | Set OpenWeather account daily limit to 1,000; app cap default 200 | No user billing/account-cap warning; internal cap 500/provider/day | Live providers lines 28-29 |
| Providers | Missing Pirate Weather, MET + DWD detail, AQI/UV separate hourly, N/A, fetch rules, User-Agent/privacy request rule | Provider page must reflect approved provider set and limits | Live providers lines 6-29 |
| Settings | 1.0.8, 59 settings | Settings count/schema must come from current build report | Live settings line 25 |
| Settings | Provider default MET Norway; options omit MET + DWD and Pirate | Open-Meteo default; MET + DWD, NWS, Open-Meteo, OpenWeatherMap, Pirate | Live settings lines 31-32 |
| Settings | Custom/Now options include Weather Alert and Data Age; omit Pressure/Visibility in live list | Government alert field removed; Custom 8 fields; Pressure/Visibility code fields need docs sync if retained | Live settings lines 40-56, 102-109 |
| Settings | Forecast hours 168, Forecast days 8 user settings | Internal deterministic fetch; no user fetch-duration settings | Live settings lines 84-86 |
| Settings | Provider consensus On | Gap 10 removal approved | Live settings line 88 |
| Settings | Refresh 15/30/60 only | Regular fetch 15/30/45/60; separate endpoints hourly | Live settings line 98 |
| Settings | Daily One Call cap 200, set account limit 1000 | Internal cap 500/provider/day; no user warning | Live settings line 100 |
| Settings | Graph hours free cached data, 12/24 only | Pro 24h or custom range; Free 12h default | Live settings line 140 |
| Alerts | Government alerts Free; provider government alert explanation; not provided | User-configured alerts only; missing = N/A | Live alerts lines 6, 22-23 |
| Alerts | Free 1 standard rain-start at event time | Free 1 configurable alert; lead-time gating discrepancy still needs explicit Christopher decision if copy changes | Live alerts line 8 |

### Local public docs files

These are local file claims, some uncommitted. They are not live Pages proof.

| File | Stale claim | Evidence |
|---|---|---|
| `index.html` | Provider consensus, 1.0.3/1.0.8 status, MET default, Open-Meteo Free only locked Pro, government alerts, 1.0.8 previews | `index.html:2-3` |
| `providers.html` | MET + DWD default; NWS government alerts; Open-Meteo Free only E11; WeatherAPI; Visual Crossing | `providers.html:4-10` |
| `settings.html` | Next-build provider order MET + DWD default, Open-Meteo Free only, WeatherAPI, Visual Crossing, key fields for removed/skipped providers | `settings.html:7-13` |
| `settings.html` | Forecast hours/days, Provider consensus, Daily One Call cap 200/account limit | `settings.html:34-42` |
| `alerts.html` | Government alerts and not provided | `alerts.html:2-3` |
| `SPEC.md` | Custom six configurable cells | `SPEC.md:29` |
| `SPEC.md` | Government alerts | `SPEC.md:30` |
| `SPEC.md` | MET + DWD default; Open-Meteo Free only locked; WeatherAPI; Visual Crossing | `SPEC.md:36-42` |
| `SPEC.md` | Missing labeled values/error codes, not N/A rule | `SPEC.md:44` |
| `SPEC.md` | Provider consensus in Pro value | `SPEC.md:49` |
| `SPEC.md` | Full provider plan points to superseded Visual Crossing spec | `SPEC.md:45` |
| `STORE-DESCRIPTION.md` | Severe weather alerts when available from source | `STORE-DESCRIPTION.md:12` |
| `STORE-DESCRIPTION.md` | MET + DWD default; Open-Meteo Free only; WeatherAPI and Visual Crossing BYOK | `STORE-DESCRIPTION.md:18-21` |
| `STORE-DESCRIPTION.md` | Visual Crossing attribution | `STORE-DESCRIPTION.md:23` |
| `STORE-DESCRIPTION.md` | KiezelPay payment flow presented as live route | `STORE-DESCRIPTION.md:46-51`; payment vendor/integration not final/live |
| `STORE-DESCRIPTION.md` | Donation placeholder | `STORE-DESCRIPTION.md:55`; must not go public |
| `README.md` | Provider consensus; status latest built 1.0.8 | `README.md:5,25` |
| `changelog.html` | Historical entries include government alerts, Open-Meteo Free only, MET default | `changelog.html:3-4`; acceptable only if clearly historical by version, not current claim |
| `privacy.html` | Only OpenWeatherMap key named; coordinates to selected provider; MET truncation | `privacy.html:2-4`; missing Pirate key, Bright Sky/DWD supplement, Open-Meteo AQI separate call, MET/NWS User-Agent, never email/link/identifier rule, Places/Consensus removal effect |
| `support.html` | Support contact will be listed before public release | `support.html:11`; unresolved public-release blocker |
| `how-to-use.html` | Air Quality word and AQI unconditional | `how-to-use.html:11`; must qualify provider/scale/region and N/A |
| `assets/` | Docs assets are v108 previews plus older cover/free/pro screens | `assets/free-v108.jpg`, `assets/pro-v108.jpg`, `assets/pro-moods-v108.jpg`, plus older `free-screens.jpg`, `pro-screens.jpg`; not current unique app-page photo set |

### Superseded research/spec files in docs repo

| File | Problem | Required handling |
|---|---|---|
| `PROVIDER-SPEC-MET-DWD-VISUAL-CROSSING.md` | Name and content include Visual Crossing, WeatherAPI, Open-Meteo Free-only, MET default, government alerts | Mark superseded at top or replace with current provider spec; do not send to Implementation as current truth |
| `PROVIDER-SCREEN-GAP-AUDIT.md` | Audit recommendations include government alerts and older provider defaults | Keep as dated audit history only; add superseded-decisions note if retained |
| `CONDITION-MAPPING-GAP9.md` | Approved Gap 9 design research | Current design packet until implementation proof; then fold final behavior into SPEC/providers/settings/store and archive packet status |
| `PROVIDER-CONSENSUS-GAP10.md` | Approved removal research | Current design packet until implementation proof; then fold removal into SPEC/providers/settings/store/previews and archive packet status |

### Private README/checklist

Private file: `~/workspace/owm-weather-970/README.md`.

Stale or conflicting claims found:

- WeatherAPI/Pirate proof and WeatherAPI BYOK Free+Pro: `README.md:55,96-105`.
- Government alerts in Alerts rows/checklist: `README.md:138,329-330,454,554`.
- Provider Consensus display/fetch/toggle: `README.md:145,322,356,436-440,477,491,558-561,861,867`.
- Open-Meteo Free only locked Pro E11: `README.md:289-290,485,691`.
- Forecast hours/days configurable: `README.md:413,486,863-867`.
- User-Agent old version/contact claim: `README.md:380`.
- One Call hourly 168h claim: `README.md:558-561`; conflicts audit finding One Call hourly 48h and internal fetch optimization. Must verify exact endpoint behavior before any docs claim.
- Checklist rows mix historical implementation status with current product truth. Design must not treat checklist Yes as current approved behavior without code/test/version evidence.

Ownership consequence: private README is documentation. Under Christopher clarification, Design owns updating it if it remains a documentation/checklist surface. Implementation must not edit it. Implementation reports exact code/test/proof; Design updates README/checklist from that report after verification.

### Settings strings and code claims

Current code/settings still contain superseded behavior because approved Jan 1 changes are not all implemented/proven:

| Surface | Stale claim/behavior | Evidence |
|---|---|---|
| Settings string | WeatherAPI key | `resources/strings/strings.xml:14` |
| Settings string | Daily One Call cap max 200 account limit 1000 | `resources/strings/strings.xml:29` |
| Settings string | Open-Meteo Free only | `resources/strings/strings.xml:125` |
| Settings string | WeatherAPI provider | `resources/strings/strings.xml:126` |
| Settings strings | Forecast hours/days, Provider consensus | `resources/strings/strings.xml:174-176` |
| Properties | dailyCap 200, forecastHours 168, consensusOn true | `resources/settings/properties.xml:12,63,65` |
| Settings XML | Forecast hours, consensus, daily cap settings exposed | `resources/settings/settings.xml:368,378,409` |
| Request helper | User-Agent version + contact email | `source/OwmService.mc:241,250` |
| Cap code | dailyCap default 200 | `source/OwmService.mc:173` |
| Consensus fetch/storage | consensus job and storage | `source/OwmService.mc:520,604,940,985-988` |
| Government alerts | NWS government alert job/comments | `source/OwmService.mc:935`; `source/Wx.mc:816-818`; `source/Views.mc:1448-1450` |
| Open-Meteo lock | E11 Free only | `source/Wx.mc:2004,2118`; tests `source/Tests.mc:686,1004-1008,1639-1647` |
| WeatherAPI provider | provider label/path remains | `source/Wx.mc:2157` |
| Consensus display | Providers agree percent | `source/Wx.mc:3052-3063`; `source/Views.mc:1267-1269` |
| Stale footer | stale after fixed threshold in footer code | `source/Views.mc:512-516`; must match provider-latest-not-stale rule |

These are implementation backlog items, not documentation-only fixes. Docs must distinguish approved target behavior from current beta behavior until implementation proof exists. Public docs must not claim approved-but-unimplemented behavior as already live in downloadable beta.

### Hero, previews, listing assets, photos

Verified asset sets:

- Docs assets: v108 previews in `~/workspace/weather-to-go-docs/assets/`.
- Private screenshots: v108, v109, v110 state captures and review sheets under `~/workspace/owm-weather-970/screenshots/`.
- Listing assets: v109 and v110 hero, cover, device icons, previews 01-08 under `~/workspace/your_files/owm-weather-970/listing-v109/` and `listing-v110/`.
- Design listing assets v103 under `~/workspace/your_files/owm-weather-970-design/listing-assets-v103/`.

Stale risks:

- Hero provider bullet must be redone after provider decisions: Open-Meteo default first, no-key vs BYOK, limitations concise, Weather providers label, no WeatherAPI/Visual Crossing/government alerts/Provider Consensus.
- Preview 02/06 and Pro sheets were reported in Gap 10 research to show `Providers agree 82%` on Tomorrow. Those photos cannot be reused after Gap 10 removal.
- Unique app-page photo set rule: Hero, Cover, Preview 01 Free, Preview 02 Pro, Preview 03 Moods only, unless Christopher approves more. Duplicate review sheets plus listing previews caused confusion Jan 1.
- Every implementation completion must show Christopher all photos used on app page, accurate to simulator and watch rendering, before upload approval.
- Photo text is documentation. OCR/grep cannot prove photo claims. Design must visually inspect every hero/preview/cover photo for provider names, government alerts, consensus, Free/Pro labels, condition words, N/A, overlap, outside-circle text, duplicate screens.

## Source-of-truth model proposed

One canonical design record, many generated or checked surfaces.

### Canonical records Design owns

1. `SPEC.md`: current approved product behavior, versioned by spec revision and date. Separates:
   - Approved target behavior.
   - Current downloadable beta behavior.
   - Built-not-uploaded candidate behavior.
   - Historical changelog.
2. `DECISIONS.md` proposed: dated Christopher decisions, superseded decisions, approval status. Every decision gets ID, date, exact wording summary, affected surfaces, implementation status, proof status.
3. `CHANGE-PACKETS/` proposed: one packet per approved change sent to Implementation. Packet includes spec revision, decision IDs, exact behavior, must-not list, affected docs/store/hero/photos/settings, acceptance tests, proof required.
4. `STORE-DESCRIPTION.md`: exact store copy candidate, labeled draft/live, version, last Christopher approval date.
5. `LISTING-ASSETS.md` proposed: exact hero/cover/preview files, hashes, version, simulator/device proof status, Christopher photo approval status.
6. Public Pages HTML: user documentation generated or manually synced from SPEC by Design only.
7. Private README/checklist current-state section: Design-maintained summary of implementation proof reported by Implementation. Historical log remains dated history, not current truth.

### Truth states every claim must carry

Every user-facing claim must be one of:

- Live in downloadable beta, with version.
- Built candidate, not uploaded, with version.
- Approved target, not implemented/proven yet.
- Historical, with version/date.
- Removed/skipped, not offered.
- Unverified.

No surface may mix these states without label. Example: public Pages may say Open-Meteo is approved default for next build only if downloadable beta still differs; store listing for downloadable beta must describe downloadable beta, not future target.

## Ownership RACI

| Work | Design Agent | Implementation Agent | Christopher |
|---|---|---|---|
| Product decisions | Propose, research, record | Report constraints/proof | Approve |
| Specs and change packets | Own, write, version | Read, acknowledge, ask conflict questions | Approve when required |
| Documentation and GitHub Pages | Sole editor | Never edit | Approve major copy/process |
| Store description draft | Sole editor | Report exact implemented behavior | Approve before listing use |
| Hero/previews/listing photos | Own final set, visual QA, show all photos | Produce simulator/device captures and candidate assets only | Approve upload after all photos |
| Private README/checklist documentation | Sole editor of documentation/checklist current state | Never edit; report code/tests/proof | Approve process |
| Code/settings strings/resources | Specify exact labels/behavior | Own implementation | Approve behavior |
| Tests/simulator/device proof | Define acceptance, review evidence | Run and report exact results | Device proof on his watch when needed |
| Uploads | Verify docs/photos/gate complete | Upload only after Christopher approval | Approve upload |
| GitHub Pages deploy | Own commit/push/deploy verification after approval | Never edit/deploy docs | Approve process/cleanup |
| Garmin listing edits | Own copy/photos packet | Execute only approved listing/upload steps if assigned | Approve |

Hard rule: if Implementation finds docs wrong, it reports discrepancy to Design. It does not fix docs. If Design finds code wrong, Design sends approved change packet or bug report to Implementation. Design does not edit app code.

## Options ordered by biggest gain

| Rank | Option | Gain | Cost/risk | Recommendation |
|---:|---|---|---|---|
| 1 | Change packet + manifest/checklist gate for every approved decision and implementation completion | Prevents stale surfaces at source; every change lists affected docs/store/hero/photos/settings/tests before work starts | Requires discipline every change | Adopt immediately |
| 2 | Implementation completion contract: exact behavior report, commit, version, tests, proof, screenshots, known differences; Design updates docs from report | Enforces sole design ownership; stops implementation docs edits and vague done claims | Implementation reports must be detailed | Adopt immediately |
| 3 | Docs-first spec versioning with DECISIONS.md and truth states | Separates approved target, beta live, candidate, historical; prevents future behavior marketed as live | Initial cleanup effort | Adopt immediately |
| 4 | Automated stale-claim grep + link/photo manifest verification before docs commit and upload approval | Catches WeatherAPI, Visual Crossing, government alerts, consensus, cap 200, email User-Agent, duplicate photos | Grep cannot judge context/history/photos; needs allowlist | Adopt with Design review |
| 5 | Hourly Design coordination check while implementation work active | Design checks Implementation reports/commits hourly, updates docs, flags drift before upload | Cron noise if no active work; must not message Christopher hourly unless change/blocker | Adopt only during active implementation/build/upload windows |
| 6 | GitHub Pages deploy verification after every docs push | Proves live Pages match committed docs; catches cache/deploy failure | Requires waiting/checking live URLs | Adopt every docs publish |
| 7 | Upload approval gate with all app-page photos | Christopher reviews exact listing photos accurate simulator/watch before upload | More photos to inspect each build | Already required; formalize manifest |
| 8 | Fully generated docs from one structured data file | Strongest consistency long term | Large refactor, HTML/store/photo copy still needs human design judgment | Defer until cleanup stable |

## Recommended exact process

### A. When Christopher approves a design decision

Design, same turn or before sending Implementation:

1. Record decision in `DECISIONS.md` with ID, date/time, exact decision, superseded decision, approval evidence.
2. Update `SPEC.md` approved-target section and truth state.
3. Create change packet `CHANGE-PACKETS/YYYY-MM-DD-<slug>.md` with:
   - Decision IDs.
   - Exact behavior.
   - Must-not list.
   - Affected code/settings/screens.
   - Affected docs/Pages/store/hero/previews/photos/privacy/support/changelog/private README.
   - Acceptance tests and proof required.
   - Docs surfaces Design will update after implementation proof, and any docs that must change immediately because approved target changed.
4. Run stale-claim grep across docs/store/settings strings/code claims.
5. Send Implementation only approved packet. Approval means send; research/proposal does not.
6. Implementation acknowledges packet ID, spec revision, file list, must-not list, acceptance checklist. It does not edit docs.

### B. While Implementation works

Design hourly coordination check, only when implementation work is active:

1. Check Implementation chat/report, private repo commits/diff summary, version, tests, screenshots.
2. Compare reported behavior to change packet and SPEC.
3. Update docs draft surfaces owned by Design when behavior is proven or when approved-target docs need correction.
4. Flag drift to Implementation as discrepancy report, not docs edit by Implementation.
5. Notify Christopher only for blocker, approval needed, missed update rule, or completed review packet. Hourly job itself is internal coordination, not hourly user spam.
6. Stop hourly job when implementation result delivered, docs synced, photos shown, and upload decision made or work paused.

Long-work rule still applies separately: any parallel long agent needs 15-minute update timer before spawning, verified next update time, agent/running time/last activity/progress/blocker/next update. Hourly docs coordination does not replace 15-minute long-work updates.

### C. Implementation completion report contract

Implementation completion is not accepted until report contains:

- Change packet ID and spec revision implemented.
- Version/build number, commit hash, branch, files changed.
- Exact behavior changes, screen by screen and provider by provider.
- Settings added/removed/renamed, defaults, migration behavior, settings count/schema bytes.
- Request changes: endpoints, headers, User-Agent, cap counting, cache, payload sizes.
- Tests run: unit, simulator gate, settings save/reopen, provider payloads, memory/headroom, failures.
- Device proof status: proven on Forerunner 970, simulator only, or owed.
- Screenshots/photos: exact file paths, hashes, simulator/device source, seed/state, all app-page photos.
- Known differences from spec, unresolved bugs, unverified claims.
- Upload status: not uploaded, uploaded version, listing status, beta link if uploaded after approval.
- Explicit statement: no documentation files edited by Implementation.

Design then verifies report against code diff/tests/photos before updating docs as current behavior.

### D. Design docs update after proof

Design updates, in one docs change set:

- `SPEC.md`
- `DECISIONS.md`
- `README.md`
- `index.html`
- `how-to-use.html`
- `settings.html`
- `providers.html`
- `alerts.html`
- `privacy.html`
- `support.html`
- `changelog.html`
- `STORE-DESCRIPTION.md`
- Hero/preview/listing asset manifest and image files
- Private README/checklist current-state section
- Superseded research/spec banners

Design commits/pushes docs only after Christopher approval for cleanup/process or when prior approval clearly covers docs sync. Design verifies GitHub Pages live URLs after deploy: home, providers, settings, alerts, privacy, support, changelog, store description source if public.

### E. Automated verification gate

Before docs commit, Pages deploy, listing edit, or upload approval request, Design runs and records:

1. Stale-claim grep with allowlist for dated historical changelog/research:
   - `WeatherAPI`, `Visual Crossing`, `government alert`, `Providers agree`, `Provider consensus`, `Open-Meteo Free only`, `locked for Pro`, `MET Norway default`, `Forecast hours`, `Forecast days`, `Daily One Call cap`, `account limit 1000`, `cap.*200`, contact email in request code, `Weather-To-Go/`, `Not provided`, dash-dash missing-field copy, `Best Today` visible title, `donation link to be added`.
2. Required-claim grep:
   - Open-Meteo default Free and Pro.
   - MET Norway + DWD one provider.
   - NWS hourly only.
   - OpenWeatherMap free 3-hour blocks.
   - User-configured alerts only.
   - N/A missing fields.
   - Fetch 15/30/45/60, separate endpoints hourly.
   - Internal cap 500, no billing warning.
   - User-Agent `Weather To Go fr970`, never email/link/identifier.
3. Link check: Pages nav, docs links, Garmin beta link, provider attribution links, KiezelPay links only if payment approved/live.
4. Settings cross-check: docs settings table generated/compared from current settings XML/strings and Implementation report; count/schema/default/options match.
5. Photo manifest check: exact unique app-page set, hashes, dimensions, version, no duplicates, visual inspection for stale text, overlap, outside circle, Free/Pro labels.
6. Truth-state check: live beta vs candidate vs approved target vs historical labels on every surface.
7. Pages deploy check: live fetched text contains new required claims and lacks stale claims outside historical allowlist.

Gate failure blocks docs publish and upload approval request. Design fixes docs or sends discrepancy to Implementation; Implementation never edits docs to pass gate.

### F. Upload approval gate

Before asking Christopher to approve upload, Design shows:

- Version/build, commit, change packets included.
- Test/simulator/device proof summary.
- Docs/Pages/store sync status and live URLs if published.
- All photos used on app page: Hero, Cover, Preview 01 Free, Preview 02 Pro, Preview 03 Moods, plus any additional approved previews/icons.
- Photo accuracy statement: simulator or device source, seed/state, known differences.
- Stale-claim gate result.
- Known unresolved items, including Gap 11 implementation/device proof until reported and verified.

No upload without Christopher approval after complete photo set.

## Cadence and triggers

| Trigger | Design action | Timing |
|---|---|---|
| Christopher approves decision | Record decision, update SPEC target, create change packet, grep affected surfaces | Same turn before Implementation handoff |
| Design sends spec/packet to Implementation | Include docs surfaces affected and completion report contract | At handoff |
| Implementation acknowledges packet | Verify packet ID/spec revision/must-not list | On acknowledgment |
| Active implementation work | Hourly Design coordination check of reports/commits/drift | Hourly while active; stop when delivered/paused |
| Implementation reports completion | Verify diff/tests/photos, update docs, run gate | Before reporting complete to Christopher |
| Docs commit/push | Verify Pages live after deploy | Same docs publish |
| Upload candidate ready | Show all app-page photos and gate result | Before upload approval request |
| Upload completed after approval | Update changelog/status/store/docs truth state, verify listing | Same turn after upload proof |
| Provider terms/API change discovered | Record decision/research, update SPEC target or blocker | Before marketing claim changes |
| Weekly idle check | Optional stale grep/link check only if Christopher approves recurring job | Not recommended idle; event-driven is cleaner |

## Avoiding duplicate or conflicting edits

- Single docs editor: Design Agent only.
- Implementation branch/commits must not touch documentation paths. If a commit touches docs, Design rejects completion report until docs change is separated/reverted by Implementation code owner or explicitly reassigned by Christopher. Design does not silently accept implementation docs edits.
- Documentation paths include public docs repo, STORE-DESCRIPTION, SPEC, Pages HTML, hero/preview/listing copy/assets, private README/checklist documentation sections.
- Code comments and settings strings are implementation surfaces, but exact user-facing wording comes from Design packet. Implementation reports wording actually shipped.
- One change packet per approved decision set. No parallel packets editing same SPEC section without Design merging them first.
- Spec revision number in every packet and completion report. Conflict between packet, SPEC, code, photos, or docs stops work; Design resolves with Christopher if decision ambiguous.
- Historical files get dated superseded banner, not silent rewrite of history. Current claims move to SPEC/DECISIONS.
- Photos are versioned by build and hash. Old preview files remain historical; listing manifest points to exact current set only.

## Immediate cleanup checklist

Do not execute until Christopher approves Gap 12 proposal/cleanup.

### Design docs cleanup

- [ ] Add `DECISIONS.md` with Jan 1 approved decisions and superseded decisions.
- [ ] Rewrite `SPEC.md` truth states: approved target vs downloadable beta vs candidate vs historical.
- [ ] Update provider order/default: Open-Meteo default Free+Pro; MET + DWD; NWS hourly only; OpenWeatherMap BYOK free 3h/One Call; Pirate BYOK.
- [ ] Remove WeatherAPI and Visual Crossing from current provider/store/settings/hero claims.
- [ ] Remove government/external/severe alerts from current claims; keep user-configured alerts only.
- [ ] Remove Provider Consensus from README/index/settings/SPEC/store/previews.
- [ ] Replace missing-field copy with N/A rule and feels-like exception.
- [ ] Add fetch rules: main 15/30/45/60, separate endpoints hourly, internal screen-driven optimization, no user payload/fetch-duration settings.
- [ ] Add AQI/UV provider/scale/region/N/A rules.
- [ ] Add request privacy rule: never email/link/version/identifier; MET/NWS User-Agent `Weather To Go fr970`; BYOK keys/coordinate/IP scope exactly as Christopher approved.
- [ ] Add cap rule: internal 500/provider/day, no user billing warning.
- [ ] Add stale rule: provider latest not stale; stale only overdue app cache.
- [ ] Add Gap 9 canonical condition summary after implementation proof; before proof label approved target.
- [ ] Add Gap 10 removal summary after implementation proof; before proof label approved target.
- [x] Keep Gap 11 labeled approved target until implementation and device proof; research and approval completed Jan 1, 2027.
- [ ] Update settings docs from current build report only; remove Forecast hours/days, consensus, cap setting; add 45-minute refresh if implemented.
- [ ] Update privacy page for all providers, DWD/Bright Sky supplement, Pirate/OWM keys, AQI separate calls, Places coordinates, request headers.
- [ ] Resolve support contact and donation placeholder before public listing.
- [ ] Label payment/KiezelPay draft vs live accurately; do not market unintegrated payment as live.
- [ ] Mark superseded provider spec/audit files historical with banner and pointer to current SPEC/DECISIONS.
- [ ] Update changelog status/version truth; historical entries clearly dated.
- [ ] Replace docs assets with current unique app-page photo set after visual QA.
- [ ] Commit/push docs only after approval; verify live Pages URLs.

### Implementation report needed before docs claim current behavior

- [ ] Exact current version/build and upload status, including Jan 1 upload instruction outcome.
- [ ] Provider selector/default/order and saved-selection migration proof.
- [ ] WeatherAPI/Visual Crossing/government alert/consensus removal proof in code/settings/photos.
- [ ] Open-Meteo Pro/default proof Free/trial/paid/test/Use Pro toggle.
- [ ] MET + DWD merged rain span and OWM free 3h block proof.
- [ ] NWS hourly-only proof, no daily/raw grid/government call.
- [ ] AQI/UV separate hourly endpoint proof and payload/memory.
- [ ] Fetch interval/settings migration proof, separate endpoint hourly proof.
- [ ] N/A missing-field proof across screens.
- [ ] Internal fetch optimization/screen-driven payload proof.
- [ ] User-Agent/header proof simulator/device/network where possible.
- [ ] Cap 500 counting proof including Places and separate endpoints; consensus fetches removed.
- [ ] Gap 9 mapping proof every provider code/day/night/unknown/mismatch.
- [ ] Gap 10 removal proof Tomorrow selected provider only, no consensus requests/setting/storage/photos.
- [ ] Settings count/schema/default/options export for Design docs table.
- [ ] All app-page photos with hashes and simulator/device source.

## Failure handling

- Docs gate fails: Design fixes docs or labels claim unverified/approved-target. No publish/upload approval request.
- Implementation report incomplete: Design returns exact missing evidence list. Work not complete.
- Code behavior differs from packet: Design records discrepancy, asks Christopher if decision change needed, sends correction packet only after approval when behavior decision changes.
- Pages deploy stale: Design checks commit, Pages build status, cache, live URL text; reports live state accurately, does not claim published from push alone.
- Photo stale/duplicate/overlap/outside circle: Design rejects photo set, requests new captures from Implementation, shows Christopher only corrected complete set for upload approval.
- Hourly coordination finds no report/commit: Design records no verified progress; long-work 15-minute update rule still governs Christopher updates.
- Implementation edits docs despite rule: Design flags ownership violation, separates docs change, re-applies only through Design after verification. Christopher decides if exception allowed.

## Acceptance tests for Gap 12 process

Process is working when:

1. Every approved Christopher decision has decision ID, SPEC revision, change packet, affected surfaces list.
2. Every Implementation completion report cites packet ID/spec revision and contains exact behavior/tests/photos/proof.
3. No Implementation commit touches documentation paths.
4. Stale-claim grep passes outside dated historical allowlist.
5. Required-claim grep passes on SPEC, Pages, store draft, settings, providers, alerts, privacy.
6. Live Pages fetched text matches committed docs after deploy.
7. Settings docs match current settings XML/strings/report count/default/options.
8. Hero/preview photo manifest hashes match files shown to Christopher; no duplicate/stale photo text.
9. Store description truth state matches downloadable beta or is labeled draft/candidate.
10. Upload approval request includes all app-page photos, gate result, proof status, unresolved items.

## Recommendation

Approve sole Design ownership plus change packet/manifest gate, implementation completion contract, docs-first DECISIONS/SPEC truth states, automated stale/link/photo verification, Pages deploy verification, and hourly Design coordination only during active implementation windows.

Do not approve Implementation editing docs as a shortcut. Speed comes from exact Implementation reports and Design hourly checks, not shared docs ownership.
