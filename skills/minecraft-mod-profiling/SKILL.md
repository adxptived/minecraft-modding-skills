---
name: minecraft-mod-profiling
description: Measure and optimize Minecraft Java Edition mods using repeatable frame, tick, CPU, allocation and memory profiles. Use for stutter, FPS, chunk churn, slow startup, growing memory, or JFR and native memory diagnostics.
---

# Minecraft Mod Profiling

1. Reproduce the reported workload. Pick the symptom, relevant thread or subsystem, target metric and acceptance window. Server tick latency, client frame time, startup and memory growth need different recordings. A low-memory functional smoke is a separate workload from a player-performance benchmark.
2. Build a baseline and candidate from identified revisions. Keep world, camera or movement script, mod loadout, renderer, Java, heap, GC, GUI scale and distances fixed. For client FPS keep VSync and FPS limit identical and document any cap. Separate warm-up, steady state, and chunk generation. Run sequentially and repeat close results.
3. Measure time distribution and workload together. For frames and ticks capture median, p95/p99 and spike counts over a known sample. Record work such as visible panels, chunk rebuilds, sound events or queue depth to identify scene drift. For startup report elapsed time to the same ready state. For memory report effective heap cap and process counters separately.
4. Profile the matching game PID. For CPU/locks/GC use JFR or an existing sampler. For a render stall distinguish time spent on the render thread from GPU duration or synchronization. Confirm the expensive path under the workload before changing it.
5. Apply a focused change and rerun. Verify correctness under load and after transitions, including reload, unload and reconnect where relevant. Publish the measured deltas, sample counts, environment and remaining coverage.

Read [JVM and game measurements](references/measurements.md) for tested command shapes and scenario patterns.
