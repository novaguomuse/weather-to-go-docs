# Weather icon sets research, Jan 1, 2027

Christopher feedback: hand-drawn icons look Paint/toddler, cloud UFO, no moon for clear evening. Research professional free commercial sets. No Implementation sent.

## Sheets, visually verified

- Dark: `~/workspace/your_files/owm-weather-970-design/icon-sets/sheet-dark.png`
- Light: `~/workspace/your_files/owm-weather-970-design/icon-sets/sheet-light.png`
- 28 rows: 25 canonical conditions, Clear/Mostly clear/Partly cloudy split day+night. Icons trimmed, shown 72px plus 36px inset, watch sizes on 454x454.
- Moon verified: Meteocons clear-night blue crescent, mostly/partly night moon behind cloud. MET/Yr grey crescent day/night/polartwilight variants. Erik Flowers night-clear crescent outline, night partly cloud+moon.
- Light-background failure verified: Meteocons fill white clouds wash out on light sheet, same risk Snow mood. MET grey clouds readable dark+light. Erik mono recolored white/navy readable both.

## Candidates, official license verified live Jan 1, 2027

| Set | License, official source | Commercial / modify / redistribute / embed | Attribution | Formats |
|---|---|---|---|---|
| Meteocons, Bas Milius | MIT, repo LICENSE `Copyright (c) 2020-present Bas Milius`, https://github.com/basmilius/meteocons ; npm `@meteocons/svg-static` 0.1.0 downloaded, 519 fill SVGs, styles fill/flat/line/monochrome | Yes all, sell app | Keep copyright+license notice in copies/source/docs; no visible credit required by MIT text | Static SVG, animated SVG, Lottie; rasterize PNG |
| MET/Yr weathericons | MIT, repo LICENSE `Copyright (c) 2015-2017 Yr`, README says icons copyright Yr MIT, https://github.com/metno/weathericons | Yes all | Keep notice | SVG, PNG, PDF; 83 files, legend.csv 41 symbols |
| Erik Flowers Weather Icons | Icons SIL OFL 1.1, code MIT, docs CC BY 3.0, repo README https://github.com/erikflowers/weather-icons ; OFL text https://spdx.org/licenses/OFL-1.1.html | Commercial yes, embed/bundle/sell with software, modify; not sell font/icons alone; derivatives stay OFL; reserved-name rule | Copyright+license in each redistributed copy | Icon font, 219 SVG glyphs, CSS; monochrome, recolor |
| OpenWeatherMap icons | Official conditions page lists 9 icon families day/night, https://m.openweathermap.org/api/weather-conditions?collection=reference . No icon-specific free commercial/redistribution license found on official pages checked; API/data terms do not clearly grant embedding/redistributing icon artwork in a paid app for all providers | Unverified, do not use | Unverified | PNG day/night |
| Flaticon free | Official support: free user attribution app credits page AND app store description; app interface use allowed if no redistribution of icons; no sublicense/resell/rent/editable files, https://support.flaticon.com/s/article/Apps-and-games-FI?language=en_US and https://support.flaticon.com/s/article/Attribution-How-when-and-where-FI?language=en_US | Commercial yes with attribution, modify yes, redistribute standalone no | Mandatory free tier, per author | PNG/SVG per icon, account/download friction |
| Iconify | Framework/per-set licenses differ; Meteocons set page MIT no attribution commercial allowed, https://icon-sets.iconify.design/meteocons . Iconify is distribution channel, not license grant | Per set only | Per set | SVG/JSON |

## Coverage 25 canonical + night

