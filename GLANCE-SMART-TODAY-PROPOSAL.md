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
