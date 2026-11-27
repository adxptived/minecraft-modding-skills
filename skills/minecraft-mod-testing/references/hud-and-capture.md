# HUD and capture checks

Use these scenarios when the task concerns visualizing Minecraft sounds. Pick the cases relevant to the change and start with an isolated profile. Prefer the repository's existing client test scripts or Fabric Client GameTest for repeatability. On Windows, a Java argfile is useful for long cached classpaths. Avoid sending input to the user's active window.

## Target matrix

For EchoSight, the four build lines in the original test were Minecraft 1.21.11 on Java 21, and 26.1–26.1.2, 26.2, and 26.3 on Java 25. Recheck each target against the current checkout. In a multi-target Loom build, use the remapped artifact where the build requires remapping and the production JAR on unobfuscated lines. Match the installed JAR to the target, and confirm the loaded mod version in the client log.

## EchoSight scenarios

- Put the listener in a known orientation in a quiet, flat test world. Trigger an audible sound to the left, right, above, and below using coordinates relative to the player. For instance, in an authorized local test world run `/execute at TestPlayer run playsound minecraft:entity.creeper.primed hostile TestPlayer ~-5 ~4 ~7 1 1`. Replace `TestPlayer` with the test client's name. Wait for the HUD event to reach the client before asserting or capturing it.
- Trigger two different sounds with almost the same bearing, then capture the ring with its `+N` count enabled and disabled. Check that the remaining marker stays visible at its original bearing. Compare separate elevation arrows when the sources are nearly vertical.
- Use the **All** sound preset to test the explicit **Hide footsteps** switch. Send a known step, a chest sound and a hostile sound. Check both displays with shared filters, then hide the step on one display only and verify the other still receives it. Reset any per-event override for the baseline and add an explicit override when checking precedence.
- Compare the subtitle panel with individual rows and a shared backdrop. Exercise a repeated sound separately from overlapping ring markers. At a larger GUI scale, check scrolling, text clipping, action buttons and in-game previews. Restart the game when persistent settings are part of the acceptance criteria.
- For release gallery captures, use the packaged JAR, set consistent camera and GUI scale, wait for chunks and transient UI to settle, and export original PNGs through the game. Verify whether the result includes the intended indicator, setting and skin. Keep any capture-only skin pack, scripted fixture and test profile out of the release JAR. Check the destination's current image constraints if the user asks for publish-ready files.

[Fabric testing documentation](https://docs.fabricmc.net/develop/automatic-testing) and [Fabric production run tasks](https://docs.fabricmc.net/develop/loom/production-run-tasks).
