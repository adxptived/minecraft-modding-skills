---
name: minecraft-mod-development
description: Implement, debug, audit, or optimize Minecraft Java Edition mod behavior. Use for gameplay, menus and inventory state, client/server lifecycle, config, event queues, performance, or choosing Fabric hooks and mixins.
---

# Minecraft Mod Development

## Locate the behavior

- Read the project's instructions, wrapper, build targets, loader metadata and source sets. Trace the normal entry point from event, key, screen, tick, packet or entrypoint to the actual state change. Check client/common boundaries and whether the server owns the result.
- For a regression record the game and mod versions, trigger, expected result, observed result and reproducible fixture. Keep intentional behavior documented. In an audit, identify the code path, impact, reproducer and acceptance check. Mark hypotheses separately and prioritize by observed impact.
- Prefer a supported loader or vanilla hook when it preserves semantics. For a mixin inspect the exact target source or bytecode, owner, descriptor, invocation, locals and execution side. Compare inherited methods with declarations on the target class before adding a shadow. For native screens prefer extending the existing screen and bindings where practical. Test optional integration both present and absent.

## Preserve state and recoverability

- Keep rules, planning and state transitions independently testable. Keep Minecraft/loader objects at the boundary where a pure rule can operate on a stable snapshot. Send state mutations through the correct game thread and authority. For server-owned actions validate ownership, conditions and cooldown on the server. Exercise rejection, retry and a second successful action.
- For screen callbacks that consume offers or slots supplied asynchronously, resolve current values at action time. Invalidate stale work on screen replacement, disconnect and dimension/world change as appropriate. For game-state caches, define identity, freshness, and invalidation explicitly.
- Preserve existing config meaning. Test legacy, missing and malformed values, defaults, save/reopen and localization keys when affected. If a user can edit or reload a config while an event is active, check both new events and state retained across that change.
- Keep work bounded on tick, frame and network callbacks. Use the same fixture and settings for baseline and candidate, measure the affected workload, and compare relevant counters, frame or tick times. Keep startup separate from steady-state. Validate behavior with the optimization enabled.

Read [Stateful scenarios](references/stateful-scenarios.md) for inventory actions, bounded event queues and gameplay acceptance. Use `minecraft-mod-headless` for fast game-aware assertions and `minecraft-mod-testing` for full runtime evidence. Use `minecraft-mod-ui` for layout or input and `minecraft-mod-profiling` for measured performance work.
