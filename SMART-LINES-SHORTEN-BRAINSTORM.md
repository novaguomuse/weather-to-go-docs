# Smart Lines Shorten Brainstorm

Status: design options for Christopher, before Implementation. Jan 1, 2027.
Approved logic inputs: `rain in 6h, 9pm` grammar, wet condition OR pop>=50, Tomorrow full day,
single wet hour counts, fog event, missing pop = N/A claim, keep both lines late evening, watch clock.
Mockups: `your_files/owm-weather-970-design/v113-redesign-v4/smart-shorten-options-sheet.png`
Generator: `make_smart_shorten.py` same folder. Worst case shown: now Freezing rain, dry in 2h 5pm;
Tomorrow Thunderstorm in 14h 8am. Metrics icons omitted in mock for space check, values only.

## Measured problem

454px face. v4 card x52-402 (350 wide), inner usable about 310px at 20px padding.
Card can widen to x37-417 (380 wide, corners inside circle asserted), inner usable 360px at 10px padding.
DejaVu Sans Bold proxy widths (Garmin font differs, device proof owed):

| Line | Chars | 24px | 28px |
|---|---:|---:|---:|
| Today: Freezing rain, dry in 2h, 5pm | 36 | 488px | 569px |
| Tomorrow: Thunderstorm in 14h, 8am | 34 | 511px | 597px |
| Today: Overcast, dry rest of day | 32 | 433px | 505px |
| Tomorrow: Rain until 5am, then dry | 34 | 481px | 561px |

Full sentences never fit one line even at 24px in 360px. Must cut words or use two rows.

## Shortening levers, ranked gain

| Lever | Saves | Cost |
|---|---:|---|
| Drop Today head condition (Now icon already shows it), keep abbrev in small label | 14 chars worst | Condition word smaller, abbrev FRZ RAIN |
| Label/value two rows: small TODAY/TOMORROW label, big value | value max 20 chars | Card taller 156-340, metrics icons squeezed |
| TDY/TMRW instead of Today:/Tomorrow: | 2 / 5 chars | Abbrev, learnable |
| Event abbrev: T-storm, Frz rain, T-shower | 5 / 5 chars | Abbrev |
| Drop `in`: `Rain 6h · 9pm` | 3 chars | Reads duration or start, ambiguity Christopher just resolved; arrow `6h → 9pm` clearer |
| Event icon replaces event word (sun=dry, bolt, droplet, snowflake, fog lines) | 4-10 chars | Icon meaning learned, dry sun vs clear confusion, fog/sleet icons weak |
| Sun/moon day markers instead of TDY/TMRW | 3-4 chars | Misleading: tomorrow rain 8am is not moon, today evening is not sun. Reject |
| Calendar icon + `+1` for tomorrow | 2 chars | Cryptic. Reject |
| `rest of day` -> `til midnight` / `→12am` | 1 / 8 chars | `Dry →12am` clear enough |
| `all day` -> `24h` | 4 chars | 24h from now vs calendar day ambiguity. Keep all day |
| `until 5am, then dry` -> `til 5am · dry` | 6 chars | Minor readability |
| Drop duration, clock only `Rain 9pm` | 6 chars | Loses in-Xh, Christopher core field. Reject |
| Drop clock, duration only | 6 chars | Loses wake time. Reject |

## Four options measured (worst case, widened card inner 360px)

| Option | Worst line | Chars | Font | Width | Readability |
|---|---|---:|---:|---:|---|
| A label/value | T-storm in 14h · 8am (label TOMORROW 19px) | 20 | 28px | 325px | Best. Full grammar kept, condition abbrev in label |
| B TDY/TMRW abbrev | TMRW T-storm 14h · 8am | 23 | 24px | 346px | Good, smaller, `in` dropped |
| C event icon + time | 14h → 8am + bolt icon | 9 | 30px | 182px | Shortest big text, icon must be learned, condition lost |
| D two-column | T-storm 14h · 8am (label column) | 17 | 23px | 234px + label | Clean scan, smallest value font |

All asserted: text boxes inside card inner x47-407 and inside circle, no overlap in final sheet visual check.

## Recommendation

A label/value, with C event icon optional inside value row later if space allows.
- Label row 19px gold: `TODAY · FRZ RAIN` / `TOMORROW` (add tomorrow dominant condition abbrev when dry: `TOMORROW · CLEAR`)
- Value row same size both lines, sized by longer: 28px worst, up to 32px typical (`Rain in 6h · 9pm` 16 chars)
- Grammar unchanged: `Dry in 2h · 5pm`, `Rain rest of day` -> value `Rain til midnight`, `Dry all day`, `Rain til 5am · dry`
- Card widen x37-417. Card height cost: metrics icon row must move/shrink, verify in full Now mock before Implementation.
- Fallback shrink order: value font 32->28->24, then event abbrev, never truncate clock/event.
- 24h clock: `21:00` adds 1 char vs `9pm`, still fits A worst 325+~16px.

Colors: background gradient `#4A7498` to `#84ACC8`, card `#FFFFFF`, navy `#0B3A5C`,
label gold-dark `#B8860B`, precip `#7FD4FF`, sun/bolt `#FFC94D`/`#E8A020`, white `#FFFFFF`.
