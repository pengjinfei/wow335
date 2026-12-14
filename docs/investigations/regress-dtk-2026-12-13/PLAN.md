# Cross-dungeon regression: DTK's final binary (2026-12-13)

Run once DTK is stable on its final binary (ws-dtk-1213d had b6 + b7 15/16; F2 follows). HoR is left out (the user,
2026-12-13).

## Shared-layer changes since the last regression (regress-uk-2026-12-13, ws-uk-1213j, 15/16)
- Fork main 2165996f (Halls of Lightning line): regressed on that line (reg_a/b/c, 15/18); its spot-wait restart can
  stall (Nexus 1640, reported by the Nexus line; fix not in this binary).
- F1 shaman (ShamanTriggers.cpp): in an instance Fire Elemental Totem only on a dungeon/world boss target; Totemic
  Recall no longer spares a Fire Elemental Totem in an instance. Review in dtk-run-2026-12-13/PLAN.md.
- F2 core (spell_paladin.cpp): Righteous Defense no longer casts its 100 yd trigger spell 31980, which engaged every
  enemy already in combat (with anyone) within 100 yd onto the paladin. Far mobs fighting NPCs (escort and event
  fights) are no longer drawn to the tank by it. Review in dtk-run-2026-12-13/PLAN.md.
- Fork main e9344565 (Nexus line): the pull-spot 120 s wait restarts only after the leader left the spot by > 40 yd
  or died; regressed on that line.
- DTK only: T1 skeleton taunt name, T2 first hall cc=0, T3 v2 cluster-2 pull spot, T4 Corpse Explode, T5/T5b pack 1207
  pull spot cc=0, T7 pack 1304 pull spot, T8 skeleton taunt first.

## Counts
- F2: 31980 casts -> 0 in every dungeon; 31790 taunts still cast; per dungeon, compare deaths and aborts in escort and
  event fights (CoS, VH, ToC, UP) with the last regression.
- Per dungeon: kills, deaths, aborts against the last regression.
- F1: packs whose first victim was the Greater Fire Elemental (15438), in and out of group combat; fire elemental
  totem (2894) casts and whether the target was a boss; deaths within 20 s of an elemental engage.
  Baseline (December regressions, 156 runs): out-of-combat elemental pulls in 22 runs (CoS 6/10, ToC 4/10, HoL 3/11,
  GD 3/7, AK 3/17, VH 2/10, Nexus 1/6; AN 0/10).
- Merge: route stalled at a pull spot 0 per dungeon; "pull spot wait ... restarted" lines.

## Binary moved to ws-dtk-1213i (2026-12-14)

Adds T9 (shared): melee DPS also step out of the cleave of mobs meleeing someone else (new trigger "in cleave of mob on
other", "set behind" at ACTION_MOVE+1; see the DTK PLAN for the review). Per dungeon in this regression count with
`../dtk-run-2026-12-13/cleave.sh <realm dirs>`-style splash counts where the dungeon has cleaving trash, and watch the
reviewer's list: UK proto-drakes (rear flank still runs, no fall at 1729), HoR escape (abomination-behind not
ping-ponging), GD Slad'ran, DTK Novos, AN. "set behind" OK per run against the 1213h baseline (69.5/run on DTK).
D1 (logging only): healer reach traces on map 600.
Binary now ws-dtk-1213j: adds T10 (shared, PlayerbotAI.cpp): an autorepeat shot (wand, Auto Shot) never stops a move
and is not cast while moving. Watch healers reaching the tank out of sight (reach FAILED samples) and hunters if any.
Binary now ws-dtk-1213k: T9 (melee out of cleaves) and D1 reverted after b13 showed no effect; shared changes left:
T10 (PlayerbotAI.cpp autorepeat shot never stops a move), F1 (shaman fire elemental), core F2 (Righteous Defense).
Binary now ws-dtk-1213l: + T12 (DTK layer, King Dred Tremor Totem); shared changes unchanged.
Route T11b: away=127404:26 dropped (b15/b16 regression); binary unchanged ws-dtk-1213l.
ws-dtk-1213m (T10+T12+T13, sha 1b42d513...) + route T11b+T11c: the final inputs if b18+b19 are clean.
Route T11d (cluster 1 fight= at the pull spot) after b19's hall death; binary unchanged ws-dtk-1213m.
