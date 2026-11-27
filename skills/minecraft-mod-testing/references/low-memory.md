# Low-memory runtime

## Pick the lowest stable cap

1. Start a lightweight smoke at `-Xms256M -Xmx768M`. Keep the workload fixed during comparisons. A small flat world, no unrelated mods or shaders, 4–6 chunks render distance, 4 chunks simulation distance, 960×540 or 1280×720, and a 30 FPS cap make a good functional test profile. Match requested rendering settings when diagnosing a visual issue or taking release screenshots.
2. If the full scenario passes, try **640 MiB**, then **512 MiB** for an intentionally minimal profile. Try **384 MiB** only when explicitly looking for a lower heap floor and plan for a possible failed launch. If 768 MiB runs out of heap or has disruptive GC, try **896 MiB**, then **1024 MiB**, then **1250 MiB** as needed. Once you find a working cap, repeat a fresh launch and the same scenario before calling it the minimum stable cap on that setup. For longer sessions, keep enough headroom for the actual workload.
3. Menu-only, in-world and screenshot tests can have different minimums. A budget is verified only after joining or generating the target world when relevant, waiting for chunks, exercising the actual feature and completing the scenario. Confirm a separate local server's footprint if one is required.
4. Lower the starting heap before worrying about allocation at startup. Avoid a fixed minimum equal to the maximum and avoid duplicate launcher heap arguments. For short small-heap tests, optionally compare `-XX:+UseSerialGC` and `-XX:ActiveProcessorCount=4`. Try `-XX:TieredStopAtLevel=1` for short tests as well. Keep these fixed across a benchmark. Their trade-offs matter for startup, frame timing and longer runs, so use ordinary launcher defaults for acceptance checks whose purpose is to reflect player performance.

## Measure the actual process

`-Xmx` caps Java heap, which is only one part of process memory. Record the operating system's peak resident memory (peak working set on Windows) and, when useful, private bytes separately. Measure the exact client PID from the launcher and sample through startup, world entry and the target scenario. Also verify that UI interactions and rendering remain responsive. Optionally add `-Xlog:gc*:file=gc.log:time,uptime,level,tags` for Java 21/25 when diagnosing stalls.

From PowerShell, sample a known client PID. Values are MiB, and `PrivateMiB` is the private allocation at the time of the sample.

```powershell
Get-Process -Id $clientPid | Select-Object Id,
    @{n='PeakWorkingSetMiB'; e={[math]::Round($_.PeakWorkingSet64 / 1MB)}},
    @{n='WorkingSetMiB'; e={[math]::Round($_.WorkingSet64 / 1MB)}},
    @{n='PrivateMiB'; e={[math]::Round($_.PrivateMemorySize64 / 1MB)}}
```

On Linux, use the known PID's `VmHWM` and `VmRSS` from `/proc/<pid>/status` or a process wrapper that records peak RSS. Keep results tied to the game version, mod set, render settings and scenario. For a native crash, inspect the exit code and the crash log first. Increase the heap for demonstrated heap exhaustion or persistent GC pressure. Windows `0xC0000005` alone is an access violation and does not diagnose an undersized heap. In the EchoSight fixture, switching OpenAL Soft to WinMM for that one client invocation allowed an otherwise failing startup to finish. Keep normal audio enabled and record any backend substitution for sound tests.

Sources for JVM behavior and metrics. [Java command options](https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html) and [Oracle native memory tracking](https://docs.oracle.com/en/java/javase/25/vm/native-memory-tracking.html).

## Record a repeatable run on Windows

Use [measure-run.py](../scripts/measure-run.py) when the launcher gives you a direct Java executable and its arguments. It needs Python 3 and accepts a Java argfile. Put the benchmark logs outside the disposable game directory. The output directory must be new so a previous success marker cannot affect the current run.

```powershell
python (Join-Path $skillRoot 'scripts/measure-run.py') --cwd $gameDir --output $newResultDir --timeout 180 --require-marker SCENARIO_OK -- $javaExe "@$launchArgfile"
```

Use an absolute Java executable path and an absolute argfile path. Launch Minecraft directly. The counters and timeout apply to the direct process, so a Gradle wrapper or game launcher is the wrong measurement target. Launch a standalone server separately when the scenario needs one. Use a disposable profile or world because a timeout forcibly ends the measured process.

Write the marker from the fixture after the feature assertions and any requested capture complete. The runner writes `client.log` and `result.json`. Exit 0 with the marker yields `passed`. With no marker requested, a normal exit yields `completed`, and you still need direct evidence that the test scenario ran. A timeout exits 124. A missing marker, launch error, or nonzero child exit yields failure. The JSON preserves the child's exit code when it launched. A very short run can have null counters. Review output before sharing it because Minecraft logs may contain account or server details.

The JSON reports the peak working set and the peak private commit observed through the Windows process handle. Working set measures resident memory, while commit measures private memory charged to the process. Compare the two separately, and measure the server separately if you use one. [Windows process memory counters](https://learn.microsoft.com/en-us/windows/win32/api/psapi/ns-psapi-process_memory_counters_ex).

## Compare budgets on the same workload

Keep the JARs, Java, game settings, world and fixture identical. Use a fresh JVM per trial and start measuring immediately. Compare repeated runs if the differences are small or if you intend to call a budget stable. Separate an initial resource-download run from later runs. Record whether the cap reached the required stage, the elapsed time, the resident peak and any observed GC stalls. If the resident peak barely moves as you lower the heap cap, compare a lighter render profile at a fixed heap cap and recheck the same feature. Change one factor per comparison.

## Measured EchoSight example

A Windows Minecraft 26.3 client on Java 25 with Fabric, Fabric API, the packaged EchoSight JAR and a capture fixture joined a loopback flat world, received real game sounds, and captured ten 1600×900 PNGs at 30 FPS. The client used a 256 MiB initial heap, Serial GC, four active processors, and C1-only compilation. The server sent chunks at view distance four and ran separately with a 768 MiB heap cap.

| Client heap cap | Peak client working set | Sampled peak client private bytes | Client runtime |
| --- | ---: | ---: | ---: |
| 768 MiB | 1011 MiB | 2039 MiB | 65.2 s |
| 512 MiB | 1022 MiB | 1973 MiB | 76.3 s |
| 384 MiB | 1026 MiB | 1808 MiB | 72.1 s |

Each row is one successful launch. The smaller cap reduced private bytes in this comparison, while the measured peak resident memory was about 1 GiB in all three runs. Start at 768 MiB for this test when startup time matters. 384 MiB was the lowest cap tried and passed once. It is an experiment for this fixture, with no measured reduction in peak physical memory. For a different mod, world or renderer, determine the budget again.

A later validation of the reusable Windows runner repeated the EchoSight scenario at 512 MiB. It passed with a 1082 MiB peak working set and 1940.3 MiB peak private commit. The run took 92.28 seconds. This repeat demonstrates why a single run cannot establish a small memory or timing difference. The earlier table used sampled private bytes, so keep its values separate from the runner's peak commit counter.
