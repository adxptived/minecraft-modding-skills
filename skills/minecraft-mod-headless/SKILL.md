---
name: minecraft-mod-headless
description: Run Minecraft Java Edition mod checks without a physical display or player input. Use for CI, server and client GameTests, Xvfb, HeadlessMc, pre-launch mixin audits, or building a test-only mod or harness.
---

# Minecraft Mod Headless Testing

Choose the smallest runtime that exercises the actual acceptance criterion.

| Requirement | Runtime | Evidence |
| --- | --- | --- |
| Rules, config, queues, geometry math | JVM tests or a scenario harness | Assertions and report, optionally with Minecraft registries bootstrapped |
| Loader or mixin applicability before graphics | Test-only pre-launch audit | Expected targets loaded, no relevant transform errors, explicit completion |
| Server gameplay, saves, mod networking | Server GameTest or disposable dedicated server | World state, tick assertions, authoritative responses |
| Client lifecycle or protocol without graphics | Compatible HeadlessMc run or project-specific client harness | Assertion or trace from the actual exercised lifecycle |
| GUI, screenshots, live click/drag in CI | Real graphical client on a virtual display | Rendered images and client GameTest or fixture interaction results |
| Driver-specific shader, GPU performance, real audio | Representative graphical/audio environment | Evidence from the requested backend, hardware or audio path |

- Inspect the wrapper and Gradle tasks, loader, version, test source sets, and CI first. Reuse the project's harness. Java AWT headless settings affect AWT and do not remove Minecraft's native renderer requirement. Dedicated-server `nogui` disables the server administration GUI.
- Put hooks or fixtures in a test source set or separate test mod with its own metadata and opt-in launch. Validate the exact target and Java. Keep fixtures, worlds, settings and credentials outside the release JAR. Confirm Minecraft server EULA acceptance wherever the run requires it.
- Poll readiness using game state or the test harness. Enforce a deadline, preserve the first failure and require explicit results for the expected tests. A green launcher exit can mean zero tests ran. Verify the gate fails for a deliberately failing assertion in a disposable fixture.
- Report which runtime was used, which features were exercised and where the logs/results are. Hand visual or graphics-specific checks to `minecraft-mod-testing` and hardware measurements to `minecraft-mod-profiling`.

Read [Fabric harnesses](references/fabric-harnesses.md) for rule tests, pre-launch mixin audit and server fixtures. Read [Client CI](references/client-ci.md) for HeadlessMc, graphical CI and diagnosis.
