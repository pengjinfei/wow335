# Utgarde Keep heroic full run - findings (2026-12-13, home-mbp, branch uk-2026-12-13)

## Result: closure met on ws-uk-1213j - b12 + b13 16/16 kills, 0 deaths, 0 aborts

| batch | binary | kills | deaths | aborts | note |
|---|---|---|---:|---:|---|
| b1-b5 | 1213a-d (route F1-F4, F6; pull layer F5/F8/F9; DIAG) | 39/40 | see PLAN | | forge-room deaths gone after F1/F4/F6 |
| b6 | 1213e | 8/8 | 0 | 0 | |
| b7 | 1213f (+F11) | 8/8 | 1 | 0 | rogue walked into a pack to sap |
| b8 | 1213f | 8/8 | 2 | 0 | mage: Rune of Flame + Knockdown Spin; rogue at Ingvar (Dark Smash stun -> Dreadful Roar) |
| b9 | 1213g (+F12 v2) | 8/8 | 1 | 0 | mage caught up into the proto-drake pull |
| b10 | 1213i (F12 v4, F13, F14) | 8/8 | 0 | 0 | |
| b11 | 1213i | 7/8 | 0 | 1 | F14 flank point past the ledge: shaman fell to z 11 -> F14b |
| b12 | 1213j (F14b, DIAG removed) | 8/8 | 0 | 0 | |
| b13 | 1213j | 8/8 | 0 | 0 | |

Baseline before this line: 12 archived UK runs (12-10..12-13 regressions), 10 member deaths; ledger last at 2/3 (09-29).

## Changes in the binary (all uncommitted on uk-2026-12-13; details, reviews and counts in PLAN.md)

- UK route: F1 pack 205 pull spot on the navmesh, F2 pack 114 pulled from the corridor, F3 no cc before sap-failure
  packs, F4 pack 206 pulled from the west side of the forge pit, F6 the 205 fight and walk start on the main floor.
- Shared pull layer: F5 (pull end waits for the throw), F8 (pull-position reach = ReturnToPullPosition's), F9 (no
  "reach pull" once the target is in combat). Reviewed; AK ran them verbatim.
- Shared F12 (RtiAction TrashCcSapAction): sap approach like a player - stealth alert radii from the core formula,
  approach from the back, Distract to turn the pack, stage spots, hold before the pull instead of walking back.
  Three reviews. Saps landed b10-b13: 15/71 assignments (b1-b7: 5/109).
- Shared F13: shaman Purge any attacker with a strippable magic buff (healers: current target only). Rune of Flame
  damage on non-tanks b10-b13 29k-49k/run (b1-b8 37k-61k); never-purged Runecasters 5-6 per batch (b7+b8 34/57).
- UK layer: F10 Woe Strike heal gate, F11 Dark Smash clearance bearing, F14b non-tanks at the Enslaved Proto-Drake's
  flank/rear (ranged outside Knock Away) on ground-checked points. Breath on non-tanks 9k-16k/run (b1-b9 29k-42k),
  Knock Away on ranged 4k-14k/run (15k-28k).

## Remaining items (no death in b10-b13, 32 runs, but not explained away)

1. Drake 1729 pull: the drake's first victim is a non-tank in 6/31 runs (mage 3, priest, rogue, shaman). The group
   walks up beside the tank at the pull spot; the flying drake picks whoever is nearest. Lows: b10 realm 3 priest 5%,
   b13 realm 4 rogue 2%. Candidate: route hold for the group at 1729.
2. Tank leaves the mob on it to pick up an add (b12 realm 6: Handler 24082 at a drake pack; Dalronn's skeleton at
   Skarvald). Player taunts the add from range. Shared-layer tank target choice; not changed.
3. Ingvar: Dark Smash stun (200 yd) then Dreadful Roar on low members (b8 death, b10 realm 4 lows 8%/13%).
4. F12 sap still lands in a minority of assignments; rogue openers 34-46 per batch (baseline 27-60).
5. F13 misses Runecasters 8-34 yd from the shaman (purge range / LOS).
6. F14b finds no ground-checked flank point 4% of the time (stays put).

Cross-dungeon regression with ws-uk-1213j: ../regress-uk-2026-12-13.
