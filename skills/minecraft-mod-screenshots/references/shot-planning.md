# Shot planning

| Frame | Stage the subject | Player skin |
| --- | --- | --- |
| HUD or settings | Trigger a representative event or fill the UI with believable data. Move the pointer away unless a hover or tooltip is the point. Keep the HUD layers needed to understand the feature. | Skip a separate skin unless a visible hand, avatar or player preview shows the feature. |
| Inventory or menu | Use recognizable items, meaningful counts and empty space. Frame the complete menu, including controls and the player's inventory when relevant. | The default skin is fine for an incidental preview. Choose a deliberate skin when appearance, equipment or the player preview is the subject. |
| Item, held model or action | Start with a readable close or three-quarter view. For attacks, trails or projectiles, separate the effect from the caster and background. Include a second view when one angle hides the behavior. | A custom skin is optional when the item or effect carries the shot. Use one when the actor is prominent in the lead image and a consistent appearance improves the set. |
| Armor, cosmetics, emotes or player poses | Use a third-person or second-client view. Check front, back or side views as needed to show the relevant layers and silhouette. | Use the requested skin or a neutral fixture. A specific custom skin is required when the feature demonstrates that skin, custom-skin compatibility, or a named character. |
| Blocks, terrain or lighting | Show the feature at readable scale with a few blocks or a familiar surface for context. For lighting and renderer comparisons, use the same scene, camera, time, exposure and settings. | Skip. Include an actor only when its presence demonstrates scale or the feature. |

## Camera and lighting

- Check the lead shot at thumbnail size. Move the camera closer or simplify the scene if the feature disappears. Use moderate FOV and keep items, entities and labels away from the distorted edges. Avoid aiming directly along a projectile's path if foreshortening obscures its size or motion.
- Use clear, even lighting for texture and UI shots. For lighting features, pick a surface and background that reveal both the lit area and nearby falloff. Use matching exposures for before and after. Keep weather, time and scene state fixed when they are outside the comparison.
- Hide chat, debug overlays, notifications, name tags and unrelated HUD when they distract or contain private data. Verify HUD hiding against the actual feature. The same toggle can also hide the mod overlay or held item. For UI shots, check the final frame for selection, tooltip, cursor, clipping and legibility.
- Favor the normal player-visible render path. Add a showcase shader or resource pack when it serves the shot and disclose its contribution. Use the stock or requested renderer for evidence of the mod's own appearance.

## When a custom skin matters

1. Use a supplied or authorized skin, or a redistributable asset for a public gallery. Reuse it across related portraits. A dev profile or offline test player may resolve to a default skin, so use the project's supported local capture fixture when the exact appearance matters. Do not change the user's account skin to stage a shot.
2. Check that the chosen texture loaded and the model uses the intended slim or classic arms. Verify visible face, sleeves, outer layers, armor and cape in a test frame. Select contrasting clothing when it helps distinguish the hand, accessory or held item from the background.
3. If a required skin is unavailable, complete the other shots and report the affected frame. An optional skin can fall back to a neutral default, an equipment close-up or a view that keeps the player out of frame. Keep fixture assets and overrides in the capture profile.
