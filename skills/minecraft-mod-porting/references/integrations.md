# Integration checks

## Alternate renderers

- Separate loader rejection from an actual render failure. A `breaks` constraint can stop launch before any code runs. Removing the constraint is a metadata change. Verify that the effect reaches the alternate pipeline.
- Vanilla terrain mixins may never see Sodium terrain quads. Map the route through the version's chunk snapshot, block renderer and vertex/color/lightmap path. Isolate optional types and hooks so they are resolved only in the matching environment.
- Run a controlled scene with vanilla, Sodium, Sodium + Iris without a pack, and the requested pack enabled where applicable. Hold camera, world, light sources and graphics settings fixed. Exercise resource reload and rerender as relevant. Document intentional fallback when shader resources replace required hooks.
- For glass/light effects use controlled sources, clear/tinted/colored blocks and panes, near/far probes, and dynamic versus placed light. Light traveling around an edge can mimic transmission in a screenshot. A numerical light-field probe can distinguish the paths. Recheck the exact final JAR with every stack used in the compatibility claim.

## Inventory overlays

- Check the base mod, each affected overlay, and realistic combined profiles. Use exact supported versions and use separate profiles for alternatives where appropriate. Record required dependencies as well as the target integrations.
- With JEI/REI validate hover and recipe shortcuts over transformed slots, search focus, mouse wheel and exclusion areas. With sorter/toolbars check alignment to the owning inventory, click-through, localization and compact layouts.
- Exercise actual item pickup, drag/quick move where relevant, return, stack counts and cursor clearing. Confirm the base containers remain usable when the optional mod is absent.