| Set | Coverage | Gaps/proxies in sheet |
|---|---|---|
| Meteocons fill | Best. Clear/mostly/partly day+night moon, cloudy, overcast, fog, mist, haze, smoke, wind, drizzle, rain, showers via partly-cloudy-day-rain, sleet, snow, snow showers, hail, thunderstorms-rain/hail, raindrops, tornado, not-available | No freezing drizzle/freezing rain distinct, proxy overcast-sleet/sleet. Squall proxy wind-alert. Mist is lines only, weak. N/A dark text low contrast dark bg, recolor |
| MET/Yr | Clear/fair/partly day+night+polartwilight, cloudy, fog, rain/sleet/snow showers+thunder intensity variants, professional grey cloud | No mostly-cloudy vs overcast distinction, mist/haze/hazy/windy/hail/tornado/squall/N/A. Fog reused. Hail proxy heavysleet |
| Erik Flowers | Broad day/night, fog/haze/smoke/wind/hail/tornado/N/A, moon phases | Monochrome line only, no native color sun/cloud/rain. Freezing drizzle/rain proxy rain-mix. Squall proxy gale-warning flag. Mostly clear/partly night distinction weak |

## Connect IQ raster/memory, derived estimate

Connect IQ cannot use SVG directly in normal bitmap resources, rasterize PNG at build time. Raw RGBA estimate, arithmetic shown, actual compressed resource/device memory unverified until simulator/device build:

| Icon size | Raw/icon | 28 icons raw |
|---|---:|---:|
| 36x36 | 5,184 B | 145,152 B |
| 48x48 | 9,216 B | 258,048 B |
| 64x64 | 16,384 B | 458,752 B |
| 72x72 | 20,736 B | 580,608 B |
| 96x96 | 36,864 B | 1,032,192 B |

Plan: one master size per use, 72px Now/Today/Tomorrow, 40px Hourly/Daily, reuse same bitmap scaled only if simulator proves quality/memory. Palette-quantize PNG, trim transparent padding consistently, keep common canvas/baseline so icons do not jump. Precompute bitmap handles at rest, zero decode during drag.

## Recommendation

1. **Meteocons fill, MIT.** Most modern/native-like color, complete moon night variants, tornado/hail/smoke/N/A, modification allowed. Required fix before approval: recolor cloud from white to blue-grey with subtle darker edge, or use flat/monochrome tinted variant on Snow/light moods, then re-sheet dark/light/snow. Recolor mist/N/A, freezing variants differentiate with ice-blue accent.
2. MET/Yr if Christopher prefers grey professional Yr look and accepts many proxies/gaps. Readable both backgrounds, weakest coverage.
3. Erik Flowers only if monochrome line style wanted. License OFL more conditions than MIT, no color.

Do not use OpenWeatherMap artwork or Flaticon free: license/attribution risk and friction versus MIT sets.

Attribution plan if Meteocons: keep MIT notice in repo THIRD_PARTY_NOTICES and docs credits, `Weather icons: Meteocons by Bas Milius, MIT`. No on-watch credit required by MIT text.

## Approved Jan 1, 2027: Meteocons + light/Snow recolor sheet

