# Now vs Today/Tomorrow consistency audit

Approved Now Smart A no-card compared with approved Today/Tomorrow A across Free black, Clear day, Broken clouds, Overcast, Rain, Thunderstorm, Snow, Clear night, Sunset. Harmonized mockups in `~/workspace/your_files/owm-weather-970-design/v113-consistency/`, generator `make_consistency.py`, measured boxes inside circle, pairwise no overlap asserted. DejaVu proxy; Garmin font device proof owed.

Note: Free black Today/Tomorrow shown for All-black preset consistency; Free tier has Now only, Today/Tomorrow are Pro.

## Inconsistencies found in approved pages

| Area | Now Smart A | Today/Tomorrow A | Fix in mockups |
|---|---|---|---|
| Icons | Meteocons condition + raindrop/thermometer/wind | Hand-drawn sun/cloud | Meteocons row icons 56x44 max, Snow recolored |
| Labels | 19px bold uppercase gold `#FFD54F`, Snow amber `#8D5A00` | Driest 25px gold sentence case, row times 20px gold | DRIEST / DRIEST + CALMEST 19px uppercase, same gold/amber |
| Values | Smart 28px bold white/navy | Big time 58px, temp/precip 24px | Keep hierarchy: hero 72 Now / 58 day, values 28 / 24 |
| Title | No page title, condition icon+temp hero | Today/Tomorrow 32px | Keep, title is page identity; same white/navy |
| Precip color | Adaptive: navy `#0B3A5C` light bottoms, light `#7FD4FF` dark/Free | Always light `#7FD4FF`, weak Clear/Snow/Sunset | Same adaptive rule all pages |
| Divider | x64-390, white alpha 90 / navy alpha 90 Snow | None | Add same divider under day hero y172; Now y220 |
| Footer/dots | Dots only y420-426 | Provider text y414 + dots y436-442 | Dots only y420-426 all pages; provider footer setting, if on, same position all pages |
| Left margin | x64 labels | Icons x82, text x122 | Row icon center x92, text x124, divider x64 |
| Row spacing | Label/value 34px, blocks 76px | Rows 58px | Keep, density differs by content |
| Wind value | 17px vs precip 27 / high-low 24 | n/a | Keep measured-fit, smallest text; check km/h/knots/Beaufort |
| Snow dots | White dots wash out | White dots wash out | Navy `#0B3A5C` dots Snow |
| Row times | n/a | Gold weak light bottoms; dark amber `#5C3E00` inconsistent (Christopher Jan 1) | Same adaptive rule as precip: navy `#0B3A5C` light-bottom moods Clear/Broken/Overcast/Sunset/Snow, gold `#FFD54F` dark Free/Rain/Thunder/Night. No dark yellow anywhere |

## Contrast, computed gradient midpoint

Gold label `#FFD54F`: Free 14.88, Clear 2.00, Broken 2.40, Overcast 2.58, Rain 5.94, Thunder 8.85, Snow amber 4.26, Night 10.44, Sunset 3.07. Labels sit upper gradient where gold is stronger (Clear top 3.21, Broken top 3.51, Overcast top 3.83, Sunset top 6.06); device proof owed Clear/Broken/Overcast.
White value midpoint: Clear 2.82, Broken 3.39, Overcast 3.64, Sunset 4.33; large bold text, device proof owed.
Precip adaptive bottom: Free 12.76, Clear 6.37, Broken 4.91, Overcast 4.64, Rain 3.68, Thunder 5.62, Snow 10.34, Night 6.88, Sunset 5.10.

## Recommendation

Adopt harmonized Today/Tomorrow in sheets: Meteocons icons, uppercase 19px gold label, divider, adaptive precip, navy/gold adaptive row times (no dark yellow), dots y420, no provider footer by default. Now unchanged except Snow navy dots and Free split lines larger with less blank. One typography scale, one label color rule, one precip rule, one divider, one dot position across Now/Today/Tomorrow.

