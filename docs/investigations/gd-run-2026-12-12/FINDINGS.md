# Gundrak heroic full run — findings

## g1 (baseline on main, ws-up-1212g): GD 4/6 kills, UP 2/2 kills 0 deaths

| realm | dungeon | result | deaths | s | note |
|---:|---|---|---:|---:|---|
| 1 | GD | aborted | 0 | 1861 | no progress 300 s at 988 yd (Moorabi); priest in the water below the group |
| 2 | GD | kill | 0 | 1650 | |
| 3 | GD | kill | 1 | 1713 | mage at Slad'ran (Poison Nova) |
| 4 | GD | kill | 0 | 1671 | |
| 5 | GD | kill | 0 | 1778 | |
| 6 | GD | aborted | 1 | 550 | mage drowned under the entrance hold; no progress 300 s at 223 yd |
| 7 | UP | kill | 0 | 1487 | |
| 8 | UP | kill | 0 | 1504 | |

Core pending SQL rev_1797036402917175000.sql imported once at realm 1's start (updates row 09:09:32; condition
row present). UP Freezing Cloud damage by emitter entry: realm 7 28351 ×2, realm 8 none; no adds or sparkles
(b17 realm 6 had 17 hits from them). Two runs: consistent with the fix, not a proof.

### Both aborts: a member ends up in water straight under the group and never gets out

- realm 6, mage 1119: on the entrance ramp at 60–71 s it went from (1849.2,636.3,130.3) over the edge at
  (1850.6,633.0,127.0) down to z 122, then walked to (1831.5,632.0,121.1) — under the pack-215 hold
  (1830.0,632.0,129.3), 8 yd lower — and stood there 165 s. From 248.5 s it took 3.30–3.36k a second from itself
  (spell 0: environmental, max hp / 5 + rand(level) — drowning) and died at 252.5 s. The group waited at the hold;
  no progress for 300 s → abort at 550 s. Bot log: the rogue's `move to loot` to (1834.7,639.6,120.9) was refused by
  the floor guard (dz 8.4), so the water there is a known loot spot.
- realm 1, priest 1117: following the group from (1741.2,750.3,119.1) to (1803.0,746.0,119.3) (`fall_detect`
  issuer=follow, same height both ends) its spline went down through z 113 and 109 and at (1793.8,747.7) it dropped
  from z 109 to z 95, ending at (1804.5,745.9,94.2) — straight under the group at (1805,745,119). It climbed back and
  fell again at 1656–1668 s to the same spot. Drakkari Raider / Frenzy stayed in combat at 100% (combat_holder 215 s
  and 185 s), so the group stood in combat without a target; from 1845 s the priest drowned (3.2–3.3k a second);
  abort at 1861 s.
- Not in the earlier GD archives (regress-gd-nochase 11-15 ×5, regress-2026-12-11 ×2: no member below z 124 there,
  no drowning).
- Open: why the follow path between two points at z 119 goes down to z 109 and off an edge, and why the 1208h
  "member under the hold point" fallback did not lift them (water, or follow instead of hold).

### Slad'ran death (realm 3)

Mage 1119 at 197–200 s closed 11.8 yd itself to 1.6 yd of the tank and Slad'ran, stayed there, and died to Poison
Nova DoT 17.1k + Venom Bolt 5.7k + snake melee 1.9k (211 s). Not yet checked why it moved in (snake trap / Grip,
or a move action).

### Other

anomalies: creature_evade only Colossus 29307 at 0% (scripted); tank_unhealed ≤4 s; no healer stuck in the
non-combat engine.

## Probes (realm 2, ws-up-1212g, `.raidtest path`/`los`, 12-12 ~09:55)

Navmesh areas under the spots (mmtile 6042830; area 1 ground, 8 water):

| spot | water surface | bottom | ground above |
|---|---|---|---|
| Moorabi channel (1760–1804, 746–756) | 110.14 (liquid level 110.01) | 94.7–107.7 | 119.2 where the group stood |
| entrance, east of the pack-215 hold (1830,632) | 128.0–129.3 | 121.07–122.67 | the hold itself, 129.34, on the pool's edge |

- (1741.2,750.3,119.1) → (1803.0,746.0,119.3): type 0x04 (incomplete), 18 points, runs on the water surface at
  109.05 and ends with one 10 yd step up to 119.25. The tank took exactly this line (1513–1536 s), swimming across
  without stopping; the priest stopped in the channel and sank (1534 s at 1793.8,747.7; again 1665 s at 1801.2,740.5).
