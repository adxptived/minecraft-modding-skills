# JVM and game measurements

## HotSpot commands

Run the matching JDK tools as the user owning the process. Replace `PID` and use a writable recording directory for the target JVM. Prefer CPU sampling to per-tick logging in the hot path.

```text
jcmd PID VM.flags
jcmd PID JFR.start name=mod_profile settings=profile duration=30s filename=mod-profile.jfr
jfr summary mod-profile.jfr
jfr print --events jdk.GarbageCollection,jdk.GCPhasePause mod-profile.jfr
jcmd PID Thread.print -l
```

Drive the timed workload during recording and inspect the file after the duration. Use thread dumps for stalls or blocked work. Avoid sharing unreviewed VM command lines or recordings with private launch data. To compare HotSpot native memory enable `-XX:NativeMemoryTracking=summary` at startup, then use `jcmd PID VM.native_memory baseline` followed by `jcmd PID VM.native_memory summary.diff`. NMT reports tracked JVM allocations. Use OS counters for total resident memory and private commit.

## Match the metric to the workload

- **HUD and inventory.** Use fixed GUI scale, window, world, theme and item density. Compare idle and active states, with timed open/close and hover/page changes when relevant. Track layout, render and allocation costs. Retain visual and input checks after optimizing.
- **Renderer or lighting.** Use a fixed path and scene with separate steady, moving and chunk-build samples. Measure CPU and GPU where tools permit. Report shader pack and hardware. Xvfb and software Vulkan are useful functional fixtures. Their timing describes that renderer environment.
- **Chunk and state caches.** Drive repeated radius crossings, a fast move, dimension change and unload. Record work avoided, cache size and time to invalidate. Confirm no stale state and bounded memory.
- **Sound or network event bursts.** Replay a fixed event trace against baseline and candidate, record queue/latency peaks, and assert ordering or priority invariants. Check with live inputs when the reported bottleneck is at capture or dispatch.
- **Small heap.** Compare equal fixture work in fresh processes. Validate responsiveness, GC, peak working set/RSS and private commit where supported. Lower heap can reduce commit without reducing resident peak. See `minecraft-mod-testing` for the Windows process recorder.

References. [JDK jcmd](https://docs.oracle.com/en/java/javase/25/docs/specs/man/jcmd.html), [JDK jfr](https://docs.oracle.com/en/java/javase/25/docs/specs/man/jfr.html), [Oracle diagnostics](https://docs.oracle.com/en/java/javase/25/troubleshoot/diagnostic-tools.html).
