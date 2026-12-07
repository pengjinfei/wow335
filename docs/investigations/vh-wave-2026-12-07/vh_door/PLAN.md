# VH change 3: invaders at the seal first

## Evidence

The seal (`_gateHealth` 100) loses 1 point per 3 s for every invader alive at it (spell 58040, aura script `spell_destroy_door_seal_aura`). It never heals during the event. At 0, `InstanceCleanup()` resets the event: the portal, trash and bosses are despawned (Cyanigosa included) and Sinclari has to be spoken to again. The route treats that gossip as done, so the group waits in the middle until the run is called off.

The breach times match the model "drain stops when the invader dies":

| Run | Invader-seconds at the seal | Points lost | Then | Breach predicted | Breach observed |
|---|---|---|---|---|---|
| xevozz realm 6 | 242 | 81 | 2 more invaders from 998 s | about 1030 s | 1036 s, during Cyanigosa at 41% |
| pull-near realm 7 | 288 | 96 | 3 more invaders at 897 s | about 901 s | about 900 s |

- Breaches so far: baseline lane 5, pull-near realm 7, and xevozz realms 1 and 6. That is 4 of the 6 aborted runs.
- `violet_hold_trashAI::ClearDoorSealAura` is never called (dead code).
- Invaders lived 23–73 s at the seal. The leader fights the nearest member of a wave, Portal Keepers first. The seal is 47 yd from the middle, so its invaders were always last.

## Change (route only)

- Add `summoned 89 1845.6 800.7 44.1 radius=20 repeat=1 entry=<all wave trash>`.
  - It is placed before the Portal Keeper item, so any invader within 20 yd of the seal is fought first.
  - It has no hold, so the idle point stays the middle.
- Kept from change 2: Xevozz at the east rim. That change is still unexercised, because no Xevozz appeared in 8 runs.
- Same binary: ws-vh-pullnear, sha 09671e58…, with change 1 (Cyanigosa engaged; 6/6 in the xevozz batch).

## Metrics

- Per run:
  - invader-seconds at the seal (first sample casting 58040 → death)
  - breaches
  - kills
- Portal Keeper lifetime, to check that the extra trips to the seal do not let the keepers' portals spawn more.
- Xevozz fights, if any: merge time and volley damage.

## Risks

- The leader runs back and forth between the seal and the portals. The keepers live longer and send more invaders.
- The pull position for item 89 is the node 20 yd behind progress. That is node 46 (1854, 804, 44), beside the seal.
- The Portal Keeper item is pushed down in priority only while an invader is at the seal.
