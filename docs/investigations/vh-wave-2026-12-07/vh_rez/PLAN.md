# vh_rez — resurrection between waves (core)

Base: playerbots `dc29567f` (vh_stairs 8/8 + vh_stairs2 7/8). Evidence: the Violet Hold script counts the whole event
as an encounter in progress (`instance_violet_hold.cpp` IsEncounterInProgress override), and `Spell::CheckCast`
refuses every out-of-combat resurrection in a dungeon while an encounter is in progress. No resurrection succeeded in
the VH batches; the healers tried ~150 times a run, and in vh_stairs2 realm 3 the tank went back and forth to the
rogue's corpse for 300 s while Cyanigosa stood out of combat in the middle (abort).

User (12-08): during a boss encounter resurrection may be tried once out of combat.

Change (core `Spell.cpp`, one variable): during an encounter in progress the resurrection is refused only while a
living group member in the map is in combat (the engage-the-victim part kept). Binary `ws-vh-rez` 04ecb3a3…;
playerbots and route unchanged. 8 runs, must end before 12:00.

Metrics: kills, deaths, aborts, resurrections cast (spell events 48171/49277/48950/...), dead time per death.

Risk: shared core rule, every dungeon: an out-of-combat group can raise during any boss encounter (e.g. after part of
the group died and the rest dropped combat). Regress other dungeons before merging.

Reset margin lowered 3900 -> 3000 s for this batch only (started 11:00; longest VH run so far 1320 s including the 300 s stuck limit; 8 lanes in parallel end by ~11:30).
