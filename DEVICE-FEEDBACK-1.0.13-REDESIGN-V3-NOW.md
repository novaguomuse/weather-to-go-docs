# Weather To Go Now redesign v3, A/C hybrid

Status: Christopher review only. Not approved, not sent Implementation.
Assets: `~/workspace/your_files/owm-weather-970-design/v113-redesign-v3/`
Sheet: `now-v3-options-sheet.png`; individual `now-v3-a.png`, `now-v3-b.png`, `now-v3-c.png` 454x454.

## Christopher direction applied

- A and C base. Wind gust-lines icon, no arrow. Teardrop rain chance, no cloud-rain, no circle.
- High/low thermometer plus fraction `53°` over divider over `49°`.
- Most important fields dominant: Today condition plus dry/rain in X hours, like Segment34 Line 2; Tomorrow condition/transition plus rain/dry in X hours.
- Example smart lines: `Today  Overcast dry 6h`, `Tomorrow  Rain 14h · 38%`. Wording compresses "dry for next 6 hours" / "rain in 14 hours"; confirm exact grammar with Christopher.
- Removed redundant Dry ahead, provider footer text. Dots only.
- Condition icon: Meteocons overcast cropped from verified icon sheet, dark background keyed out. Production must use original Meteocons SVG rasterized, MIT notice retained, light/Snow cloud recolor still required.

## Variants

| Variant | Layout | Tradeoff |
|---|---|---|
| A/C-1 card, recommended | Metrics row, then large white smart card bottom | Smart lines dominant, familiar A card, C contrast inside card |
| A/C-2 pills | Metrics row, two dark smart pills gold day labels | C identity strongest, slightly busier |
| A/C-3 smart-first | White smart card directly under condition, metrics bottom | Smart lines highest priority, metrics feel secondary |

## Smart-line rules to confirm

- Today: dominant remaining-day condition plus next precip transition: `Overcast dry 6h`, `Rain starts 3h`, `Dry in 2h`.
- Tomorrow: dominant condition or first transition plus timing/percent: `Rain 14h · 38%`, `Clear dry all day`, `Snow in 20h · 64%`.
- Never duplicate Now condition/pill. Missing transition data: condition plus `N/A`, never fake dry.
- Percent only when it adds decision value, blue in production if precip percent; mockup navy/white for card contrast, decide blue segment.

## Colors

Background broken clouds `#4A7498` to `#84ACC8`; white card `#FFFFFF`; navy text/pill `#0B3A5C`; gold day label `#FFD54F`; droplet/precip `#7FD4FF`; thermometer `#FF8A5C`; white `#FFFFFF`.

## Verification

Visually inspected sheet, fixed smart-line overlap by shortening text/reducing size. Final: no text overlap, no text outside circle, wind gust icon and teardrop clear at sheet size. Mockups design targets, not simulator/device proof.
