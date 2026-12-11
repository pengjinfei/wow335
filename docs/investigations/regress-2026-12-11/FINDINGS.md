# Cross-dungeon regression 2026-12-11 — findings

Plan and inputs: PLAN.md, run.py (per-call evidence in r1–r7). Roster: the 200 tier (`heroic5gear-n5talents-v2`) for
the 13 regression dungeons, each on its own `-h5g` scenario as in its history; HoR on its 219 tier.

## Result

The shared changes hold except the first version of the core PathGenerator fix, which froze Ahn'kahet's leader. The
fix is narrowed (complete corridors only, within the smooth path's 0.3 yd end tolerance); the final binary is
**ws-regress-1211c** (sha 3b14952f…, core diff 68677c4f…).

| call | binary | plan | result |
|---|---|---|---|
| r1 | ws-regress-1211 (fix within 4 yd) | vh uk an gd fos nexus hos hol | 7 kills, FoS wipe |
| r2 | same | vh an uk fos gd ak cos toc | 6 kills, AK aborted at 1122 yd, AN aborted at 646 yd |
| r3 | same | up dtk dtk up ak nexus hos hol | 7 kills, AK aborted at 1122 yd |
| r4 | same | cos toc | 2 kills |
| r5 | ws-regress-1211b (0.3 yd, partial corridors too) | hor×4 an×2 ak×2 | HoR 4/4 0 deaths, AN 2/2, AK 0/2 (1122 yd again) |
| r6 | ws-regress-1211-cleancore (no core fix, control) | ak×2 | AK 2/2, past 1122 |
| r7 | **ws-regress-1211c** (final) | hor×6 ak×2 | HoR 6/6 0 deaths, AK 2/2 (1 death), no 1122 refusal |

Per dungeon over r1–r4 (kills, member deaths per run) against its last recorded batches: UK 2/2 (1, 1), VH 2/2 (1, 0),
AN 1/2 (0; abort with 3), GD 2/2 (0, 0), FoS 1/2 (wipe; 0), Nexus 2/2 (0, 1), HoS 2/2 (3, 1), HoL 2/2 (1, 0), CoS 2/2
(0, 0), ToC 2/2 (0, 0), UP 2/2 (3, 1), DTK 2/2 (1, 1). All within each dungeon's own recent range (UP 2–3 deaths a run
in 1118, HoS/Nexus wipes in 1208f/h, FoS 0–2 in 1118). AK is the only regression, and it is the core fix.

## Ahn'kahet node 1122: the core fix, not playerbots

The leader walks down from node 1105 and stops at (510.0, -820.6, -24.2), 3.5 yd short of node 1122, then every
`dungeon run advance` is refused by the floor guard: `dest=(506.9,-818.9,-16.9) ... dz=7.3` (275 times a run). Before
(1208h, 4/4) the leader reached (506.9, -818.9, -24.3). Identical position in all four runs with the fix (r2, r3, r5 ×2);
both control runs without the core fix (r6) passed — the playerbots movement code is byte-identical to 1208h's tested
diff (d5d4eb58).

Mechanism: `MovementAction::SearchForBestPath` asks PathGenerator for one path per candidate height and keeps the
shortest NORMAL|INCOMPLETE one. Towards the floor overhead (z -16.9) the corridor is partial and its smooth path
collapses to one point beside the start. Upstream that is NOPATH, so the candidate was skipped; the widened special
case turned it into a two-point path, the shortest candidate, its z failed the floor guard, and the leader stood
still. Narrowing to 0.3 yd alone (r5) did not help, which is what points at the partial corridor: the final condition
is `!(_type & PATHFIND_INCOMPLETE) && InRangeYZX(start, end, SMOOTH_PATH_SLOP, 1.0f)`. The Falric/Marwyn case it
was written for is a complete corridor whose step is 0.14–0.25 yd. Not instrumented: which branch each candidate took
(the r5/r6/r7 outcomes are the evidence).

The AN abort (r2 realm 2: tank stepped 3.8 yd in the Hadronox fight and fell from z 688 to 411, then 300 s with no
progress) has no precedent in the archive and did not recur in r5 (0.3 yd version). It is not proven to be the 4 yd
version; with the final, narrower condition it cannot be more likely than in r5.

## Other wipes and deaths (traced with wipe_trace; not each replayed)

- FoS r1 realm 5 wipe: Bronjahm's Fear (68950) ran the priest out of the Soulstorm ring (12 → 23 yd); dead 4 s later.
  Script mechanic, no shared change involved.
- Deaths in kills: non-tanks caught by packs far from the tank (UK 24078/24079 at ~220–260 s; VH 30666; UP Skadi
  gauntlet 26690 at 53–65 yd in both UP runs; Nexus), boss mechanics (HoL Loken Lightning Nova, HoS Tribunal/Krystallus
  Shatter, DTK King Dred / Tharon'ja, AK r7 Taldaram flame sphere + Embrace 44 yd from the tank). The same kinds as in
  each dungeon's history.
- `anomalies.py creature_evade` over all calls: only scripted immunity or shields with flat health (GD Colossus, Nexus
  Telestra split, FoS Soulguard shields, UK 23956, AK Jedoga ritual). No boss regenerated under its tank.

## Not verified

- HoR on the final binary: one 6-run batch (r7, 6/6, 0 deaths) plus r5 (4/4 on 1211b), not two 8-run batches; the user
  accepted this on 2026-12-11. The Falric regen was rare (1 wipe in 8, 3 diagnostic flags in 8); 10 clean runs bound it
  loosely.
- The other 12 dungeons were not rerun on the final binary (user decision): the final condition fires on a strict
  subset of the paths the r1–r4 version changed.
- r1 has no Server.log archive (archiving added after it started).
