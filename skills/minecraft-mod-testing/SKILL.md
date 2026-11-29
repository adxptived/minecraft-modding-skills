---
name: minecraft-mod-testing
description: Build, launch, and verify Minecraft Java Edition mods in real clients or servers with minimal RAM. Use for mod smoke tests, Fabric or other loader compatibility, HUD and audio regressions, client and server logs, screenshots, or validating version-specific release JARs.
---

# Minecraft Mod Testing

## Choose a test that proves the outcome

Use `minecraft-mod-headless` for JVM or server tests, pre-launch mixin audits, HeadlessMc, or a real client on Xvfb. Use `minecraft-mod-profiling` for FPS, tick or allocation comparisons.

- Read the repository's version matrix, wrapper and existing test or launch scripts. Match each target's Minecraft version, Java, loader and required dependencies. Prefer the repo's Gradle wrapper and available caches. Resolve dependencies normally when an offline build is missing them.
- Run targeted tests and build the relevant targets. For a release check, open each final JAR as an archive and verify the loader metadata, game version range, dependencies and expected resources. Verify the exact artifact in an isolated loader profile. A dev run is useful for debugging, and packaged-JAR validation catches packaging and remapping errors.
- Pick the smallest real runtime needed. Use the main menu for menu-only fixes, a single client in a disposable flat world for local HUD checks, and a separate loopback server when network behavior matters. Launch target version processes sequentially. If several targets build and only one is playtested, report that scope explicitly.
- Keep test mods, settings, resource packs, logs and saves in a separate game directory. Reuse its downloaded libraries and assets. Leave the player's launcher profiles, mods, saves and input alone unless the user asks to use them. Cleanly stop only the processes started for the task.
- Read [Runtime scenarios](references/runtime-scenarios.md) for test controls, reliable readiness checks, Windows desktop isolation and what to capture when a run fails.

## Low-memory client by default

For a short client smoke with one lightweight mod, try **`-Xms256M -Xmx768M`** first. Read [Low-memory runtime](references/low-memory.md) for the lower-memory ladder, the Windows run recorder and troubleshooting. Choose a different starting point for world generation, large modpacks, shader tests, or when the repo has a measured budget. Apply the cap to the Minecraft JVM and verify its effective flags. Gradle, a standalone server, and the game client each have their own memory budgets.

## Test the feature in context

- Confirm the exact mod/version loaded in the log, then observe the target screen or world and exercise the feature. An open process or a menu does not establish in-world behavior. Inspect `latest.log`, the launcher output and crash reports for relevant failures.
- For HUD controls, exercise each toggle state, tooltips and clipping at a narrow window or larger GUI scale, and save/reopen. Compare a representative old config with a fresh one when defaults change. For a HUD shared with subtitles, verify shared settings and independent settings, built-in presets, and custom presets when they are affected.
- For sound-driven HUDs, start with a controlled sound from a known position and add overlapping sounds, repeats, elevation, and filtered events only as needed. Use real game playback to verify capture and audibility. Use the editor preview as a separate check of appearance and configuration. Read [HUD and capture checks](references/hud-and-capture.md) for concrete EchoSight scenarios.
- For rendering or compatibility checks, compare the same scene and camera with each required mod combination. Record versions and use in-game screenshots or a runtime assertion for evidence. For screenshot deliverables, use the game's screenshot API or key and inspect the resulting PNG at the intended GUI scale.

Use `minecraft-mod-screenshots` when the deliverable is a curated gallery, README image set, or feature showcase.

Report the exact version, loader, Java and artifact for each target. Say how far the run got: built, client loaded, world entered, or feature scenario passed. Link the logs and captures that support that result. A startup log establishes loading, and a screenshot establishes what was rendered at the captured moment. Use assertions or direct observation for behavior that a single image cannot prove. When memory is part of the task, include the client heap cap, peak resident memory and any separate server measurement.
