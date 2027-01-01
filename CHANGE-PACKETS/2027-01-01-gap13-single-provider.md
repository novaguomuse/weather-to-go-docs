# Change packet: Gap 13 single selected provider requests

Status: approved target Jan 1, 2027. Christopher approved Gap 13 and instruction was sent to Implementation. Implementation, permutation host tests, and device proof owed; not live.
Decision ID: D-20270101-GAP13.
Spec source: `DECISIONS.md`, `SPEC.md`, `SINGLE-PROVIDER-GAP13.md`.
Design owner: Design Agent only for documentation/GitHub Pages.
Implementation owner: code/tests/proof/photos only; never documentation.

## Approved behavior

- Exactly one selected provider is requested across every screen, background refresh, Places, user alerts, AQI/UV separate endpoint, retry, pagination, cache refresh, settings change, and provider switch.
- MET Norway + DWD rain % through Bright Sky is the sole paired exception. DWD supplements rain percent missing from MET only when that pair is selected. Every other selection means zero MET and zero DWD/Bright Sky requests.
- No consensus, comparison, fallback, substitute, prefetch, health-check, key-test, Places-specific, alert-specific, AQI-substitute, or background-specific provider.
- Blank, invalid, expired, capped, rate-limited, unsupported-region, or failing selected provider: clear error/N/A or explicitly stale same-provider/same-location cache only; zero substitute requests; saved selection preserved.
- Provider switch increments fetch generation. No old-provider request after switch. Old callbacks cannot store data or queue Places/AQI/alert/What Changed work.
- Cache and derived data carry provider and location identity. Mismatched cache is invalidated or quarantined before display/comparison. What Changed compares same provider and same location only.
- Legacy/removed provider values never request the legacy host and never silently request a default.

## Affected surfaces checklist

- [x] DECISIONS.md
- [x] SPEC.md
- [x] README.md
- [x] index.html
- [x] providers.html
- [x] settings.html
- [x] alerts.html
- [x] privacy.html
- [x] support.html
- [x] changelog.html
- [x] SINGLE-PROVIDER-GAP13.md status
- [x] tools/verify_docs.py Gap 13 required terms
- [ ] Implementation completion report with exact behavior/commit/version/tests/settings/photos
- [ ] Permutation host-assertion tests every selected provider/screen/tier/trigger/Places/alerts/AQI/failure/cache/background/ordered switch pair
- [ ] Simulator proof
- [ ] Forerunner 970 device host-log proof
- [ ] Regenerated unique app-page photo set shown to Christopher before upload approval

## Implementation completion contract

Report packet ID, version, commit, files changed, exact requested-host behavior by selected provider/screen/trigger, blank/invalid/failure behavior, switch generation behavior, cache identity/invalidation, tests, simulator/device proof, memory headroom, screenshot paths/hashes/source, known differences, upload status, and explicit statement no documentation files edited by Implementation.

## Verification gate

Run `python3 tools/verify_docs.py`, commit/push public docs, and verify live GitHub Pages after deploy. Approved target must not be described as live until Implementation proof is reported and Design verifies it.
