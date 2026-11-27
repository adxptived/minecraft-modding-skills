# Client CI

## Graphical game under a virtual display

When the project exposes Fabric's `runClientGameTest` and has the Linux renderer dependencies, an example invocation is:

```sh
xvfb-run -a -s "-screen 0 1280x720x24" ./gradlew --no-daemon runClientGameTest
```

- Match the initial game window size, GUI scale and display. Xvfb supplies an X display. The game still needs a compatible OpenGL or Vulkan implementation. For software rendering, verify the active Mesa driver and record it. A software render confirms the path exercised in that environment. Hardware FPS and GPU-specific shader acceptance need the target environment.
- Check whether the repo already wraps Xvfb or enables Loom's `useXVFB` on a production client task. Use one display wrapper. For packaged-artifact checks use the repository's production run or a disposable profile holding the exact JAR.
- Distinguish an init crash from a scenario failure. Save renderer initialization and device logs. If resize precedes a swapchain or device-lost error, rerun at a fixed initial size. Preserve the failed run's evidence.
- If a headless environment has no usable graphical backend, use the lower-layer checks that fit and list the visual paths pending. A Windows isolated desktop can avoid foreground mouse interference but still runs a graphical client.

## HeadlessMc or a test-only client mod

- HeadlessMc is a launcher. Its documented `launch --headless <version>` mode instruments LWJGL to skip rendering. HMC-Specifics or a project test mod can add version-specific control and assertions. Check support in the chosen HeadlessMc release for the exact game, loader, JVM and renderer generation before selecting this route.
- Confirm the installed release's launch syntax and set explicit runtime and disposable profile paths. Pin launcher and test-mod versions in CI. Use legitimate launch credentials only where required and supported. Keep authentication, launcher account directories and arguments containing credentials out of artifacts.
- Start with a minimal, known-good profile and prove the required action. Loader initialization, client lifecycle, packet and state assertions may work in a renderless run. Use a graphical run for screenshot, actual render and input acceptance, and a suitable audio environment for audibility.

## CI evidence

- Keep cheap tests on the normal build path. Run the relevant heavy jobs independently with job and scenario time limits. Keep per-target game directories and output paths separate, even when reusing dependency caches.
- Preserve the Gradle exit through shell logging or pipelines. Require the expected test count or fixture marker and unexpected-error checks. Upload sanitized test reports, logs and captures even on failure. Missing reports from a required scenario should fail its gate.
- Seed reproducible data and assert real state before writing the final result. For visual artifacts inspect the pixels. For input assertions confirm the item, screen or config actually changed. Leave fixtures and credentials out of distribution.

References. [Fabric client GameTests and CI](https://docs.fabricmc.net/develop/automatic-testing), [HeadlessMc launch modes](https://headlesshq.github.io/headlessmc/launch/), [HMC-Specifics](https://headlesshq.github.io/headlessmc/specifics/).
