# Fabric headless harnesses

## JVM tests and scenarios

- Put pure state transitions in JVM tests. If a codec or item needs registries, use the target version's bootstrap sequence rather than booting the full client. Fabric documents `SharedConstants.tryDetectVersion()` and `Bootstrap.bootStrap()` for the version shown in its guide. Resolve exact names in the target mappings.
- For a regression driven by several updates, build an ordered fixture around a controllable tick clock. Examples include an important event under a flood of low-priority events, filter changes during sustained events, and multiple producers with asserted ordering or no dropped IDs. Exercise invariants and fail with the mismatched state.
- Gradle `JavaExec` harnesses can join `check` when quick and deterministic. Make a failed or unexecuted scenario produce a failing task. If using Java's `assert`, explicitly enable assertions. Prefer test frameworks or explicit assertions that always run.

## Pre-launch mixin audit

- For a client mixin audit without window creation, use a separate test mod and a Fabric `preLaunch` entrypoint through a dedicated Loom run. Trigger it only in the selected test process, after the relevant configs register. Scope expected target classes to the current side and installed mod set.
- Force-load the relevant target classes through the loader. A harness can call `MixinEnvironment.getCurrentEnvironment().audit()` with the appropriate Mixin version. Some force-load errors are logged internally. Inspect targeted audit diagnostics as well as the exit status and completion marker. Confirm the expected mixin configs and target classes were actually seen. A skipped optional mixin should match the profile being tested.
- In an isolated fixture prove the gate with a known valid mixin and a deliberately broken required target or injection. Keep the negative fixture and audit entrypoint outside the normal mod artifact. The audit proves applicability for the loaded targets. To prove the injected behavior, trigger its actual callback in a game test.

## Server GameTest and loopback server

- Use the target Loom/Fabric documentation for `fabricApi.configureTests`. Discover actual task names with `./gradlew tasks --all` or `.\gradlew.bat tasks --all`. Confirm whether the server task is wired into `check` or `build` in this checkout.
- Use server GameTest for deterministic block, entity, inventory and tick assertions. Use a dedicated server bound to loopback with a disposable world for connection lifecycle, deployment side separation and real acknowledgements. Validate cold start, world readiness and shutdown.
- Assert server state and client confirmation for inventory movement, cooldown refusal, menu replacement and reconnect. Keep fixture stage, game tick and failure cause in logs.

References. [Fabric automated testing](https://docs.fabricmc.net/develop/automatic-testing), [Mixin audit implementation](https://github.com/SpongePowered/Mixin/blob/master/src/main/java/org/spongepowered/asm/mixin/transformer/MixinProcessor.java).
