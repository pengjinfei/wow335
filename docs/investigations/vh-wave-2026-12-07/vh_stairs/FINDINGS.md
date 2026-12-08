# vh_stairs + vh_stairs2 — FINDINGS

Binary `ws-vh-stairs` 4db096b9…: vh_awaitside plus ring points up to 10 yd below the portal always (PLAN.md). Same
inputs in both batches.

| | kills | deaths | fresh-invader deaths (≥2 sources ≤7 s old) | non-tanks within 12 yd at a wave spawn, all portals | south ledge portal |
|---|---|---|---|---|---|
| vh_pullend2 | 8/8 | 1 | 1 | 46/126 = 0.37 | 11/15 = 0.73 |
| vh_pullend2b | 8/8 | 6 | 3 | 37/121 = 0.31 | 9/16 = 0.56 |
| vh_awaitside | 7/8 | 8 | 4 | 50/156 = 0.32 | 23/30 = 0.77 |
| vh_stairs | 8/8 | 0 | 0 | 33/131 = 0.25 | 10/27 = 0.37 |
| vh_stairs2 | 7/8 (1 abort) | 2 | 2 | 39/145 = 0.27 | 5/15 = 0.33 |

The south ledge exposure halved (the change's target); the other portals did not move. 16 runs: 15 kills, 2 deaths.

## vh_stairs2 deaths: the rogue on the portal
- realm 3, 706 s, (1929.75, 758.24): 2 yd from the south-east portal (1927.61, 758.44).
- realm 4, 830 s, (1932.42, 800.92): 4 yd from the east portal (1936.07, 803.20).
Melee standing on the portal at the wave; outside the off-portal rule (it moves healers and ranged).

## vh_stairs2 realm 3 abort (no progress 300 s): resurrection pulls the tank away from Cyanigosa
Replay `replay/vh-stairs2-realm3.html#t=1100`. Cyanigosa landed in the middle (1892.29, 805.70) at ~1016 s and stood
out of combat (she does not aggro by sight) until the abort at 1320 s. The tank went back and forth between the rogue's
corpse on the south-east ledge (1929.7, 758.2) and the south ledge (1893, 756): "reach party member to resurrect" /
"redemption - IMPOSSIBLE" (the Violet Hold counts the whole event as an encounter in progress, so the core refuses
resurrection) alternating with "dungeon run advance" leading to item 3 (the path to the middle crosses the south
ledge). Neither finished; the group stood with the tank by the corpse. This is the resurrection item 2 noted after
vh_pullend2b realm 3.
