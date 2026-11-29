# Capture recovery

## Capture order

Use a fresh output directory or run-specific filenames. Confirm the client has entered the intended world and its graphical framebuffer has the expected dimensions. Record the case name, build, renderer, GUI scale, camera and scenario state so failed shots can be reproduced.

1. Prepare the world or menu data. Open or trigger the feature with the existing harness. Wait for the client-side screen and its data, including any server-supplied inventory or offers.
2. Wait for a rendered frame after the state change. For a settled UI shot wait for transitions to finish. For an animation, arm capture before the trigger and index frames against actual onset or render progress. Read back representative early, middle and late frames.
3. Wait for the save to complete, then check the actual output directory. Decode and inspect a probe PNG before scheduling a full batch. Screenshots may be written into a `screenshots/` subdirectory of the supplied game or capture directory.

## Failures observed in practice

| What you see | First checks and recovery |
| --- | --- |
| The expected file is missing | Confirm the live game directory, capture API destination, save callback and filename. Check subdirectories and compare output with the names expected for this run. A bridge acknowledgement may only mean the request was queued. |
| The PNG shows the world while the expected screen is absent | Confirm the fixture still has the required block, entity or item. Check the server action and wait for the expected client screen and content. A burst that starts when the command is submitted can run before the menu opens. |
| A menu preview or entity layer is missing | Capture the final composited client frame. A panel texture or intermediate render target can omit entities or overlays drawn in another pass. Compare the final PNG with what the active client shows. |
| Window resize is followed by `swapchain out of date` or `VK_ERROR_DEVICE_LOST` | Review the client log and exit stage. Retry one probe with the window size set at startup and avoid resize or fullscreen changes during capture. The timing makes resize a suspect. If the failure persists, isolate the renderer or driver separately before continuing the batch. Report any changed backend. |
| Desktop, title screen, black frame or unrelated window in the file | Confirm the capture target, world readiness and renderer. Prefer the in-game screenshot path over global desktop grabs. Use an isolated graphical session for keyboard or pointer automation when the user's input must be left alone. |
| Projectile looks oversized, tiny or missing | Inspect a short frame sequence and change the viewing angle or distance. Use slowed motion as a diagnostic aid if necessary. Recapture public frames with production behavior and check the render size there. |

The menu timing and frame-composition cases come from Floatory playtests. The resize failure occurred in an Offers+ gallery run before its expected files were verified. Use the symptoms to choose a small probe before repeating a gallery batch.

For technical comparisons, record a runtime assertion or probe alongside the screenshots when the visual result has multiple possible causes. For example, a light seen near glass may have traveled around its edges. Capture in a controlled fixture and sample the intended path before using the image as evidence of transmission.
