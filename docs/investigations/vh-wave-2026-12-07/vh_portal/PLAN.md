# VH change 5: wait at the open portal, as players do

## Evidence

- A Teleportation Portal (31011) opens at one of six fixed spots (`PortalLocations`; five of them are ledges at z 44–53). Its keeper or elites step out 10 s later (`npc_vh_teleportation_portal`: EVENT_SUMMON_KEEPER_OR_GUARDIAN / EVENT_SUMMON_ELITES at 10 s), within 2 yd of the portal.
- Players run to the portal in those 10 s and fight whatever comes out of it there. Fought at the portal, nothing walks to the seal.
- The bots waited in the middle (the wave item's hold) until something attackable was in range. The invaders then walked their waypoints to the seal, and the leader chased them nearest-first.
- So far 4 runs broke the seal over the event, which ended them (see vh_door/PLAN.md).
- The user pointed this out from the replay of xevozz realm 6.

## Change

- Route token `await=<entry,...>` on a wave item. With none of the wave there, the leader walks to the nearest live creature of these entries within the item's radius, instead of to the hold, and waits within 4 yd of it.
- Out of combat the group follows the leader. It is held only during pulls and released in combat.
- VH: `await=31011` on the wave line (item 91).
- Code: `DungeonRouteMgr.h/.cpp` (parse) and `DungeonRunActions.cpp` (the "waves with none in the room" branch).
- `playerbots-await.diff` also contains change 1 (attack at melee range).
- Binary: ws-vh-portal (sha 0c0db2cf…), which contains changes 1 and 5 but **not** change 4 (seal-invader trigger, ws-vh-seal).
- Route: vh_door's route (seal item 89, Xevozz rim) plus `await=31011`.

## Metrics

- Invader-seconds at the seal per run, seal breaches and kills, compared with vh_door.
- Per portal: where the group was when the keeper or elites stepped out (distance to the portal), and whether any invader reached the seal.
- Deaths on ledges: falls (fall_detect) and line of sight from the healer.

## Risks

- The group is still drinking when the portal opens. The wait gate runs before this branch, so it would not move.
- A ledge portal at z 53 needs a path. The trace logs "awaited at … dist=" so it can be checked.
- If the elites do not aggro on sight at the portal, the wave item's hold would lead the group back to the middle to pull them.
