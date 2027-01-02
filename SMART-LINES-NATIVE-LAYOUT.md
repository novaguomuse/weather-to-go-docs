# Smart Lines Native Layout Estimate

Status: design estimate for Christopher, before Implementation. Jan 1, 2027.
Photo: `workspace/user/files/d4318cf2-0f06-4f12-8d3f-658ba7bdf588_24_ss38.jpg`
Mockups: `your_files/owm-weather-970-design/v113-redesign-v4/now-native-smart-sheet.png`
Generator: `make_now_native_smart.py` same folder. Meteocons fill originals
`partly-cloudy-day`, `rain`, `raindrop`, `thermometer`, `wind`, MIT.

## Photo proportions mapped to 454px

Photo is angled, proportions estimated, not pixel proof. Native: icon+temp center
about y92 (20%), Feels Like y158 (35%), field icons y255, values y300,
Now label y375, large empty band y320-360. Moving fields down about 50px frees
y185-265 for two smart lines at y204 and y242, 38px pitch. Mockup fields:
icon centers y306 aligned, values baseline y352, dots y427, no Now label.
Temp 76px, Feels 32px, smart 28px, precip 27px, high/low 24px, wind 18px
(DejaVu proxy, Garmin font differs, device proof owed).

## Chord widths, center 227 r227

| y | chord | safe text width, 12px inset each side |
|---:|---:|---:|
| 158 Feels | 433 | 409 |
| 190 smart top edge | 448 | 424 |
| 204 smart line 1 | 452 | 428 |
| 242 smart line 2 | 453 | 429 |
| 256 smart bottom edge | 450 | 426 |
| 306 field icons | 426 | 402 |
| 352 field values | 379 | 355 |

No card usable about 408-420px vs card inner 360px: gain about 50-60px,
about 3-4 characters at 28px. Generator caps smart line 408px.

## Characters per line, DejaVu regular measured

| Line | Chars | 24px | 26px | 28px | 30px |
|---|---:|---:|---:|---:|---:|
| Feels Like 54° | 14 | 167 | 181 | 195 | 209 |
| Today: rain in 6h, 9pm | 22 | 267 | 289 | 311 | 333 |
| Tomorrow: dry all day | 21 | 258 | 279 | 301 | 322 |
| Tmrw: T-storm in 14h, 8am | 25 | 324 | 351 | 378 | 405 |
| Today: Overcast, rain in 6h, 9pm | 32 | 389 | 421 | 454 | 486 |
| Tomorrow: Thunderstorm in 14h, 8am | 34 | 452 | 490 | 527 | 565 |
| Today: Freezing rain, dry in 2h, 5pm | 36 | 429 | 465 | 501 | 537 |

At 28px, about 25-27 chars fit 408px depending letter mix. At 26px about
27-29, at 24px about 29-32. Full condition sentences still do not fit 28px;
dropping Today condition (Now icon shows it) and abbreviating Tomorrow/T-storm
only in worst case fits. Typical lines fit 28px with 80px spare, could run
30-32px typical, sized by longer line, shrink 32 to 28 to 26 worst.

## Versus shorten options A-D

| Option | Native no-card verdict |
|---|---|
| A label/value two rows | No longer needed. Taller card cost avoided, single row per day at 28px |
| B TDY/TMRW abbrev | Partially adopted: full Today/Tomorrow typical, Tmrw only when measured overflow |
| C event icon + time | Unnecessary, loses condition word, space now sufficient |
| D two-column | Unnecessary, smallest font, gold label inline scans as well |

Recommendation: native no-card, gold bold `Today:`/`Tomorrow:` label, white
value, drop duplicate Today condition, event abbrev T-storm/Frz rain and
Tmrw only on measured overflow, shrink font before abbrev, never truncate
clock/event. Grammar kept: `rain in 6h, 9pm`, `dry in 2h, 5pm`.
Tomorrow dominant condition omitted when event stated; add only if fits
measured, e.g. dry lines `Tomorrow: Clear, dry all day` 28 chars about
400px at 28px, borderline, shrink or drop Clear.

Caveats: precip percent on light gradient bottom needs dark blue `#0B3A5C`
typical, light `#7FD4FF` on dark rain mood. Wind value `SE 12 mph` 18px is
smallest text, unit lengths km/h, knots, Beaufort need measured fit.
All mockup boxes asserted inside circle, pairwise no overlap, visually checked.

Colors: broken clouds `#4A7498` to `#84ACC8`, rain `#1C3A5C` to `#3E668A`,
label gold `#FFD54F`, white `#FFFFFF`, precip dark `#0B3A5C`, precip light
`#7FD4FF`.
