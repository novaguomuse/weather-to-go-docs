# Weather To Go redesign options v2

Status: Christopher review only. Not approved, not sent Implementation, not docs-synced as live.
Assets: `~/workspace/your_files/owm-weather-970-design/v113-redesign-v2/`
Sheets: `now-options-sheet.png`, `today-tomorrow-options-sheet.png`, `trend-options-sheet.png`. Individual 454x454 PNGs beside sheets.

## Recommendation, biggest gain first

| Rank | Pick | Why |
|---|---|---|
| 1 | Trend A | Native-clean: dark quiet background, wide plot, legend swatches, right temp labels, thin gridlines, bars bottom, clock times, no footer text. |
| 2 | Now A | Droplet is unmistakable, thermometer plus fraction reads high/low, wind arrow plus SE mph, smart card replaces redundant Dry ahead. |
| 3 | Today/Tomorrow A | Reason above big window: Driest, then 5-9PM. No Best, no pill, fastest scan. |
| 4 | Now B | Umbrella plus arrows plus gust lines, airier smart lines, but gust glyph less conventional. |
| 5 | Today/Tomorrow C | Timeline shows window in day, but adds a fourth element. |
| 6 | Trend B | Keeps blue mood and both axes labeled, busier than A. |

## Now options

All remove Dry ahead. Smart Today/Tomorrow lines carry decision.

- A: droplet rain chance, thermometer with 53 over divider over 49, NW-pointing wind arrow for SE wind plus `SE 6 mph`, white smart card.
- B: umbrella, up/down arrows, gust lines, `53° / 49°`, `SE 6 mph`, open smart lines with gold day labels.
- C: cloud-rain, thermometer plus `53°/49°`, wind arrow plus `6 mph SE`, two dark smart pills.

Icon rule: rain chance never bare circle. Droplet preferred; umbrella means rain protection; cloud-rain can be confused with current condition. High/low fraction preferred over arrows alone. Wind always arrow plus direction plus value plus unit.

## Today and Tomorrow options

All remove Best and Best overall.

- A swap: reason small gold above, big window below. Rows icon, daypart/time, temp, blue precip.
- B: big window first, reason quiet below, divider, same rows. Closest current layout, simplest change.
- C: big window, reason, gold timeline segment showing window position, same rows.

Passed/no-data rows omitted. Temp and precip never touch; worst case `45-49° 38%` checked in mockups.

## Trend options and why native looks cleaner

Native photo `workspace/user/files/image_0_23_sxlw.jpg` verified visually: title `12-Hour Trend`, legend yellow swatch `Temp.` and blue swatch `Precip.`, right labels 55 and 51 visible, thin gridlines, yellow line, blue bars bottom, times 4p 8p 12a, dark cloudy background, no provider footer, no axis boxes.

Why cleaner:
1. Dark low-contrast background lets yellow line and blue bars be only saturated elements.
2. Fewer labels: no left precip percent labels, no footer, no Now/6h/12h relative labels.
3. Legend uses color swatches, so Temp./Precip. short and never ellipsized.
4. Wide plot and right-aligned temp labels use circle width; gridlines thin and quiet.
5. Bars anchored bottom, separated from line by whitespace in typical range.
6. Larger title and clock times, consistent white text; color only encodes series.
7. Buffered domain: line sits middle, not touching top/bottom.

Options:
- A native-clean dark: background `#101820` to `#26384A`, right temp 55/51/47, 3 gridlines, legend swatches, bars bottom full 0-100 scale, 4p/8p/12a, dots only.
- B blue mood explicit axes: background `#4A7498` to `#84ACC8`, left precip 100/50/0, right temp 53/49/45 for data 47-51, legend swatches, Now/6h/12h, footer.
- C Free black explicit axes: background `#000000`, left precip 100/50/0, right temp 55/51/47, subtle temp area, bars front, 4p/8p/12a, footer.

Domain rule retained: pad and nice-round so extrema are not axis ends. Precip bars always 0-100 scale; missing precip gap, never fake zero. If Trend A chosen, precip percent scale is implicit; exact percent remains Hourly. Alternative A-plus adds tiny `100%` top-left only.

## Colors

Background broken clouds `#4A7498` to `#84ACC8`; native-dark `#101820` to `#26384A`; Free black `#000000`; cloud `#F5F8FC`; overcast cloud `#C9D3DC`; sun `#FFC94D`; droplet/precip text `#7FD4FF`; rain strokes `#4FC3F7`; precip bars `#2E7DFF`; temp line `#FFE14D`; time/reason gold `#FFD54F`; thermometer `#FF8A5C`; navy text `#0B3A5C`; white `#FFFFFF`.

## Verification

Generated 3 Now, 6 Today/Tomorrow paired, 3 Trend individual 454x454 mockups and 3 sheets. Visually inspected all sheets, fixed smart-line overlap, row temp overlap, Trend C 100% outside circle, precip bar scale. Final sheets show no text overlap and no text outside circle. Mockups are design targets, not simulator/device proof.