- (1849.2,636.3,130.3) → hold (1830.0,632.0,129.3): normal, but its first points snap to 126.86 at
  (1850.8,632.6) — the water over the pool — which is where the mage went in.
- From both bottoms back up, (1804.5,745.9,94.2) → (1805,745,119.3) and (1831.5,632,121.1) → (1830,632,129.3): type
  0x04 with 2 points, a straight vertical segment. A bot gets no usable path, so it stands until it drowns. Paths
  along the bottom end under their target (end z 94.67, 121.07). The priest's first exit (1561–1569 s) was a slope up
  the west bank (1798,746,95) → (1755,757,107.7); the second time its target was straight overhead and it never moved.
- Vertical LOS over the channel: floors at 118.24 (x 1775) and 115.72 (x 1795), none at 1765/1785: a broken or
  narrower structure the navmesh does not have; the route swims.
- playerbots has no surfacing / leave-water behaviour (only shaman/warlock water buffs on a swimming member).

Mechanism: the navmesh treats the water surface as walkable, a member who stops in deep water sinks to the bottom,
and the bottom is a navmesh island whose only "path" to a target above is a vertical segment.

## Correction: the drownings began with playerbots' gravity, not with stopping in deep water

`gravity ... falls from` lines put both members on the bottom: realm 1 priest (1793.8,747.7) z 109.1 -> 102.6, then
(1791.9,748.2) 105.3 -> 94.6, later (1801.2,740.5) 109.1 -> 97.7; realm 6 mage (1852.0,629.8) 126.6 / 125.2 -> 120.9.
`PlayerbotAI` gravity skips a bot only when the core reports it in liquid; the core takes WMO liquid from the group
found under the bot, which there has none, while the navmesh water surface sits 1-2 yd over the path points. On the
bottom, `SnapFloatingDestination` snapped every heal/follow move to the bottom (z 101.3 -> 94.4, 400+ lines) and the
leader's advance was refused 560 times. g2 tests the gravity change (PLAN.md).

## Realm 3 Slad'ran death (mage 1119, 211.3 s)

