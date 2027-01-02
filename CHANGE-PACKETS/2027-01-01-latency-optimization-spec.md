# Weather To Go latency optimization spec

Date: Jan 1, 2027 7:23 PM PST. Christopher approved comprehensive latency plan. Highest priority.

Truth state: approved target, not live. Implementation, simulator proof, and Forerunner 970 device proof owed. No instant or precomputed claim until device gates pass.

Spec: `LATENCY-OPTIMIZATION-SPEC.md`. Order: exact instrumentation, Layer current/previous/next experiment, immutable draw lists with band skipping if Layers fail, button 0/90/120/180 ms device A/B chosen by Christopher, remove or adapt 16 ms drag coalescing, gradient Layer/full-width bitmap, icon preload/native size, table column draw lists, snapshot scheduling, compiler optimization A/B. Realistic testing: simulator counters/relative A/B, device profiler, device benchmark log, manual gestures, slow-motion video versus Weather Pro. Gates: input to first motion p95 at most 33 ms, frame p95 at most 33 ms, max at most 50 ms excluding first axis-lock, zero forbidden work, no watchdog/crash/black flash/seam/stale page.

Design owns documentation. Implementation owns code/tests/proof and must not edit docs.
