# Stateful scenarios from mod sessions

## Inventory and merchant state

- Capture container identity, active menu, world/session, selected offer or slot, and expected cursor/stack state. Distinguish menu slot IDs from player inventory indices. For double chests use a canonical identity for both halves. Test stale or replaced containers, unload/reload, reconnect, and switching menus while a reply is pending.
- Late initial offers can make an effective control appear dead. Exercise an empty initial list followed by an update, switching offer or merchant before the reply, responses from another merchant, and reopening. Resolve the selected offer on click and attribute responses only to the active request and context.
- For workflows moving items, keep preview/planning pure and revalidate current state when executing. For multi-step moves wait for the targeted acknowledgement/state before the next action. Check timeout/rejection, full inventory, occupied cursor, partial changes, disconnect, and safe recovery with stack conservation. Gate unavailable actions in both the preview and executor.
- For a distance-triggered effect or cache, test boundary oscillation, fast movement, teleport and unload. If repeated enter/exit work is the observed issue, consider distinct activation and retention thresholds and verify eviction and bounded growth.

## Events and configuration

- For independent displays sharing input, keep events needed by any enabled consumer, then filter per renderer. A badge visibility setting can change the draw alone while retaining the cluster. Feed demo events into preview state instead of the gameplay tracker.
- For bounded queues exercise overflow with a priority event following lower-priority spam. For long-lived events reload the filter while they are active and test eviction at capacity. Assert surviving events, ordering and expiry.
- Keep identifiers stable across reloads. Check fixture values against actual serialized keys, including enum spelling. For styled player names, inspect nested components for shared mutable descendants and confirm the original server component stays intact after decoration.

## Gameplay acceptance

- Drive real input and check the full action sequence. A cooldown example from Sekira is action → overlay → early second request rejected by the server → standard melee still works → action usable after expiry. Pair visual feedback with a server-side assertion where possible.
- Use a dedicated loopback server when multiplayer authority or timing matters. For external integrations test parsing, cache expiry, empty/stale responses and failure propagation offline, then report whether live services were exercised.
