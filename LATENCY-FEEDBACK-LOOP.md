# Weather To Go latency feedback loop

Status: Christopher direction Jan 1, 2027 8:58 PM PST. Approved target, not live. This supplements `LATENCY-OPTIMIZATION-SPEC.md`; it does not replace its motion-frame contract or release gates.

Design owns this spec and documentation. Implementation owns code, tests, simulator/device proof, and exact reports. QA may run independent experiments and regression gates. No agent duplicates another agent's active experiment: claim branch, hypothesis, base, and artifact before running it.

## 1. Why the current loop is not close

Verified from current code and completed seed evidence inspected Jan 1, 2027 evening:

- The seed p95 is not a valid steady-state measure. It mixes cold gradient builds, steady draws, glance, Free, Pro, Today/Tomorrow, and static drag offsets in one cumulative population.
- Seed state labels are off by one for frame counters: state `i` prints before its draw, so frame deltas describe state `i-1`, while snapshot counters describe state `i`.
- Completed run: 247 frames, 246 over 33 ms, max 365 ms, final 128-frame ring p50 105 ms and p95 224 ms, 217 gradient-fallback frames, 24 gradient builds. Earlier checks showed p95 about 97 to 113 ms and max 129 to 158 ms. These are simulator numbers, not Forerunner 970 timing.
- 217 of 247 frames, 88 percent, were gradient-fallback cold frames. Each new scene added 9 fallback frames before the tile was ready; the screenshot state never drew the finished tile.
- Steady draw is still genuinely slow in simulator: tile-ready Pro Now 101 ms, Today 111 ms, Free black pages over 33 ms, median about 50 to 76 ms through state 46.
- Snapshot cost is excluded from seed `frameMs` but can occur inside production `onUpdate`, button, or drag handlers. Seed snapshot median 55 ms, table median 29 ms. Typical snapshot plus draw can therefore be worse than reported frame p95.
- Snapshot scales with hourly rows: 168-hour states commonly snapshot 46 to 77 ms and table 28 to 34 ms; merged/block states with fewer rows snapshot 13 to 29 ms and table 3 to 5 ms.
- Proven draw-path leak: Today recomputes `rankedSlots` in draw and adds exactly 80 live property reads per Today frame because `avoidCode` is not frozen and is called per candidate. Tomorrow already uses precomputed snapshot slots/best.
- Counter gaps: `storageReads=0` is a false negative; `textMeasure` counts only part of measurement sites; `gradBuildMs` is wall-clock including inter-frame scheduling and page draws; safety, drag events, and coalescing prove nothing in seed because seed bypasses delegate and disables safety finalize.
- Watchdog repeats cannot be margined from current logs: no watchdog counter, threshold, phase, or symbolicated stack is recorded. Longest seed frame was 365 ms before any in-frame snapshot.

Conclusion: fixing measurement will change the number, but will not by itself reach p95 at most 33 ms. The loop must separate cold, steady, snapshot, draw, input, composite, simulator, and device, then use each result to choose the next experiment.

## 2. Metric definition

Report these intervals separately. Never merge them into one p95.

| Interval | Meaning | Gate use |
|---|---|---|
| Input/request to `onUpdate` entry | Scheduling latency | Report separately |
| `onUpdate` entry to exit | App CPU plus draw-call issue | Primary device gate: warm p95 at most 33 ms, max at most 50 ms excluding first axis-lock |
| `onUpdate` exit to composite complete | System bitblit/composite | Infer only if device in-app passes but feel fails |
| Composite to photons | User-visible completion | Slow-motion video sanity check versus Weather Pro |

Segments, never pooled for a gate claim:

- cold first frame
- cold gradient frames 1 and 2 to 9
- steady tile-ready Pro
- steady Free black
- button settle
- finger drag through real delegate
- horizontal table drag through real delegate
- snapshot build, split table and non-table
- gradient build CPU, frames-to-ready, cache hit/miss

Minimum sample: 100 frames per segment for a p95 claim; 300 warm device samples per release cell preferred. Report n, p50, p95, p99, max, over-33 count, watchdog count, memory, and raw run path. Max is a spike hunt, not a stable statistic.

## 3. Speed up current experiments

Stop using full screenshot capture as the latency experiment. Capture is visual proof for the winner only.

