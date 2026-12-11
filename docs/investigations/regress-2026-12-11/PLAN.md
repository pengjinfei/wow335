# Cross-dungeon regression 2026-12-11 (before merging backlog/hor)

Authorised by the user 2026-12-11: once al219b passes, run the cross-dungeon regression.

## What is under test (ws-regress-1211, sha f16cc409…)

Shared changes on backlog/hor, all uncommitted:
- core `PathGenerator::BuildPointPath`: a smooth path that collapses to one point across a polygon border (start and end
  within 4 yd) is kept as a two-point path instead of "no path". It flagged Falric/Marwyn unreachable with the tank in
  melee range: 10 s of evaded hits and a third of their health back every 2 s (hor ah219 realm 8 wipe, ak219 3 flags,
  al219 0).
- playerbots `CastDivineShieldAction::isUseful`: no Divine Shield for a grouped tank; `TankPaladinStrategy` adds critical
  health -> Divine Protection.
- playerbots `AoeHealValues`: group heals count members within HealDistance, not sight distance.
- playerbots `DungeonRunAdvanceAction`: route gossip within the core's INTERACTION_DISTANCE (was 4 yd centre to centre).
- raidtest `AttemptRunner`: creature kills reset the route stall clock.
- The HoR strategy (map 668 only).

The two diagnostics run in ak219-al219b are reverted (patches in hor-run-2026-12-09/diag-*.patch); comments wrapped.

## Plan

Two runs of each full-run scenario this machine has history for (13; Pit of Saron left out, its code is on home-mbp),
each on a realm that already ran it (a new realm means new characters). Four calls, wait for all lanes:

| call | plan |
|---|---|
| r1 | 1:vh 2:uk 3:an 4:gd 5:fos 6:nexus 7:hos 8:hol |
| r2 | 1:vh 2:an 3:uk 4:fos 5:gd 6:ak 7:cos 8:toc |
| r3 | 1:up 2:dtk 3:dtk 4:up 5:ak 6:nexus 7:hos 8:hol |
| r4 | 6:cos 7:toc |

## Metrics

Kills and deaths per dungeon against its last recorded results; every wipe and death traced (wipe_trace.py, then the
replay) to decide whether a shared change is involved. Pathing: chase-related stalls, a boss healing to full under its
tank. Two runs per dungeon only catch a gross regression.
