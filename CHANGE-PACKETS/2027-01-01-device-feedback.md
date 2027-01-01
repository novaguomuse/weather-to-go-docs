# Change packet: device feedback plan

Status: approved target Jan 1, 2027 11:27 PST. Christopher approved the device-feedback plan, including simulator and test coverage so Implementation can verify itself. Implementation, simulator gate, complete unique app-page photos, Christopher upload approval, and Forerunner 970 device proof owed; not live.
Decision ID: D-20270101-DEVICE-FEEDBACK.
Spec source: `DECISIONS.md`, `SPEC.md`, `DEVICE-FEEDBACK-2027-01-01.md`.
Design owner: Design Agent only for documentation/GitHub Pages.
Implementation owner: code/tests/proof/photos only; never documentation.

## Approved behavior

1. Icon: transparent RGBA on-device launcher/glance glyph; store icon remains separate solid-background asset. Asset test proves RGBA, transparent corners/background, glyph bounding box inside canvas, no opaque black rectangle.
2. Glance: system icon is sole glance icon; duplicate in-content glance icon removed; glance text uses full content width. Any remaining glance bitmap has correct glance scope. Icon failure is non-fatal. Empty/error cache shows labeled loading/open-app/error state, never blank or icon only. Preserve last-good stale cache until replacement succeeds, labeled stale. Providers that cannot background-fetch show explicit open-app refresh state; no silent provider switch.
3. Performance/request gates: navigation, glance render, drag, and render make 0 HTTP requests. Automatic main attempt at most once per configured refresh interval from last attempt, shared foreground/background. Separate endpoints at most hourly. Cosmetic settings changes make 0 HTTP requests. Fetch-affecting settings changes make at most one coalesced chain. ENTER makes one manual chain. Alert wake does not consume or starve a due fetch. Exactly one selected provider requested; MET+DWD sole paired exception; cap 500/provider/day. DOWN/UP frame p95 <=100 ms on Forerunner 970 device. Drag CONTINUE frame p95 <=33 ms, max <=50 ms; final STOP <=100 ms. Gradient <=454 fill rects at 454 px height; solid/black exactly 1 rect. At most one storage snapshot, page-list/config computation, and timezone setup per frame; <=30 text measurements; no full 168-entry scan for visible table; no parse work in render path.
4. Hourly/Daily freshness: split current/Hourly/Daily/Air timestamps plus last attempt/trigger/error. Footer age is dataset-specific. Hourly anchors first column to first entry still valid at now; Daily anchors current local day; scroll resets on data-version change. Background refresh includes Hourly/Daily when due under separate-endpoint hourly gate. Foreground open fetches due datasets even when current data is fresh. Stale footer surfaces error code/detail.
5. Drag: Hourly and Daily horizontal drag works on device. Axis lock after 10 px, smoothed velocity, momentum projection clamp <=2 columns, STOP coordinates final, swipe suppression keyed to drag session, cached list metrics, coalesced CONTINUE renders, final STOP always renders exact snapped state. Diagonal and vertical gestures must not misfire.
6. Air: larger native-like arcs/text target radius 208, pen 18 selected / 12 unselected, span 84 degrees, marker r9, larger measured text boxes inside circle with pairwise no overlap. AQI scale always labeled. Missing AQI/dew/UV/humidity N/A with no fake descriptor, selected arc, or marker. Present UV does not silently truncate decimal precision. Free solid black; Pro dynamic/custom background with contrast verified every mood/preset. Footer/dots retained subject to measured glyph proof.
7. Transitions: native slide/ViewLoop is target after render budget is met. Custom offset animation is fallback only with cached/solid background during transition and device frame proof. Glance launch transition is system-owned; no custom glance transition promised.
8. No upload until simulator gate, complete unique app-page photo set accurate to simulator/watch, Christopher approval, then device proof after install.

## Simulator and test coverage required

Implementation must verify itself with simulator and automated tests before reporting complete. Simulator timing is reported separately and is never claimed as device proof.