1. **Bench mode separate from capture:** deterministic seed, no screenshots during timing, repeat same page/scene, log once at end.
2. **Fix attribution in one instrumentation pass:** log after draw; add last frame, mean, histogram, page id, scene, tier, drag offset, tile ready/fallback, snapshot-in-frame flag.
3. **Phase timers inside existing `onUpdate`:** snapshot, gradient bands plus tile slice, page, footer/dots. This splits Now 101 ms and Today 111 ms before more guessing.
4. **Complete counters at source:** freeze reads, capture storage reads, direct storage reads, all text-measure sites; split capture-phase versus draw-phase by counter snapshot at draw start.
5. **Replace gradient wall-clock:** accumulated CPU inside tile slices, frames-to-ready, cache hits/misses, builds per run, frames containing build.
6. **Short interleaved A/B:** champion/variant/variant/champion blocks, same corpus, same simulator, reset between runs, warm-up discarded from steady metrics, cold reported separately.
7. **Parallel builds, serial simulator:** isolated worktrees/copies and build outputs in parallel, capped for host CPU/RAM. One simulator token; never compare concurrent simulator runs.
8. **Sequential halving for screening:** 8 to 12 variants, small equal blocks, drop bottom half by paired p95 delta subject to guardrails, double survivors, fresh confirmation before merge.
9. **Cache artifacts by hash:** base commit, diff hash, build flags, corpus version, artifact hash. Reuse built variants; do not rebuild unchanged arms.
10. **Fail fast:** guardrail failure, watchdog increase, fallback increase, visual diff, memory loss, or mechanism disproved stops that arm immediately.

## 4. Nonduplicative parallel branches

Claim one branch per agent/worktree. Design/QA experiments are temporary and isolated; Implementation owns integration.

| Branch | Owner suggestion | Experiment | Proves | Next if win | Next if neutral/loss |
|---|---|---|---|---|---|
| M0 measurement | Implementation | Phase timers, segmented ring, complete counters, bench mode | Where time goes | Use phase owner to select next branch | If counters still incomplete, no optimization claim |
| A3 blank-page ablation | QA/Design temp | Background+footer+dots vs full; icons off; text off | Component shares | Optimize component over 10 ms or 25 percent | If blank over 33 ms, background/footer/simulator first |
| A4 Today ranking | Implementation | Precompute Today ranked slots like Tomorrow; freeze or hoist `avoidCode` | Removes 80 live reads/frame | Apply same pattern only after retest | If p95 gain under 5 ms, keep only if snapshot growth under 5 ms and leak removed |
| A2 snapshot path | Implementation | Pre-captured vs forced in-frame; split/defer snapshot | Input-path snapshot cost | Snapshot never blocks first interaction | If snapshot not in frame, focus draw |
| A5 table cap | QA temp, Implementation integrate | Visible plus tomorrow window vs all 168 rows | Snapshot table cost | Cap rows if snapshot p95 gain at least 15 ms and visible rows identical | Inspect key/window correctness |
| A1 background | QA temp | Tile vs fallback vs solid vs none, same page | Gradient draw share | Prebuild/cache scenes if fallback delta over 15 ms | If solid-tile under 5 ms, stop gradient draw tuning |
| G gradient lifecycle | Implementation | Cache key/invalidation, builds/frame, tile slice 24 vs 48 vs full at rest | Cold cost and watchdog correlation | Cache/prebuild if builds on repeat frames | If builds rare, deprioritize gradient math |
| L Layer | Implementation | Current/previous/next Layer, transparent over fixed gradient | Bitblit architecture | Device A/B, seam/purge/memory gates | Draw lists immediately |
| D draw list | Implementation/QA prototype | Immutable primitives, band skipping | Motion only translates/skips | Worst page pairs, primitive counts | Flatten/hot-loop only if profiler proves |
| T table columns | Implementation | Prepared column draw lists/strips | Horizontal drag cost | Real delegate crash/latency matrix | Cull off-screen columns |
| C compiler | QA temp | `-O2`, `-O2p`, `-O3p`, `-O2pz`, build stats | Free latency vs size/memory | Device measure top two | Kill if no paired gain |
| P profiler | QA/Implementation | Simulator profiler shares; device `-k` profiler smoke test | Function attribution | Target top function | If device profiler unavailable, phase timing plus microbenchmarks |
| B microbenchmark | QA temp | Pure compute units looped in unit tests | Compute isolated from draw | Cache/precompute hot unit | Fast compute plus slow frame means draw by elimination |
| V video/device | Christopher plus Implementation | Device bench log, gestures, slow-motion versus Weather Pro | Perceived latency | Release gate | If in-app passes but feel fails, composite/button duration |

