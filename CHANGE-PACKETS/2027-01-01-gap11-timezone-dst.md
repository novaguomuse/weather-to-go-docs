# Change packet: Gap 11 timezone and DST

Status: approved target Jan 1, 2027. Christopher approved Gap 11 and instruction was sent to Implementation. Implementation and device proof owed; not live.
Decision ID: D-20270101-GAP11.
Spec source: `DECISIONS.md`, `SPEC.md`, `TIMEZONE-DST-GAP11.md`.
Design owner: Design Agent only for documentation/GitHub Pages.
Implementation owner: code/tests/proof/photos only; never documentation.

## Approved behavior

- Store weather instants as Unix epoch seconds UTC.
- Forecast-location timezone controls Hourly labels, Daily grouping, Today, Tomorrow, dayparts, Places, and sunrise/sunset labels.
- Use Garmin coordinate-based LocalMoment conversion for forecast location; store provider IANA timezone name separately when supplied.
- Watch timezone only as verified current-location fallback; otherwise missing calendar conversion/grouping is N/A.
- DST 23-hour and 25-hour days handled; repeated fall-back hour preserved; skipped spring-forward hour not fabricated.
- Date-line Today/Tomorrow use forecast location.
- Cache and derived data invalidate on provider, coordinate, source-kind, Place, manual override, or timezone-identity change.
- Alert lead times, cache age, stale checks, and sunrise/sunset mood windows use epoch arithmetic.
- Missing sunrise, sunset, timezone conversion, or calendar grouping shows N/A.

## Affected surfaces checklist

- [x] DECISIONS.md
- [x] SPEC.md
- [x] README.md
- [x] index.html
- [x] how-to-use.html
- [x] providers.html
- [x] settings.html
- [x] alerts.html
- [x] privacy.html
- [x] support.html
- [x] changelog.html
- [x] TIMEZONE-DST-GAP11.md status
- [x] Prior Jan 1 change packet Gap 11 entry
- [ ] Implementation completion report with exact behavior/commit/version/tests/settings/photos
- [ ] Simulator DST, travel, Places, manual-coordinate, and date-line proof
- [ ] Forerunner 970 device proof
- [ ] Regenerated unique app-page photo set shown to Christopher before upload approval

## Implementation completion contract

Report packet ID, version, commit, files changed, exact timezone behavior by screen/provider/location source, settings/migration, cache identity/invalidation, tests, simulator/device proof, memory headroom, screenshot paths/hashes/source, known differences, upload status, and explicit statement no documentation files edited by Implementation.

## Verification gate

Run `python3 tools/verify_docs.py`, commit/push public docs, and verify live GitHub Pages after deploy. Approved target must not be described as live until Implementation proof is reported and Design verifies it.
