# Change packet: Jan 1, 2027 decisions and Gap 12 docs sync

Status: approved target. Implementation proof owed. Gap 11 was pending when this packet was created; it was approved Jan 1, 2027 in `2027-01-01-gap11-timezone-dst.md`, with implementation/device proof owed and not live.
Spec source: `DECISIONS.md`, `SPEC.md`.
Design owner: Design Agent only for documentation/GitHub Pages.
Implementation owner: code/tests/proof/photos only; never documentation.

## Decision IDs

D-20270101-PROVIDERS, D-20270101-REMOVED, D-20270101-PRECIP, D-20270101-AIR, D-20270101-FETCH, D-20270101-NA, D-20270101-PRIVACY, D-20270101-STALE-CAP, D-20270101-GAP9, D-20270101-GAP10, D-20270101-GAP12.

## Affected surfaces checklist

- [x] DECISIONS.md
- [x] SPEC.md
- [x] README.md
- [x] index.html / hero copy
- [x] providers.html
- [x] settings.html
- [x] alerts.html
- [x] how-to-use.html
- [x] privacy.html
- [x] support.html
- [x] changelog.html
- [x] STORE-DESCRIPTION.md draft truth state
- [x] LISTING-ASSETS.md stale photo manifest
- [x] Superseded research banners
- [x] Private README current-state header
- [ ] Implementation completion report with exact behavior/commit/version/tests/settings/photos
- [ ] Regenerated unique app-page photo set, visually verified, shown to Christopher before upload approval
- [ ] Garmin listing copy/photos updated only after Christopher approval
- [x] Gap 11 decision packet after research and approval: `2027-01-01-gap11-timezone-dst.md`

## Implementation completion contract

Report packet ID, version, commit, files changed, exact behavior by screen/provider, settings added/removed/defaults/migration/count/schema, request endpoints/headers/cap/cache/payload, tests, simulator/device proof, screenshot paths/hashes/source, known differences, upload status, and explicit statement no documentation files edited by Implementation.

## Verification gate

Run `python3 tools/verify_docs.py`. Gate checks stale current claims outside historical allowlist, required claims, local links, referenced assets, and stale photo references. Visual photo inspection still required.