Christopher approved Meteocons. Sheet: `~/workspace/your_files/owm-weather-970-design/icon-sets/sheet-light-recolor.png` (28 rows, dark original / light original / light recolored / Snow #E2F2FC recolored, 88px + 40px inset), rendered from original `@meteocons/svg-static@0.1.0` fill SVGs. Individual recolored PNGs: `icon-sets/recolor-light-72px/`, `icon-sets/recolor-light-40px/`. Awaiting sheet review, not sent Implementation.

Exact recolor mapping, light/Snow variant only, dark unchanged:
- Cloud gradient top `#F3F7FE` -> `#8FB0CC` (blue-grey)
- Cloud gradient bottom / stroke edge `#E6EFFC` -> `#3D5A78` (darker edge)
- Secondary greys `#D6DFE9` -> `#6E8FAD`, `#E2E8F0` -> `#7E9DB8`, `#B0BCCD`/`#94A3B8` -> `#54708C` (mist/wind/tornado lines)
- `#FFFFFF` -> `#8FB0CC`
- Sun, moon, rain blue, thunder, precip drops unchanged.

Contrast (WCAG ratio, computed): original cloud `#F3F7FE` on light `#F2F6FA` 1.01, on Snow `#E2F2FC` 1.07 (invisible, verified sheet). Recolored top `#8FB0CC` 2.09 / 1.98, darker edge `#3D5A78` 6.60 / 6.25. Visually verified: recolored clouds, mist, wind readable light + Snow at 88px and 40px; moon clear/mostly/partly night intact.

Known gaps on sheet: N/A dark text invisible on dark bg (needs dark-variant recolor to `#F3F7FE`, exception to dark-unchanged, decision at review); Freezing rain and Sleet share `sleet.svg`, Freezing drizzle proxy `overcast-sleet.svg`, Squall proxy `wind-alert.svg` (no distinct Meteocons icons).

License notice to ship in repo THIRD_PARTY_NOTICES + docs credits: `Weather icons: Meteocons by Bas Milius, MIT License. Copyright (c) 2020-present Bas Milius.` plus full MIT permission text. No on-watch credit required.

Raster plan: build-time PNG from SVG, 72px Now/Today/Tomorrow, 40px Hourly/Daily, both dark-original and light-recolor variants (56 files/size set). Raw RGBA estimate: 72px 20,736 B/icon, 28 icons 580,608 B/variant; 40px 6,400 B/icon, 179,200 B/variant. Compressed/device memory unverified until simulator/device build. Common canvas/baseline, precompute handles at rest, zero decode during drag.

## Real-background sheet, Jan 1, 2027 (no white background)

Christopher: show icons on real background colors only; no white background column. Sheets: `icon-sets/sheet-real-backgrounds.png` (recommended variant, 72px + 40px inset) and `icon-sets/sheet-real-backgrounds-compare.png` (original left / recolor right per cell). 28 rows day/night moon. Mood gradients exact from code `Views.mc sceneColors`: Free black #000000; Clear day #0077D8 to #40CCFF; Broken clouds #4A7498 to #84ACC8; Overcast/fog #5C6C7A to #96A4B0; Rain #1C3A5C to #3E668A; Thunderstorm #1C1E3A to #4A4268; Snow light #A8CDE6 to #E2F2FC; Clear night #081434 to #1C3A68; Sunset #5C3E80 to #FF8A5C.

Recommendation per mood, visually verified both sheets: ORIGINAL Meteocons on Free black, Clear day, Broken clouds, Overcast/fog, Rain, Thunderstorm, Clear night, Sunset. RECOLORED only on Snow light. Recolor on mid moods (Clear/Broken/Overcast/Sunset) makes clouds dark grey, stormy, blends into blue/grey background; original white cloud silhouette stays readable. Snow original cloud contrast 1.56/1.28/1.07 top/mid/bottom (invisible), recolored edge #3D5A78 4.28/5.22/6.25 (readable).

Original cloud #F3F7FE contrast top/mid/bottom: Free 19.55; Clear day 4.22/2.63/1.73; Broken 4.61/3.16/2.24; Overcast 5.04/3.39/2.37; Rain 10.8/7.8/5.63; Thunderstorm 15.08/11.62/8.61; Clear night 16.85/13.71/10.54; Sunset 7.96/4.03/2.16. Weakest original spots: Clear day bottom, Sunset bottom, Broken/Overcast bottom; still readable on sheet at 72px and 40px due cloud edge/shadow. Device proof owed at actual icon positions.

Exceptions: N/A dark text invisible on Free/Rain/Thunderstorm/Clear night; use light N/A #F3F7FE on those four, dark N/A elsewhere. Mist/Wind/Tornado lines pale on Snow recolor at 40px, readable 72px; Precipitation blue drops lower contrast on Clear day, visible. Moon pale on Snow, readable.

Implementation rule: two icon variants only, original + Snow recolor, selected by mood (Snow light = recolor, all other moods + Free = original), plus light N/A exception. Custom hex backgrounds: choose variant by background luminance, Snow-like light = recolor, else original; threshold/device proof owed. Not sent Implementation, awaiting Christopher sheet review.
