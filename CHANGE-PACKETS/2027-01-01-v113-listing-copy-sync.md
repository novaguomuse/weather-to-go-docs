# Change packet: 1.0.13 listing copy sync

Date: Jan 1, 2027. Owner: Design. Decision: D-20270101-LISTING-COPY-SYNC.

Christopher flagged that app-page Description and What's New were not synced to Design docs, and each is max 4000 characters.

## Truth state

- 1.0.13 uploaded to existing personal beta, Pending, propagation pending; Additional Information still shows 1.0.12 at last check.
- Commit d721d53, tests 58/58 reported by Implementation.
- Forerunner 970 device proof owed. Internal caveat only, not store copy.
- Submitted app-page text UNVERIFIED: live listing text fetch Jan 1, 2027 returned HTTP 404 for the private beta listing https://apps.garmin.com/apps/cd39a173-1626-4fd4-a0a1-fdfc77cf0fd9, so exact submitted text could not be read back.

## Canonical copy

- `STORE-DESCRIPTION.md` holds paste-exact Description and What's New blocks between extraction markers.
- Description 1594 / 4000 characters; What's New 629 / 4000 characters; spaces and newlines included, no trailing newline.
- Copy reflects current providers (Open-Meteo default Free and Pro; MET Norway + DWD rain %; NWS US hourly-only; OpenWeatherMap BYOK; Pirate Weather BYOK), Free/Pro split, touch drag, larger glance text with blue precip percent, black-transition fix, and precomputed screens, with no stale removed-provider/feature copy.
- `tools/verify_docs.py` extracts both blocks, enforces <=4000 characters each, rejects stale terms inside the blocks, and requires current provider/feature terms.
- `LISTING-ASSETS.md` updated with the 1.0.13 hero/cover/preview set and SHA-256 hashes.

## Next upload contract

Paste canonical blocks exactly, show complete unique app-page photos, Christopher approves upload, then Design reads back the live listing Description and What's New and diffs them against the canonical blocks before claiming sync.
