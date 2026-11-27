---
name: minecraft-mod-ui
description: Add, improve or audit Minecraft Java Edition HUDs, inventory screens, settings, themes and animations. Use for scaling and clipping, draw order, native widget interactions, hitboxes, GUI integration, or visual acceptance in game.
---

# Minecraft Mod UI

- Start from the existing screen and specific player flow. Identify affected screen families, themes, modes and interactions in code. For a requested preview, show the direction before editing. For narrow fixes preserve existing layout, controls and behaviors outside the requested change.
- Inspect vanilla screen geometry and the current mod's draw and input paths. Distinguish screen, GUI-scaled, panel-local and transformed coordinates. Use the same effective transform, bounds and clipping for the rendered control, hit target, hover and tooltip. For spatial panels attach controls to the owning panel if they should move with it.
- Keep each element's layout ownership explicit. Use separate bounds for labels, status text, controls and grids with separate behavior. Measure with the actual font and translated labels. Include backdrop, border, selected/hovered state and any independently drawn sprites when fitting the viewport.
- Compute viewport fit from stable layout geometry. Animate the display transform from the current state, preserving continuity across open/close/reopen, hover transition and resize. Exercise interrupted transitions. Verify motion with frame samples or a recording, and visually inspect the final state in-game.
- Share the renderer or layout rules between editor preview and gameplay when appropriate. Keep sample state isolated from gameplay. Verify live controls, save/reopen, old config, native key conflicts and off/default states.
- Run a narrow matrix that covers the affected variants. For a redesign across an entire mod, inventory the full set of themes, screens and modes, verify each, and cross the dimensions at the combinations most likely to fail. Exercise click/drag/focus and relevant vanilla behavior in the same runs.

Read [Real screen regressions](references/screen-regressions.md) for container, HUD, settings and animation fixtures. Use `minecraft-mod-testing` for real-client execution and capture.

Use a graphical Client GameTest on Xvfb if CI has no physical display. Measure pure layout rules separately when helpful. A renderless launcher cannot provide final screenshots or prove visual acceptance.
