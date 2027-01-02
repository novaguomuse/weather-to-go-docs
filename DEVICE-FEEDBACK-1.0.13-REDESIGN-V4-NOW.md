# Weather To Go Now v4, Free and Pro A/C-3

Status: Christopher review. Not sent Implementation.
Assets: `~/workspace/your_files/owm-weather-970-design/v113-redesign-v4/`
Sheet: `now-free-pro-v4-sheet.png`; individual `now-free-v4.png`, `now-ac3-v4.png` 454x454. Generator `make_now_v4.py` asserts measured boxes inside circle and pairwise no overlap.

## Pro A/C-3

- Removed `Overcast · feels 49°` line.
- Smart card directly under header, larger 28px lines using freed space, wrapped for readability:
  - `Today: Overcast, dry in 6h`
  - `Tomorrow: Rain in 14h, 8am`
  - No precip percent in smart lines.
- Meteocons overcast icon box x80..204 y66..146, center y106; temp `51°` box x214..369 y72..134, center y103. Icon/temp center aligned within 3px.
- Metrics icon centers y342. Values common baseline y392: precip `0%` x106..150, high/low `53°/49°` x179..274, wind `SE 6 mph` x277..367. All measured boxes inside circle, no overlap.
- Background broken clouds `#4A7498` to `#84ACC8`; card `#FFFFFF`; navy `#0B3A5C`; droplet `#7FD4FF`; thermometer `#FF8A5C`; white `#FFFFFF`.

## Free

- Black background `#000000` always.
- One summary line only: `Overcast · feels 49°` 30px, box x61..393 y192..215. No Today/Tomorrow smart lines.
- Same aligned Meteocons icon/temp header and metric row, icon centers y300, values common baseline y360, all inside circle, no overlap.

## Verification

Visually inspected sheet. No text overlap, no text/icon outside circle, precip/high-low/wind aligned, condition icon aligned with temp. Mockups design targets, not simulator/device proof. Production Meteocons original SVG raster, MIT notice, light/Snow recolor per icon research.

## Rain all day / dry all day variants

Sheet `now-rain-dry-all-day-sheet.png` (Pro rain, Pro dry, Free rain, Free dry), generator `make_now_rain_dry.py`, asserts inside-circle + no overlap.
- Pro rain: Rain mood `#1C3A5C` to `#3E668A`, Meteocons `rain` icon, smart `Today: Rain all day` / `Tomorrow: Rain all day`, no percent in smart lines.
- Pro dry: Clear day `#0077D8` to `#40CCFF`, Meteocons `clear-day`, smart `Today: Clear, dry all day` / `Tomorrow: Clear, dry all day` (auto-fit smaller than rain lines to fit card).
- Free: black, one line `Rain · feels 48°` / `Clear · feels 63°`, no smart lines.
- Metric icons now Meteocons fill originals, verified in `@meteocons/svg-static@0.1.0` package: `fill/raindrop.svg` (single teardrop), `fill/thermometer.svg`, `fill/wind.svg`. Also exist `raindrops`, `raindrop-measure`, `thermometer-fahrenheit/celsius/glass/mercury`, `wind-alert`, `wind-direction-*`, `wind-beaufort-0..12`. License MIT, Copyright (c) 2020-present Bas Milius, keep notice. Strip `meteocons-metric-icons.png`.
- Wind icon stroke `#E2E8F0` readable on rain/clear/black in sheet; Snow/light mood contrast unverified, device proof owed.
