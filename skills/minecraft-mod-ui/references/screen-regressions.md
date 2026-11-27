# Real screen regressions

## Containers and transforms

- Floatory: validate narrow and wide recipe layouts, including the mode where the book replaces inventory. Check the recipe button and opened book separately. In crafting, verify the button's effect follows its visible hitbox while tilted or lifted. Inspect titles and ownership on furnace/smoker/blast furnace, smithing, stonecutter, grindstone, brewing and cartography when shared geometry changes.
- Check player inventory, chest and double chest, shulker and mount variants when changing shared slot style. Compare continuous grid seams, bevel extents and highlights. The vanilla slot backdrop, separate mount chest grid, placeholder icons and entity/map preview can take different rendering paths. Suppress only the sprite layer being replaced.
- Verify brewing slots with actual potion items for clipping and overlap. Compare day/dark and bright noisy backgrounds when adjusting translucency, glow or readability. Use representative localized titles and at least one larger GUI scale.
- For creative animation compare the survival baseline using the same dimensions and GUI scale. Check the full trajectory and opacity, including hover, creative tabs and inventory reopen. Recomputing viewport fit from animated bounds can cause a zoom or rebound even with correct easing.

## HUD and native UI

- Offers+: compare icon and text baselines, full/empty data and every changed density. Keep the merchant's track control clear of result and input slots. Test initial empty offers, click, hide/show editor controls, drag, save and reopen.
- EchoSight: verify ring and subtitles separately and together, with preset, custom and legacy config as relevant. Turning off a count badge should preserve overlap clustering. Real sound validates capture, while sample events validate preview and presentation.
- Tab Highlight: verify native social interaction entries, settings entry, tag edit and key conflicts. When increasing name size check actual row spacing, tab column layout, width/ellipsis and adjacent rows. Test a populated player list and focus/scroll in the settings controls.

## Evidence

- Use a fixed camera, initial window size, GUI scale, locale and deterministic world state for before/after images. A runtime resize preceded a Vulkan device-lost failure in one Offers+ fixture. If it reproduces, start the next run at the intended size and keep the crash evidence.
- A screenshot confirms visible geometry. Check interactivity with clicks, focus, scroll, drag and final state assertions. Use native screenshot capture or an existing client test hook. Restore configuration and remove temporary hooks before the final build.
