# vh_rez — FINDINGS

Binary `ws-vh-rez` 04ecb3a3…: playerbots `dc29567f` + core `Spell.cpp` (resurrection during an encounter in progress
refused only while a living group member is in combat; core.diff). 8 runs 11:00–11:19, reset margin 3000 s (PLAN.md).

8/8 kills, 2 deaths, 0 aborts, tank idle ≥8 s 0. Both dead were raised: realm 1 mage died 816 s, Resurrection by the
priest 844.6 s, full health by 855 s; realm 6 rogue died 776 s, raised 806.3 s, full by 810 s. Before this no
resurrection had succeeded in any VH batch.

Deaths (not looked into further):
- realm 1, 816 s, mage at (1887.0, 841.4, 40.7), 13 yd below the north-west portal (1877.5, 850.1, 44.7), out of combat;
  three elites (30666, 32191, 30667) 1 s after they stepped out.
- realm 6, 776 s, rogue at (1893.2, 806.0, 38.5) in the middle, 15 yd from the middle-floor portal (1908.3, 809.7);
  three elites (30667 ×2, 32191) in their first second of sampling.

Shared core rule: regress other dungeons before merging.
