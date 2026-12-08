# vh_awaitfollow

One variable over vh_keeperback / vh_keeperback2: while the leader awaits a portal
(waves item `await=31011`, no target), the route hold at the middle (1892.3,805.7)
is released (`ReleaseGroup`: -stay,+follow), so the group follows the tank to the portal
instead of staying 16-60 yd away with `stay`.

- Code: DungeonRunActions.cpp `AwaitedCreature` helper; hold condition gets `&& !awaiting`.
- Binary ws-vh-awaitfollow bed8b4cc... (also contains core Spell.cpp rez and VHTriggers keeper-back).
- Baseline: vh_keeperback + vh_keeperback2, 16/16 kills, 3 deaths; others' median distance to the
  portal at wave spawn (tank within 10 yd) 21.0 / 16.4 yd, share >25 yd 40% / 21%.
- Metrics: that distance (expect lower); deaths while drinking/away from group; spawn-kills
  (risk: casters now closer to a fresh portal: MoveFromPortal standoff must still hold);
  Keeper on portal: tank <=6 yd share (79%).
- Risk: shared route layer (hold release while awaiting). Only items with `await=` are affected.