## Row time color fix, Christopher Jan 1 2027
Overcast/Clear/Broken/Sunset row times were dark yellow `#5C3E00`, inconsistent with gold elsewhere. Rejected gold everywhere (contrast at row y238-354: Clear 1.58-1.96, Broken 1.97-2.37, Overcast 2.10-2.55, Sunset 2.15-2.97) and white everywhere except Snow navy (Clear 2.23-2.77, loses hierarchy vs part label). Adopted navy/gold adaptive, same rule as precip percent: navy `#0B3A5C` Clear 4.28-5.30, Broken 3.54-4.26, Overcast 3.30-4.00, Sunset 2.83-3.91, Snow 8.65-9.55; gold `#FFD54F` Free 14.88, Rain 4.95-5.85, Thunder 7.50-8.72, Night 9.00-10.31. Navy beats dark amber on every light mood and matches precip column. Sheets regenerated, visually verified.

## Hero gold variant, Christopher Jan 1 2027 compare
Variant: hero top time gold `#FFD54F`, DRIEST label white `#FFFFFF`, Snow label navy `#0B3A5C`. Sheets `hero-variant-sheet-1/2/3-*.png` current vs variant Today+Tomorrow all 9 backgrounds, generator `make_hero_variant.py`, visually verified, boxes inside circle no overlap asserted. Contrast hero y132 gold: Free 14.88, Clear 2.43, Broken 2.81, Overcast 3.04, Rain 6.80, Thunder 10.00, Snow 1.06 unreadable, Night 11.49, Sunset 4.10. White label y82 improves every mood vs gold label (Clear 3.82 vs 2.71, Broken 4.31 vs 3.05, Overcast 4.68 vs 3.31); Snow navy label 7.61. Snow hero needs exception if variant adopted: amber `#8D5A00` 3.92 or navy `#0B3A5C` 7.95, not gold. Clear/Broken gold hero large bold but weaker than white current (3.43/3.97), device proof owed.

## Harmonized yellow all moods, Christopher Jan 1 2027
Only Rain/Thunderstorm/Clear night were harmonized: same gold `#FFD54F` for Now TODAY/TOMORROW labels and Today/Tomorrow daypart row times. Other moods updated to match by deepening backgrounds so exact gold reads everywhere; no dark yellow `#5C3E00`, no navy row times, no Snow amber label. One rule all 9 moods: labels/DRIEST/row times gold `#FFD54F`, values white `#FFFFFF`, precip light `#7FD4FF`, white dots, original Meteocons icons (no Snow recolor needed on deepened Snow).
Deepened gradients: Clear `#004E8C` to `#0E7FC4` (was `#0077D8` to `#40CCFF`), Broken `#2E4E68` to `#557C9C` (was `#4A7498` to `#84ACC8`), Overcast `#3E4C58` to `#677A88` (was `#5C6C7A` to `#96A4B0`), Snow `#2F5A7E` to `#527FA3` steel-blue (was light `#A8CDE6` to `#E2F2FC`; exact gold on light Snow contrast about 1.0-1.1, unreadable, so light Snow background cannot keep exact gold), Sunset `#4A3268` to `#C85A32` (was `#5C3E80` to `#FF8A5C`). Free black, Rain, Thunderstorm, Clear night unchanged.
Gold contrast at Now label y162 / lowest row time y354: Free 14.88/14.88, Clear 4.67/3.54, Broken 4.83/3.61, Overcast 4.88/3.63, Rain 6.51/4.95, Thunder 9.59/7.50, Snow 4.25/3.38, Night 11.11/9.00, Sunset 5.62/3.72. Precip light bottom contrast 2.82-3.04 on deepened moods, large bold, device proof owed.
Sheets `harmonized-sheet-1-free-clear-broken.png`, `harmonized-sheet-2-overcast-rain-thunder.png`, `harmonized-sheet-3-snow-night-sunset.png`, individuals `*-harmonized.png`, generator `make_harmonized_yellow.py`, visually verified, boxes inside circle no overlap asserted. Tradeoff: Clear/Broken/Overcast/Sunset darker than approved moods, Snow loses light background. Not sent Implementation in this task.

