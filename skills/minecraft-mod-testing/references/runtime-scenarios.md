# Runtime scenarios

## Drive the test through real game state

1. Prefer existing client/server GameTests, a repo-local playtest bridge or a test key hook. Read the available Gradle tasks and fixture commands before invoking them. The Floatory bridge, for example, can change screens and settings and dump layout geometry. It is specific to that repo.
2. Give the run a unique output path. Confirm loader, game, dependencies and exact packaged JAR hash. Wait for readiness at the relevant level. A world scenario needs world/player readiness, the expected position and loaded chunks. A container scenario also needs the expected open menu and its data. Poll actual readiness with a timeout.
3. Seed the smallest deterministic fixture. For layout tests specify GUI scale, language, initial resolution and world lighting. For inventory checks seed item counts and assert slot, cursor and container state after pickup and return. For timing-sensitive tests include an authoritative acknowledgement or a runtime trace.
4. Emit a success marker after assertions and required captures finish. Check the per-scenario outcomes even if the process or Gradle task exits successfully. Validate image contents separately. Preserve evidence from failed runs when retrying.
5. Keep fixture code out of distribution. Prefer a separate test mod or source set. If a temporary hook was needed, restore code and persisted config, build again, and confirm the final JAR has no test entrypoint or control bridge. Retest the final artifact for the claimed behavior.

## Windows input isolation

- When the player needs to keep using the mouse, use in-game test hooks or a dedicated Windows desktop with a supported fixture. A project-local launcher can create a separate Windows desktop and start the game there. Verify that the game and automation target that desktop.
- Use native game screenshot capture in an isolated desktop. Foreground screen capture and injected desktop input require the correct target session. If the environment cannot provide it, continue with permitted fixtures and record which interactions could not be verified.

## Classify failures before retrying

| Symptom | Evidence and next check |
| --- | --- |
| Build exits early | Read the first causal exception and check wrapper/daemon JVM and dependency resolution. |
| Fabric rejects a mod or dependency | Inspect the exact loaded metadata and the test profile's full mod set. |
| Menu loads, scenario times out | Check readiness and the fixture's last completed step. Save client log, server log where applicable and the exact failed assertion. |
| Process exits successfully but report is missing | Verify that the test entrypoint ran and the expected scenarios executed. Preserve the underlying Gradle/client exit when piping output. |
| Mixin application fails | Compare the exact target method, owner and descriptor against the JAR loaded by this run. |
| GPU device lost or black capture | Save renderer logs. Test once at the desired initial window size, holding graphics settings fixed. Consider runtime resize as a candidate if it preceded the failure. |
| UI is visible but interaction is wrong | Compare actual click/hover geometry with the screenshot. Check consumption, state mutation and save/reopen. |

Report built, loader initialized, world entered and scenario passed separately per target. Claim only the run stages and combinations supported by evidence.
