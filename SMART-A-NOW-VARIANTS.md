# Smart A Now variants

Christopher liked A label/value, bottom 3 fields were missing icons. Full Now mockups with Meteocons raindrop, thermometer, wind icons.

## Variants
1. A white card: card x37-417 y138-292, label gold-dark #B8860B 19px, value navy #0B3A5C.
2. A no card native: label gold #FFD54F 19px, value white, thin divider.
3. A dark pills: two translucent dark navy pills x47-407, label gold, value white.
Free: black, one line condition + feels, no smart lines.

## Layout (454px)
Condition icon center (148,80), temp 72px center (290,80). Labels y162/y238, values y196/y272, same value size both lines sized by longer line. Metric icon centers y322 aligned x112/227/342, values common baseline y374. Dots y420-426.

## Measured (DejaVu Bold proxy, Garmin font device proof owed)
Worst: label TODAY · FRZ RAIN 16 chars 19px 192px wide; value Dry in 2h · 5pm 15 chars 28px; value T-storm in 14h · 8am 20 chars 28px 325px wide. Card inner usable 360px, fits.
Typical: Rain in 6h · 9pm 16 chars 30px 276px; Dry all day 11 chars 30px. Both values 30px typical, 28px worst.
Free summary Overcast · feels 49° 20 chars 32px.
Generator asserts all text/icon boxes inside circle, pairwise no overlap. Sheets visually inspected.

## Colors
Background broken clouds #4A7498 to #84ACC8, card #FFFFFF, navy #0B3A5C, label white-card #B8860B, label no-card/dark #FFD54F, precip percent dark blue #0B3A5C on light gradient bottom, light #7FD4FF on Free black, white #FFFFFF.

Assets: your_files/owm-weather-970-design/v113-redesign-v4/now-smart-a-worst-sheet.png, now-smart-a-typical-sheet.png, individuals now-smart-a-{worst,typical}-{white,nocard,dark}.png, now-smart-a-free.png, generator make_now_smart_a_variants.py.