- Assets: icon RGBA dimensions, transparent corners/background, glyph bounding box; store asset unchanged unless separately approved.
- Glance: real fr970 simulator glance list, not seed foreground screenshot; seeded valid cache, empty cache, error cache, icon-failure build, provider matrix, upgrade cache, background wake; no duplicate icon, no blank/icon-only state, no overlap/clipping.
- Render counts/timing: gradient rect count, solid/black rect count, storage/page-list/timezone/text-measurement counts; simulator 100 DOWN frames in Pro dynamic with 168 Hourly entries; synthetic drag CONTINUE timing; memory headroom foreground/glance/background before/after.
- Fetch triggers/hosts: navigation/glance/drag/render zero HTTP; cosmetic settings zero HTTP; fetch-affecting settings one coalesced chain; failure attempt throttle/backoff; fresh current plus stale Hourly; background due Hourly/Daily; alert plus due fetch; in-flight coalescing; single-selected-provider host assertions with MET+DWD sole pair; cap 500/provider/day.
- Anchor/footer: 11AM anchor regression with Hourly starting in the past, data-version scroll reset, dataset-specific footer age/error, background Hourly update.
- Drag sequences: axis lock diagonal, slow STOP, fast flick clamp, late swipe no double-move, STOP final coordinate, Hourly/Daily both directions, vertical page gesture separation.
- Air: AQI scales/long words, dew/UV/humidity N/A, UV decimal, Free black, Pro dynamic, All black, snow/light, custom dark/light, measured glyph boxes inside circle and pairwise no overlap, arc/marker extremes clear text/footer/dots.
- Transitions: DOWN/UP, swipe up/down, Hourly/Daily horizontal drag conflict, dots/footer/page order, Unlock/Alerts order, memory headroom, simulator latency, then device latency/video.
- Regression: Free/Pro/trial/paid, provider matrix, settings save/reopen, screen order/exclusions, no government/external alerts, no Provider Consensus, removed providers absent from Weather To Go, complete unique app-page photo set shown to Christopher before upload approval.

## Device proof required

- Glance list photo: transparent icon, weather data visible, no duplicate icon.
- Open widget from glance; DOWN/UP through all pages Free and Pro; no visible lag/jump delay.
- Hourly at current time anchored correctly; footer dataset age/error correct.
- Hourly and Daily drag sideways both directions; diagonal and vertical gestures do not misfire.
- Air photo beside native Air; arcs/text size, no overlap/outside circle.
- Transition video DOWN/UP/swipe compared with native good video.
- Settings cosmetic change request count unchanged; provider/key change one chain; background wake updates due datasets.
- All app-page photos shown to Christopher before upload approval, accurate simulator/watch, unique Hero/Cover/Preview 01 Free/02 Pro/03 Moods.

## Affected surfaces checklist

- [x] DECISIONS.md
- [x] SPEC.md
- [x] README.md
- [x] index.html
- [x] settings.html
- [x] privacy.html
- [x] support.html
- [x] changelog.html
- [x] DEVICE-FEEDBACK-2027-01-01.md status
- [x] tools/verify_docs.py device-feedback required terms
- [ ] Implementation completion report with exact behavior/commit/version/tests/settings/photos
- [ ] Simulator gate and automated test coverage above
- [ ] Forerunner 970 device proof above
- [ ] Regenerated unique app-page photo set shown to Christopher before upload approval

## Implementation completion contract

Report packet ID, version, commit, files changed, exact behavior for numbered issues 1-7, request-trigger counts and requested hosts, frame timing simulator and device separately, memory headroom, tests with pass/fail counts, simulator screenshots, device photos/video, screenshot paths/hashes/source, known differences, upload status, and explicit statement no documentation files edited by Implementation.

## Verification gate

Run `python3 tools/verify_docs.py`, commit/push public docs, and verify live GitHub Pages after deploy. Approved target must not be described as live until Implementation proof is reported and Design verifies it.
