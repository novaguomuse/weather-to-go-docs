# Weather To Go glance/transition fix incorporated into touch drag

Date: Jan 1, 2027 1:30 PM PST.

Truth state: approved next-version target, not in 1.0.12, implementation and Forerunner 970 device proof owed, not live. 1.0.12 remains uploaded beta Pending, Download enabled, public listing propagation pending and still shows 1.0.11 at last verified check.

Approved target Jan 1, 2027 1:30 PM PST: glance/transition fix incorporated into touch drag. Glance icon unchanged; measured segment layout tries larger fonts (line 1 FONT_SMALL, line 2 FONT_TINY) with width/height/bbox fit; precip-percent segment stored by field role and drawn blue 0x4FC3F7, humidity/cloud percent normal, missing precip blue N/A, never fake 0%. Remove 1.0.12 clipped-reveal/black-fill transition and dead reveal path. Finger drag, swipe, UP, and DOWN use one offset renderer: fixed background drawn once, current plus adjacent translated/clipped in exact bands, footer/dots translate with page, snapshot frozen during motion, zero HTTP/storage/property recomputation per frame. Pro/custom background must not flash black; Free/All black exempt only because black at rest. Button settle target 250 ms, release settle 120-280 ms, device frame p95 <=33 ms/max <=50 ms. QA must reproduce 1.0.12 black transition, then pass cropped 454x454 pixel-sequence black-band/background/seam/footer/text assertions, pure tests, simulator matrix, and Forerunner 970 glance photo/video/frame log. Source: DEVICE-BUGS-1.0.12-2027-01-01.md plus TOUCH-DRAG-NAVIGATION.md. Not in 1.0.12; implementation and device proof owed, not live.

Documentation updated: DECISIONS, SPEC, README, DEVICE-BUGS-1.0.12 status, TOUCH-DRAG-NAVIGATION amendment, index/how-to-use/changelog/support, store/listing status, verify requirements.
