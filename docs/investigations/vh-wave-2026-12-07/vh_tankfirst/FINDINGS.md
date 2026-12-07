# vh_tankfirst: the tank alone at the portal (first cut - regression)

Binary ws-vh-tankfirst 48d998bb..., route fff754f9..., 23:57-00:19. Source: vh_ready/playerbots-full.diff plus the
three rules (PLAN.md); the exact edit is not archived separately (vh_tankfirst2 holds the corrected source).

**4/8 kills, 28 deaths** (vh_ready: 7/8, 9). Tank out of combat with members fighting 8 s+: 10 (vh_ready 1).

The group split; positions 3 s before each wipe's first death:

| realm | first death | tank | the others |
|---|---|---|---|
| 3 | priest 736 s | 1854.5, 804.7 (the seal) | priest, rogue, mage at 1888.8, 861.4 (north ledge, off its portal) |
| 4 | shaman 474 s | 1894.1, 785.4 (middle) | shaman and priest on the south ledge |
| 5 | mage 652 s | 1928.1, 812.2 | mage and shaman 8 yd behind on the east ledge |
| 8 | mage 399 s | 1880.0, 838.5 (below the north portal) | priest and mage at 1893-1896, 860-863 (behind the portal, on the ledge) |

1. "portal await" held everyone but the tank off any visible portal within 30 yd, whether or not the tank was
   there: when the tank left for the seal or the middle they stayed on the ledge and fought apart.
2. Each picked the ring point nearest itself: the group ended on both sides of the portal, the invaders between.

Fixed in vh_tankfirst2.
