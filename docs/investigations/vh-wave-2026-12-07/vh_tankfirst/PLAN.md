# vh_tankfirst: the tank alone at the portal

On vh_ready (binary ws-vh-tankfirst 48d998bbbea12b09bd7c1b1f08b621d2025b72406381513486f1f5f4930248aa, route fff754f9...). User direction: the spawn point is known 10 s ahead;
the tank stands at it and the others wait for the tank to have what steps out.

1. Out of combat, everyone but the tank waits 14-19 yd off a visible portal within 30 yd ("portal await",
   relevance 2.0: above follow 1.0, below eat/drink 4.x).
2. In combat, melee stay off (12 yd) any live portal - hidden elite portals included - until their target is
   attacking a tank; healers and ranged off visible portals as in vh_standoff.
3. In combat, the tank holding a keeper/guardian within 8 yd of its portal walks to the 16 yd ring; the keeper
   follows and its invaders appear 16 yd from everyone.

Baseline: vh_standoff + vh_ready (16 runs, 14 kills): spawn-kills, deaths by role.
Measure: spawn-kills; deaths; keeper distance from portal while tanked; melee move-from-portal counts (oscillation).
Risk: melee oscillate between attack range and 12 yd while a fresh invader is not yet on the tank; followers stand
16 yd off and out of heal range on narrow ledges.
