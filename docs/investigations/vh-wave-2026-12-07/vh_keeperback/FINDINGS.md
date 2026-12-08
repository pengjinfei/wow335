# vh_keeperback — FINDINGS

Binary `ws-vh-keeperback` d373f6de…: vh_rez (core resurrection) + the tank back to a keeper that stays on its portal
(PLAN.md). 8 runs 11:52–12:11; crossed 12:00 with instance_reset pushed by hand (no reset fired).

8/8 kills, 1 death (raised 34 s later), 0 aborts.

| | keeper-on-portal seconds (keeper ≤4 yd from a portal, hitting the tank) | tank ≤6 yd from it | tank ≥10 yd | rogue deaths on a portal |
|---|---|---|---|---|
| vh_stairs | 375 | 8% | 79% | 0 |
| vh_stairs2 | 544 | 6% | 87% | 2 |
| vh_rez | 485 | 8% | 83% | 0 |
| vh_keeperback | 699 | 77% | 19% | 0 |

The rogue still stands by such a keeper (319 rogue-seconds within 5 yd of a portal), now with the tank beside him.

Death: realm 5, 744 s, mage alone at (1889.7, 807.3) near the middle, ~20 yd from the other four at (1877, 824); three
elites (30667 ×2, 32191) of an elite portal hit her in their first second (replay `replay/vh-keeperback-realm5.html#t=743`).
Why she stood apart was not traced.