## Now-first 5-column harmonized sheets (Jan 1, 2027)
Columns per mood row: Now, Today, Tomorrow, Today variant, Tomorrow variant. Now prepended to existing 4 faces. All harmonized deepened backgrounds, exact gold #FFD54F labels/row times, variant DRIEST white + hero time gold. Sheets: now-first-sheet-1-free-clear-broken.png, now-first-sheet-2-overcast-rain-thunder.png, now-first-sheet-3-snow-night-sunset.png in v113-consistency. Generator make_now_first_5col.py. Visually verified, boxes inside circle, no overlap asserted. Free Today/Tomorrow shown for All-black preset only; Free tier Now only.

## Swapped daypart colors compare (Jan 1, 2027)
Christopher: hero time white looks better. Compare swapping white Morning/Afternoon/Evening with yellow row times; temperature stays white, precip stays blue.
Columns per mood row: Now (harmonized, first), Today current, Tomorrow current, Today swapped, Tomorrow swapped. All 9 harmonized backgrounds.
Current: DRIEST/DRIEST + CALMEST gold `#FFD54F`, hero time white `#FFFFFF`, daypart label white, row time gold, temp white, precip `#7FD4FF`.
Swapped: DRIEST gold unchanged, hero time white unchanged, daypart label (Morning/Afternoon/Evening/Night) gold, row time white, temp white, precip blue unchanged.
Sheets: swapped-sheet-1-free-clear-broken.png, swapped-sheet-2-overcast-rain-thunder.png, swapped-sheet-3-snow-night-sunset.png in v113-consistency. Individuals `*-swapped.png`, generator make_swapped_daypart.py. Visually verified all sheets, measured boxes inside circle, pairwise no overlap asserted. DejaVu proxy; Garmin font device proof owed. Free Today/Tomorrow shown for All-black preset only; Free tier Now only. Not sent Implementation in this task, choice pending Christopher.

## Snow light vs steel-blue swapped comparison Jan 1 2027
Swapped design approved direction. Light Snow #A8CDE6 to #E2F2FC: amber #8D5A00 labels/daypart/DRIEST, navy #0B3A5C values/temp/hero/row times/title/dots, precip #0033CC, recolored Meteocons. Steel-blue Snow #2F5A7E to #527FA3: exact gold #FFD54F labels/daypart/DRIEST, white values/temp/hero/row times, precip #7FD4FF, original icons. Sheet v113-consistency/snow-light-vs-steel-swapped.png, generator make_snow_compare.py. Choice pending Christopher.

## Old vs new backgrounds, swapped design (Jan 1, 2027)
- Sheets `old-new-backgrounds-sheet-1/2/3-*.png`: per mood OLD Now/Today/Tomorrow then NEW Now/Today/Tomorrow, swapped design both (daypart gold, row times/hero/temp white, precip blue).
- Light Snow chosen both old and new `#A8CDE6` to `#E2F2FC`, amber/navy/deep-blue exception, labeled UNCHANGED.
- Changed/deepened: Clear `#0077D8→#40CCFF` to `#004E8C→#0E7FC4`; Broken `#4A7498→#84ACC8` to `#2E4E68→#557C9C`; Overcast `#5C6C7A→#96A4B0` to `#3E4C58→#677A88`; Sunset `#5C3E80→#FF8A5C` to `#4A3268→#C85A32`.
- Unchanged labeled: Free black, Rain, Thunderstorm, Snow (light), Clear night.
- Generator `make_old_new_backgrounds.py`; boxes inside circle/no overlap asserted, sheets visually verified. Choice pending Christopher.

## Final approved Jan 1, 2027 5:24 PM PST
Swapped version approved, keep old backgrounds, light Snow better/kept. Deepened backgrounds and steel-blue Snow rejected. Approved target not live, device proof owed.
