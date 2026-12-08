# vh_awaitfollow FINDINGS (2026-12-08)

One variable over vh_keeperback/vh_keeperback2: the route hold at the middle is released while the leader awaits
a portal (DungeonRunActions.cpp `AwaitedCreature`, hold condition `&& !awaiting`). Binary ws-vh-awaitfollow bed8b4cc….

- 8/8 kills, 3 deaths, 2 counted as spawn-kills. Baseline vh_keeperback + vh_keeperback2: 16/16, 3 deaths.
- Changed segment (tank out of combat within 10 yd of an edge portal, a member beyond 30 yd of the tank;
  /private/tmp/vh_spread.py): vh_keeperback 56 spans / 153 s, longest 14 s; vh_keeperback2 58 / 184 s, longest 19 s;
  vh_awaitfollow 42 / 87 s, longest 5 s. The release works; the remaining spans are walking time.
- Medians do not show it (others->tank while awaiting 11.4 / 10.3 / 11.8 yd; others->portal at spawn 16.4 / 16.5 yd):
  most of the time the group already followed, and MoveFromPortal holds casters at 16 yd by design.
- Keeper on portal, tank <=6 yd: 82% (79%).

## Deaths (replays vh-awaitfollow-realm3/4/7.html)

- realm3 38 s priest (first portal, south ledge): following the tank onto the ledge, the priest was 7 yd from the portal
  when two Azure Stalkers (32191, stealthed until they hit) stepped out and hit him for 13.6k in one melee round
  (35.3 s); "await off portal" had him at 19 yd by 38 s, too late. Caused by the change (before, he stayed at the middle).
- realm7 578 s rogue: the keeper (30893) died at the SE portal at ~564 s with the rogue 3.9 yd from it; the group stayed
  "in combat" (tank in_combat=true 562-576 s, no damage), so "portal await" (out of combat only) never fired; the next
  portal opened on the same spot and Mage Slayers (30963 x2, age 1 s) killed him. Pre-existing (rogue on a keeper portal).
- realm4 751 s mage on the south stairs: the tank ran from the middle hold to the SE portal (738-750 s); a Mage Slayer
  pack (30664/30963/30661, age 11 s) walked past him to the casters. Not an await case (the tank left from the hold).

## Not done
- Reflection (Azure Raider 60158, 100%, 5 s, dispel type none): see vh_keeperback2 FINDINGS; next candidate.
