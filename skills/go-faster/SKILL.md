---
name: go-faster
description: "Make an app or website 10-100x faster on every path users wait on, proven by benchmarks. Use for /go-faster."
disable-model-invocation: true
---

Make this product dramatically faster as its users experience it, on every path they wait on: cold start or first load, every interaction, navigation, data loading, search, large inputs, and CPU and memory while idle. Aim for 10–100x, not a few percent. Where tuning can't get there, change the design.

Judge every target at p99 and the worst case, on realistic devices and networks, not by the average on a fast machine.

- Perceived latency: every input shows a visible change within 100 ms. Work longer than 1 s shows progress; longer than 10 s shows progress and a way to cancel.
- Frame budget: scrolling, typing and animation keep up with the display (16.7 ms at 60 Hz, 8.33 ms at 120 Hz). No task on the main/UI thread runs longer than a frame; move I/O, parsing and heavy computation off it, or split them.
- Cold start: launch or first load reaches a usable first screen fast, loading only what that screen needs.
- Layout shift: content that loads or changes state never moves what is already on screen (CLS < 0.1 on the web).
- Hide waits on the network or other slow sources: optimistic UI for actions that usually succeed, stale-while-revalidate for data seen before, prefetch on intent, and skeleton screens sized like the real content.
- Incremental work: an update costs time in proportion to what changed, not to the whole document, list or dataset. Long lists render only the visible rows.
- Bursty input: debounce or throttle it, discard stale responses so no race leaves an old result on screen, and apply backpressure so streamed output never freezes the UI.
- Scaling: find the worst realistic inputs (huge files, long lists, slow devices, slow networks) and make each one meet the targets.
- Idle: when nothing changes, there is no CPU work, no redraw and no polling.

Method: measure before changing anything. Use flame graphs for CPU time, track allocations and memory, and check each resource (CPU, main thread, GPU, disk, network) for utilization, saturation and errors. Fix the biggest cost first.

Proof: add a benchmark or a scripted trace for each path you touch. Run before and after enough times to compare them statistically, and report only significant changes. Add a check that fails when a number regresses. Behavior must not change, and the tests near each change must keep passing.

Fix what you find rather than just reporting it. For any path that can't reach its target, report its current p99 and the hard limit that stops it (display refresh, network round trip, device, OS, or a third-party service).