Official Garmin sources already in latency spec: Layer, Graphics pool, compiler profile/optimization, debugging logs. Re-verify exact API/flag behavior at implementation time; simulator success is not device proof.

## 5. Adaptive feedback loop

Every result must generate exactly one next action: replicate, refine, ablate, combine, pivot, confirm, merge, or kill. A checklist without interpretation is a failed experiment.

```text
while budget remains and device gate not passed:
  claim branch and hypothesis
  build isolated variant
  run ABBA blocks against current champion
  classify win / promising / neutral / loss / guardrail fail
  update queue priority from paired delta, uncertainty, guardrails, information value, simulator cost
  generate next experiment from the mechanism evidence
  merge only after fresh confirmation on rebased champion
  re-baseline queued variants after every merge
```

Priority score:

```text
expected p95 gain x probability of success x guardrail safety
/ simulator cost + information value - interaction risk
```

Merge threshold for screening promotion:

- paired p95 gain at least max(5 ms, 5 percent), or watchdog repeats materially fall with p95 no worse
- p99 worsens by at most 3 ms
- watchdog and fallback counts do not increase
- visual diff and correctness pass
- memory headroom does not materially decrease
- fresh confirmation blocks pass after rebase

Smaller gain may merge only if it removes a whole work class, such as Today live reads, and the exception is recorded.

## 6. Decision tree

```text
Result
|
|-- Guardrail fail: visual/correctness/fallback/memory/watchdog worse
|     -> kill or fix correctness; no latency credit
|
|-- Clear win: posterior P(gain >= threshold) >= 0.95
|     -> ablate if surprisingly large; refine parameter if parameterized;
|        fresh confirmation; merge; new champion; re-baseline queue
|
|-- Promising uncertain: posterior 0.20 to 0.95
|     -> add ABBA blocks if cheap; stratify if variance concentrated;
|        narrow hypothesis to page/mood/stratum
|
|-- Neutral with narrow interval
|     -> sub-timing improved but p95 did not: mechanism not critical path, pivot
|     -> counters improved but time did not: kill unless simplicity/memory proven
|     -> win one stratum, loss another: split, do not merge global
|
|-- Clear loss: posterior <= 0.10 after minimum blocks
|     -> kill; record cause; promote sibling addressing that cause
|
|-- Two winners
      -> disjoint mechanisms: 2x2 factorial champion/A/B/A+B
      -> overlapping: merge safer first, rebase second, retest
```

Phase-owner tree after M0:

- Snapshot phase owns tail: A2, A5, split/defer, visible-window table, pending generation.
- Gradient phase owns cold tail: G cache/prebuild/slice; steady gate still judged tile-ready.
- Page phase owns steady tail: A3, then icons/text/smart/ranking/alerts/Trend/Custom by component share.
- Today only: A4 first.
- Blank page already over budget: background/footer/dots/simulator/device divergence before page logic.
- Simulator slow, device fast: retire simulator absolute ms, keep simulator counters/rankings/regression only.
- Device `onUpdate` passes, feel fails: button duration A/B and video/composite branch.
- p95 passes, max fails: spike hunt first frame, purge `isCached`, low memory, fetch/settings landing on transition frame.

## 7. First queue

Run in parallel where isolated; simulator serial token orders actual runs by information value.

1. M0 instrumentation and bench mode. Highest information value.
2. A4 Today ranking precompute. Only proven exact leak.
3. A3 blank/icons/text ablation on Pro Now, Today, Hourly, Free Now.
4. A2 snapshot in-frame versus pre-captured.
5. A5 table visible-window cap.
6. A1/G background and gradient lifecycle.
7. L Layer versus D draw-list prototype, whichever M0/A3 indicates; do not build both blindly if one disqualifies early.
8. C compiler matrix and B microbenchmarks in QA temp copies.
9. P device profiler smoke test and device bench build.
10. Full capture only for winner/integration and final photos.

## 8. Experiment record

Each run records: experiment id, parent, branch, hypothesis, mechanism, champion/base/variant commits, diff and artifact hashes, build flags, corpus version/strata, simulator/device, block order, warm-up discarded, raw path, n, p50/p95/p99/max, over-33, watchdog, phase times, counters per frame, gradient builds/hits/misses, memory, visual/correctness, paired delta and interval, posterior, classification, interpretation, confounders checked, next action and next experiment id.

No record, no merge. No fresh confirmation, no merge. No device proof, no instant claim.
