# Glance Smart Today Proposal Jan 1 2027

Verified current code: Free glance fields fixed [1 feels,26 condition,2 high/low,4 precip], Pro glanceField1-4 customizable same defaults, settings lists do not include smart today/tomorrow codes. Wx.smartLines approved logic exists; old smartToday Segment34-like condition+RAIN/DRY nH, wet condition only, 24h.

Proposal:
Free line1 feels/temp condition, line2 high/low blue precip%.
Pro default line1 same, line2 smart today value only, no Today label: Rain in 6h · 9pm, Dry in 2h · 5pm, Dry/Rain rest of day, Snow/T-storm/Fog specific, Dry to 10pm partial, N/A missing.
Logic reuse smartLines Today: rest forecast-local day, wet condition OR pop>=50, single wet counts, fog event, provider block start, duration minutes <90m else nearest h, clock watch 12/24, missing pop no dry claim.
Settings add field codes Smart today, Smart tomorrow to glanceField lists; line2 spanning field replaces fields3+4 when selected, or smart as field3 with field4 blank. Recommend glance line2 mode dropdown: High/low+precip, Smart today, Smart tomorrow, Custom fields. Simpler.
Tomorrow denotation options: Tmrw: Rain 8am-2pm recommended; Tomorrow: too long; Sat: Rain... weekday clear; +1d cryptic. Focus today first.
Cover show Free/Pro glance bands.

Cover Jan 1 2027 6:14-6:15 PM PST: glance shown on cover photo, no separate fifth preview photo. Cover wording: FREE glance fixed, can't change; PRO glance customizable, smart today or tomorrow summary, pick what glance shows in settings. Asset cover-500x500-v114.png sha256 044c2ec8373dda1798c4cca657933384f610550a93d4405a92166ad6d5730666. Proposal, implementation/device proof owed, no upload approval.

Cover update Jan 1 2027 6:16 PM PST: three Pro examples fit readable at 500x500: Smart today Rain in 6h · 9pm; Smart tomorrow Sat: Rain 8am-2pm (weekday denotes tomorrow, saves real estate vs Tomorrow:); Custom fields SW 9 mph · UV 3 (Wind and UV Index verified glance field options). Cover sha256 5fde953e7c7a984edc165ea8e16579863eb3c93488590db3ded33b8f824bb13b. Proposal, implementation/device proof owed, no upload approval.

Banner + cover update Jan 1 2027 6:18 PM PST: Christopher clarified glance examples belong on the full banner hero (bullets + six watch faces), text inside rectangle lines aligned, every Pro line customizable so examples must not all start temp+condition, show popular fields not wind/UV, weekday denotes tomorrow. Banner bottom strip and cover now: FREE fixed 51° Overcast / 53°/49° blue 20%; PRO Smart today Rain in 6h · 9pm / Feels 49° · 53°/49°; PRO Smart tomorrow Sat: Rain 8am-2pm / Driest 6-9am · 59°/47° (Sat = tomorrow); PRO Your popular fields Sunset 5:12pm · AQI 42 / Humidity 68% · Feels 49°. Verified existing glance field options in settings/strings: Temp, Condition, Feels Like, High/Low Today, Precip Chance Now, Humidity, Sunset, Air Quality; smart today/tomorrow and driest glance fields are proposal, not current field codes. Both lines center-anchored, bbox asserted inside rectangles, labels above rectangles, exact transparent glance glyph. Hero sha256 7bd4ea46601e34996a09bb6a03ca30398a923d465a6855ccd1abca6740e08f58; cover sha256 45c300e4e4ad8905918e903b59180acb9f94c56078ebec64815ff67c3cec18da. Proposal, implementation/device proof owed, no upload approval.
