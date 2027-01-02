# Weather To Go Trend B v3 refined

Status: Christopher review. Trend C out. Not sent Implementation.

Asset: `~/workspace/your_files/owm-weather-970-design/v113-redesign-v3/trend-b-v3.png`
Comparison: `trend-b-v3-sheet.png` (B v2 vs B v3). Generator: `make_trend_b_v3.py`.

## Applied feedback
- No shading/fill below temperature line.
- Temperature y-axis labels LEFT, 3 labels, padded nice domain: data 47-51 shown as 53 / 49 / 45, extrema not axis ends.
- Precipitation chance labels RIGHT: 100% / 50% / 0%, bars bottom-anchored on full 0-100 scale, missing precip is a gap, never fake zero.
- Native-clean: swatch legend `Temp.` yellow / `Precip.` blue, 3 thin gridlines, clock times `4p 8p 12a`, dots only, no provider footer text, no axis boxes, no ellipsized legend.
- Blue mood background retained from B.

## Colors
Background broken clouds `#4A7498` to `#84ACC8`; temp line `#FFE14D`; temp labels gold `#FFD54F`; precip bars `#2E7DFF`; precip labels `#7FD4FF`; title/legend/times white `#FFFFFF`; gridlines white 75/255 alpha.

## Verification
454x454 mockup visually inspected in comparison sheet. Measured text bounding boxes: all inside watch circle, pairwise no overlap (generator check: outside [], overlap []). Design target only, not simulator/device proof. Free black and other moods must reuse same geometry/label sides with mood text colors; label contrast per mood still owed in simulator.