`slad'ran stack on tank` took the mage 11.8 yd in to 1.6 yd of the tank and boss (198-200 s); a constrictor's Grip
(55093, 199.9 s) and a Snake Wrap (#283, on him 200-206 s) held him there; Poison Nova DoT 17.1k + Venom Bolt 5.7k.
Side effect of the existing stack strategy; one case in g1. Not changed.

## g2 (ws-gd-1212a, gravity water change): 8/8 kills, 0 deaths, 0 aborts

| | g1 (ws-up-1212g) | g2 (ws-gd-1212a) |
|---|---|---|
| kills | 6/8 (2 aborts) | 8/8 |
| member deaths | 2 (drowned mage r6, Slad'ran mage r3) | 0 |
| gravity falls at the two water spots | 20 in 5 realms | 1 (r3, from the bank z 119.8 onto the surface at 110.0: the old into-water branch) |
| member-seconds on the bottom (channel z<105, pool z<124) | 987 | 25 (r1 shaman 1504-1528 s walked the channel floor west and out up the slope; no drowning damage) |
| drowning/fatigue hits | 21 | 0 |

The surfacing fallback was not needed in g2. The Slad'ran stack side effect did not recur.

## g3 (ws-gd-1212a): 7/8 kills; realm 4 mage drowned at the entrance pool

No gravity line at all. The mage cast Frost Nova (48.95 s) and Blink (1953, 50.46 s) from (1830.9,635.1,129.3) beside
the hold; Blink put him 18 yd on at (1843.0,621.4,123.1) on the pool's floor. From 72 s he stood at
(1831.5,632.0,121.1), under the hold, until he drowned at 234.5 s; the run aborted (no progress at 207 yd). Other seven
realms: kills, 0 deaths, no drowning hits; 14 and 12 member-seconds on the bottom in realms 1 and 3.
Streak g2+g3: 15/16, broken by this one. g4 adds the surfacing fallback (PLAN.md).

## g4 (ws-gd-1212b, + surfacing): 8/8 kills, 0 deaths, 0 aborts

- No drowning hits; member-seconds on the bottom at the two g1 spots: 15 (r3 3, r5 12).
- `gravity ... under water` fired 26 times in 7 realms, at four pools: the entrance pool (level 123.4 by the core;
  most lines), the Moorabi channel (level 110.0), and two pools members had always passed under water without harm:
  (1675-1691, 651-671) level 123.4 and (1638-1643, 920-925) level 107.8. Member-seconds under water at those two:
  g1 173/133, g2 335/207, g3 254/32, g4 103/6. No repeated lift of one bot at one spot beyond 5 (r2 tank, 1677-1685
  while the pool was crossed). Kills and run times unchanged (g4 1601-1876 s, g2 1615-1856 s).
- Streak on ws-gd-1212b: 8/8. g5 on the same binary.

## g5 (ws-gd-1212b): 8/8 kills; realm 7 shaman died to a pool cobra (443.1 s)

No drowning hits in any realm. Realm 7: Spitting Cobra spawn 127020 (route pack 410, single, no hold/pull) lay on the
floor of the pool at (1676.1,670.5,116.8), water level 123.4. It engaged the tank at 427.8 s and swam slowly towards
him; the tank waited in pull state (melee useless under the pull multiplier) with 162-323 threat. At 434 s `pull end`,
the tank walked to (1719.5,638.1,129.0) and looted (`open loot` 436-443 s), never attacking it; it is not in his
LOS-filtered attackers from there. Mage and shaman passed his threat; the cobra killed the shaman at the pool's edge
(1697.6,652.0,121.9) in 6 s, 18.8k melee. The priest's `reach party member to heal` FAILED every tick: no heal. The
second death row (444.8 s, same unit 1120) is the same death logged again.
Pool cobras' damage on non-tanks per run (k): g1 r2 10; g2 r1 7, r3 11, r8 4; g4 r7 4; g5 r1 7, r6 10, r7 90 -
pre-existing on the g1 binary, not from the water changes. Streak on ws-gd-1212b: 15/16 (g4 8/8, g5 7/8 clean).

## g6 (ws-gd-1212b + route pack 410 hold): 8/8 kills, 0 deaths, 0 aborts

No drowning hits. Pool cobra 127020: non-tank damage 0 in all 8 (g1-g5: 4-90k in 8 of 37 runs), tank damage 4-17k,
dead 13-36 s after engage, at the pool's edge or on its way out (1678-1698, 638-661). Streak on these inputs: 8/8.
g7 on the same inputs.

## g7 (same inputs as g6): 7/8 kills, 0 deaths; realm 8 aborted, route stalled at 988 yd

No drowning hits, no gravity falls. Realm 8: four members waited on the channel's east bank at (1797-1803,741-746,119)
from ~1580 s to the abort (2056 s); the mage stayed on the west bank slope (1742-1751,749-760, z 109-118), in combat
the whole time (dps assist / living bomb / drop target) with Drakkari Frenzy 127106 (route pack 988, side=1) in the
water at (1739.5,774.7,108.0), level 110. It engaged a member 48 times and evaded 47 times (reason 4, EVADE_REASON_OTHER:
it cannot reach members on the bank), back to full health each time (16292); the mage, ~15 yd off, re-aggroed it.
Frenzy 127106 engage/evade loops per run, g1-g7: 1-2 in most, 6-14 in g2 r3, g3 r6, g4 r5, g5 r2, g7 r2, 48 in g7 r8;
g1 r1's abort (no progress at 988) had it among the combat holders. Pre-existing, not from this branch's changes.
Streak on g6 inputs: 15/16 (g6 8/8, g7 7/8).

## g8 (g6 inputs + Frenzy 127106 at pack 1130): 7/8 kills, 0 deaths; realm 5 stalled at the bridge's east end

- Frenzy 127106: killed before the bridge in 8/8 (engage 1-2, evade 0-1; g7 up to 48/47). That change works.
- Realm 5: the priest stopped on the keystone bridge at (1791.5,749.3,119.4), over a gap in its collision (vertical
  probes found bridge floor at x 1775 and 1795, none at 1765/1785), and the gravity emulation dropped it to the surface
  (110.0). It swam west, climbed the west slope, swam back east and floated at (1793-1798,747,109.05), 9 yd from and
  10 yd under the leader at the bridge's end (1803,746,119.25), from 1435 s to the abort (1878 s). Every move was
  refused: `reach party member to heal` by the floor guard (104), `follow` and `combat formation move` FAILED. A long
  (>= 30 yd) move takes the navmesh path along the surface with a final vertical step onto the bank; the floor guard
  lets short moves through only on a complete path, and from 9 yd it has none. The leader waits at the bridge's end
  for the whole group, so no move ever gets long. Before the gravity changes this ended on the bottom (g1 r1 drowned).
- Members on the surface under the east bank > 30 s: g6 1 run, g7 1, g8 6 (30-46 s, then up when a long move came) -
  and 227 s in g8 r1 (recovered, run 2180 s) and 231 s in g8 r5 (stalled).
- Streak: g8 7/8.

## g9, g10 (ws-gd-1212c: fork main merged + reviewed water changes): g9 8/8 kills 2 deaths; g10 7/8 kills 0 deaths, 1 stall

Streak on 1212c: g9 r1 and r2 had deaths, so 0 clean in a row at g9's end; g10 7 clean, r8 stalled.

- g9 r1, priest at Slad'ran (199 s): buried by the snake summons (8+ constrictors/vipers on him). Slad'ran's healer
  load, as before (gundrak notes); not water.
- g9 r2, shaman at the entrance pool (383 s): the tank pulled the pool cobra 127020 (pack 410) from its hold; the mage
  following down came within 18-20 yd of patrol pack 418 (127023/127024/127013) and pulled it; the shaman stood at
  (1692.6,648.1,123.4) dropping totems, tank 27 yd off at the hold, killed in 15 s. Not water. Patrol 418 first
  engaged by a non-tank: g1-g5 2-3/8 a batch, g6-g8 4/8 (since pack 410's hold), g9 3/8, g10 1/8; first death.
- g10 r8 stall (no progress 300 s at 988 yd): after crossing, the rhino pack (127207 + riders) engaged at the bridge's
  east end and the fight drifted west over the bridge; the leader then led to item 61's hold (1830,746,126.2) from
  the west bank, the path took the channel's surface and ended at (1817.3,758.9,109.1), and every advance was refused:
  dist2d 18.1, dz 17.1 - over the guard's new 12 yd bank limit. The whole group followed it in. Drift back west after
  crossing happens in 0-4 runs a batch since g2 (g10: 4); this is the first that did not recover.
- Water metrics: surfacing 0-3 a run (MoveLand); `stays in the navmesh's water` 50-260 a run, 1686 in the stalled one;
  `out of the water` passes all at the channel's banks (z 109 -> 114-120), path types 4 (INCOMPLETE, 2 points) and
  10 (SHORTCUT|NOPATH) - straight climbs, as the review expected. No pass seen elsewhere.

## g11 (ws-gd-1212c, pool cobra as pack 419 after patrol pack 418): 8/8 kills, 0 deaths, 0 aborts

- Patrol 418 (127023) first engaged by the tank in 8/8 (g6-g10: a non-tank in 1-4/8). Pack 398 -> 435 took 5-140 s
  (g10 20-140 s): no slower. Streak on these inputs: 8/8.

## g12 (ws-gd-1212d: straight walk over the keystone, first version): 8/8 kills, 1 death, 0 aborts

- Crossing: in 7/8 runs the tank had no samples on the channel's water during the cross (g6-g11: on the water in every
  run). r3 4 samples. Frenzy 127093 (side pack 988, at 1812.1,747.8,108.2, under the walkway's east end) engagements
  per run fell from 1-36 (g8-g11) to 1 in six runs.
- r4 (1952 s, longest): from 1524 s the shaman looped for 80+ s on a 20 s cycle. It went from the walkway's start into
  the channel, swam to under the east end and came back, while Frenzy 127093 engaged it every 20 s and evaded. The tank
  was waiting at the end. It recovered.
- r8, mage death at 1708 s at the rhino pack after the crossing: Throw for 3593, then Drakkari Rhino Charge for 12177.
  The rhino's smart script charges its victim when that victim is 5-40 yd off, so the mage briefly had the rhino's
  threat at 22.7 yd. Rhino Charge on a non-tank: 5 times in 96 runs (g2, g7 twice, g9, g12), and this is the first
  death. Not the crossing.

## g13 (ws-gd-1212e: the reviewed cross version): 8/8 kills, 0 deaths, 0 aborts

- Crossing:
  - The tank was on the channel's water during the cross in 0 runs; r3 and r4 had 4 samples each.
  - Members in the channel east of x 1760 for at most 35 s; g12 r4's 80 s loop did not recur.
  - Frenzy 127093 was engaged 0-5 times a run.
  - No re-cross was needed (one cross line per run), and no timeout fired.
- The longest run was 1827 s (g12: 1952 s).
- Streak: 8/8 clean on ws-gd-1212e, the final binary. g11 (the same route on ws-gd-1212c) was also 8/8 clean, so 16
  clean runs in a row across the two binaries. g12, on the first cross build, had one death (rhino charge on the
  mage), unrelated to the change.
- Not exercised: the re-cross after a fight drifts the group back over the walkway (0 drift-backs this batch).

## g14 (ws-gd-1212e + route: pack 419 `from=` on the pool's dry south rim) — 7 runs

Realm 8 is void: I killed it with a probe restart (see PLAN). `g14-collect.py` closed realms 1–7.

- **Overall:** 7/7 kills, 0 deaths, 0 aborts.
- **Pull change, verified:**
  - Item 19 took exactly 1 pull in every run (g13: 0–4 pulls per run).
  - `los=false` on item 19 appeared 0 times (g13: 11).
- **Pool member-seconds did not drop:** 125–285 per run (g13: 35–613).
  - The cause is downstream of the pull. The pulled cobra swims slowly to the pool's east edge, and the tank wades in to meet it at about (1688,654).
  - That spot is 17 yd from the unplanned side cobra 127019 (pack 377, side=1), which is then engaged: 6/7 runs (g13: 6/8). The fight then happens in the water.
  - Example: g14 r2, t 420–487 s.
  - Next step: g15 item 1.
- **z-0 follow destinations:** still 0–10 per run. Expected, since the binary is unchanged; the fix is in ws-gd-1212f (g15).
- **Ledge 813 drops:** 0 (g13: 3, in 1 run).

Counts come from `sh g15-metrics.sh g13 g14`.

## g15 (ws-gd-1212f + route: pack 377 pulled, 878 Frenzy skipped): 8 runs

Overall: 8/8 kills, 0 deaths, 0 aborts. Since g11 that makes 31 consecutive clean runs (g11, g13, g14, g15).

1. **Side cobra 127019 (pack 377):** fixed, judged by its mechanism.
   - Each run engaged it exactly once, by the planned pull from the `from=` point. victim_dist was 17.38 in every run. Before: unplanned engagement in 6/7 runs.
   - Non-tank damage from it was 0.
   - Pool member-seconds fell from 125–285 to 76–162. Two things keep the rest:
     - The pool cobra 127020 still stops at the east edge in about 2 yd of water. The tank fights it there, for example r2 t 447–456.
     - The route from 419 to 453 (node 435 at z 124.5, water at 123.36) wades through the pool's shallow west side.
   - None of this is harmful: 0 deaths, and no unplanned pulls in the pool.
2. **Swimmers sent to a spot at z 0** (`Formations.cpp`): not verified.
   - The g14 "z0_dest" count I used as the metric was wrong. It also counted spline-less rows (`spline_dest=0,0,0`). The script now leaves those out.
   - Real z-0 follow destinations:
     - while swimming: 1 in g13 (r6) and none since;
     - while walking: 2–3 per batch. These are walkers gliding down the bank into the channel near (1733,750) at about 1380 s, and they are unaffected by design. The review limited the guard to swimmers because of AN's pit drop.
   - The guard fired 0 times in g15. The case is too rare for 8 runs to show either way, so it stays an unverified safeguard.
3. **Pack 878 Frenzy skipped:** fixed. It was engaged 0/8 times and there were 0/8 ledge drops. Before: 11 engagements and 13 drops in 40 runs.

**Fallback recount.** The fallbacks still fire in g15, all in places where the group is still in the water:
- surfacing: the pool's shallow edge 4 times, Eck's pool 5 times, the Frenzy channel 2 times;
- navmesh-water hold: the channel (by design) and the pool's shallow edge.

They fire because the group is still in water, not because of a cause I haven't found, so both stay.

**Left over, not harmful:**
- the pool fight at the east edge and the wade through the pool;
- walkers gliding into the channel;
- Rhino Charge on ranged members.
