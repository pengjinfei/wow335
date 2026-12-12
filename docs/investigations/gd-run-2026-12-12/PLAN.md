# Gundrak heroic full run — baseline on main (2026-12-12)

User 2026-12-12: after UP closed, run the Gundrak baseline; 6 GD lanes + 2 UP lanes.
Standard: 16 consecutive full runs, all kills, 0 deaths, no aborts.

## Why a baseline

The GD full run route was merged 2026-10-05 and has never been held to the 16-deathless standard. The 12-11
cross-dungeon regression ran it twice on ws-regress-1211: 2/2 kills, 0 and 0 deaths. If two 8-run batches stay
deathless, GD closes with no code change.

## Batch g1

`--plan 1:gd,2:gd,3:gd,4:gd,5:gd,6:gd,7:up,8:up --batch g1`, binary ws-up-1212g (sha 37344a8b…), no source or
config change. The binary is main except one UP-only LOG_DEBUG line (skadi-hold) removed after the build; GD never
reaches that code.

UP lanes: the first worldserver start imports core pending SQL rev_1797036402917175000.sql (47574 → Breath Trigger
condition). Realms start one after another, so only realm 1 applies it. The UP lanes check it in passing: Freezing
Cloud auras on anything other than 28351 should be 0.

Metrics: GD kills, member deaths per run and per segment (segments.py), anomalies; UP kills/deaths and the cloud
emitter count.

## g2 (ws-gd-1212a): water surface counts as water in the bot gravity check

- Mechanism (FINDINGS "Probes"): both drownings in g1 began with playerbots' own gravity emulation dropping a member who
  stood on a path point 1-2 yd under the navmesh water surface, where the core found no liquid (realm 1 priest at
  (1793.8,747.7,109.1) -> 102.6 -> 94.6; realm 6 mage at (1852.0,629.8,126.6) -> 120.9). From the bottom every way up
  was a straight climb; they stood until they drowned.
- Change: `PlayerbotAI` gravity check returns (no fall) when a NAV_WATER polygon lies 0-3 yd over the bot, horizontally
  under it. One variable; the surfacing fallback is not added.
- Metrics: `gravity ... falls` lines at the two spots (g1: 4 in realm 1, 2 in realm 6); members below z 124 at the
  entrance pool / below z 105 in the Moorabi channel; drowning damage; kills/deaths/aborts.
- Risk: a bot really falling through a water surface keeps hanging under it - only when the core finds no liquid there.

## g4 (ws-gd-1212b): surfacing fallback

A bot the core reports under water, standing still (spline finalized, two 500 ms checks in a row), moves straight up
to 1 yd under the liquid level (MOTION_SLOT_CONTROLLED, as the other gravity moves). Covers ways into deep water other
than the gravity drop (g3 realm 4: Blink). Metrics as g2 plus `gravity ... under water` lines. Risk: a bot meant to
stand under water is lifted every second; none known in five-man dungeons.

## g6 (ws-gd-1212b + route): pack 410 fought on dry land

Route only: pack 410 (Spitting Cobra 127020 on the pool floor, level 123.4) gets hold=1716.7,635.4,129.2, the dry pull
spot packs 377/394 already use, 42 yd from pack 418's patrol (waypoint path 1270230 reaches 1673.9,644.6, so a
from=/hold= on the pool's south rim was rejected: AGGRO_SPOT/HOLD pack 418). The tank still pulls from where it always
did; it then waits at the hold for the cobra to come out of the pool. routecheck: pack 410's CAMP flags gone, nothing
new. Metrics: pool cobras' damage on non-tanks, tank damage to 127020, its time to die, deaths.

## g8 (ws-gd-1212b + route): Frenzy 127106 killed before the bridge

Route only: `pack 988 ... side=1 spawns=127106` -> `pack 1130 ... side=0 hold=1752.7,758.3,109.3 pull=26
from=1747.4,757.1,113.4`. Evidence instead of a live probe: across g1-g7 it was killed 30+ times and hit members only on
the channel's surface (1749-1789, 749-767, z 109); never a member on the banks (z 119). The leader pulls it from the
west slope (18.5 yd), holds on the surface at the slope's foot, then takes `cross 1140` over the bridge. Nearest other
Frenzy (127101) 40 yd from both points. routecheck unchanged. Metrics: 127106 engage/evade counts, kill, stalls at
988-1140, deaths.

## g9, g10 (ws-gd-1212c): fork main merged; water changes after an independent review

playerbots HEAD 9556a436 (fork main merged: Azjol-Nerub line, shared tank-target/food/AiFactory changes), so the
16-run streak restarts. Review findings applied (full diff: g8-to-g9-playerbots-full.diff):
- surfacing: MoveLand straight up (a MovePoint is pathfound regardless and crept along the pool slope in g4); only
  after 10 s under water, alive, no water breathing, no other controlled move, not charmed/lost control, the victim,
  master and leader not under water, and the surface in line of sight (no rock overhead);
- navmesh water: not when a collision floor lies between the bot and the surface; logs when it holds a bot;
- floor guard: a bot in water (core or navmesh) may move <= 12 yd up onto collision ground when its path ends within
  3 yd of the destination; logs path type (to see which type gd g8 r5's case is).
Metrics: kills/deaths/aborts; surfacing count and whether z reached the surface; `stays in the navmesh's water`;
`out of the water` path types; members on the surface under the east bank > 30 s (g8: 6 runs, two ~230 s).

## g11 (ws-gd-1212c, route only): pool cobra after patrol pack 418

`pack 410 ... spawns=127020 hold=1716.7,635.4,129.2` -> `pack 419` (after `node 418`), so the leader clears patrol pack
418 (127013/127023/127024) before it pulls the pool cobra. g9 r2's death: pulling 127020 first, a member following the
tank came within 18-20 yd of the patrol. Runs that did 418 first (g9 r3/5/7/8, most of g10) had no pool-area damage
problems. routecheck unchanged. Metrics: patrol 418 first engaged by a non-tank (g6-g10 1-4/8), pool-area deaths,
time from pack 398 to 435, kills/deaths/aborts.

## g12 (ws-gd-1212d): walk over Gundrak's keystone, and again when pushed back

How players do it: once the three altars are used the keystone in the centre rises and forms the walkway to
Gal'darah's side; they walk over it. Fallen in, they swim to a slope and walk up; nobody climbs the 10 yd wall.
Our cross item meant exactly that ("walks straight over it together"), but `MovePoint(generatePath=false)` is
pathfound anyway (PointMovementGenerator calls MoveTo(..., true)), so every run swam the channel and ended with a 10 yd
straight climb at (1801-1803,746) - g8 r5's member and g10 r8's leader stuck under that bank.
- CrossOver: members at the start walk a three-point straight path (MoveCharge with a path, controlled slot, run
  speed, not a charge) to the far end; elsewhere to the start on the navmesh, as before.
- NextItem: a crossed walkway is crossed again when the leader is within 20 yd of its start and nearer it than its end
  (a fight drifted the group back west in 0-4 runs a batch; g10 r8 stalled).
Only Gundrak's route has a cross item. Metrics: tank samples on the channel's water during the cross (g6-g11: 4-16
every run), re-crosses logged, east-bank surface time, kills/deaths/aborts. One batch, as the user asked.

## Cross change: independent review (three rounds, read-only subagent), before the next build

Round 1, on the g12 build's change:
- The straight walk is safe as is. Only 604-gundrak.route has a `cross` item. MoveCharge with a path of three or more
  points is walked as given.
- The re-cross was not safe, for three reasons:
  1. Members on the walkway or on the far bank were sent to `from` on the navmesh, which went down into the channel,
     and the cross branch has no watchdog.
  2. After the route was done, a leader following a player back past `from` would loop.
  3. A leader on the walkway would also be sent into the channel.

Fixes (v2):
- AlongWalkway: project the unit onto from->end.
  - On the walkway: walk straight on from where it stands.
  - Past the end at walkway height: counts as across.
  - Only others go to `from` on the navmesh.
- The leader's start gate also accepts being on the walkway.
- A re-cross happens only if NextItem(first = i + 1) still finds an open item after the cross.
- A 120 s crossing timeout.

Round 2 found three problems:
1. `near` is a macro on Windows: renamed `width`.
2. The far-side test was unbounded, so the entrance spiral counted as across. Now it must be within GROUP_RANGE of the
   end, and on the walkway now also means at most 5 yd above it.
3. The timeout clock ran through fights and waits, and giving up walked the leader into the channel. The clock now
   restarts after a WAIT_GAP_MS gap, and there is no give-up.

Round 3: resetting the leader on timeout would pull a leader already across back into the channel, and it adds nothing
because members are re-sent every tick anyway. The timeout now only logs.

Left open:
- GroupReady (35 yd) runs before a re-cross can start, and the walkway is 61 yd. Members left on the far bank come back
  on the navmesh first. This predates the change and needs trace evidence from a drift-back run.
- The real bridge width and arch were not checked.

## g13 (ws-gd-1212e): the reviewed cross version

One batch, as the user asked. Metrics:
- the tank on the channel's water during the cross;
- members looping in the channel (g12 r4);
- re-crosses, and `not over after` lines;
- kills, deaths and aborts.

## g14 (ws-gd-1212e + route): pack 419 pulled from the pool's dry south rim

Comparison:
- **Human** (inferred from the mechanism; Icy Veins, Wowhead and almarsguides say nothing about this cobra): pull the cobra lying on the pool floor with a ranged ability from a spot on the bank that can see it, and fight it on dry land. The group stays out of the water.
- **Bot**:
  - In g13, pack 419 had no `from=`. The tank walked toward the target until it could see it. The first stop is at (1687.5,648.4,122.8), which is in the water and cannot see the cobra, so the pull fails.
  - The tank went back to the hold and tried again, 1–4 tries in 6 of 8 runs, and the whole group followed it into the water each time. The pool accounted for 24–625 member-seconds per run, the most of any water area.
  - Walking in also woke the side cobra 127019.
- **Gap**: no pull point on the bank.

Why a pull point on the south rim is now allowed: in g6 one was rejected because it sat next to patrol pack 418's path. Since g11 the cobra is pulled after pack 418 is dead, so that no longer applies.

Static LOS, two passes, every point using its own floor height (`g14-pool-los.txt`):
- (1687.5,648.4) cannot see the cobra, which matches the game.
- (1668.0,651.3,125.54) is dry (liquid 0) and can see it, 22.6 yd away in 3D. The side cobra is 37 yd away.

Change: `pull=24 from=1668.0,651.3,125.5` on pack 419. routecheck output is identical before and after. Route-only change; the binary is unchanged.

Metrics:
- entrance-pool member-seconds (g13: 24–625);
- pull attempts on item 19 (g13: 0–4) and how many came back `los=false`;
- non-tank damage from the pool cobras;
- deaths and aborts.

## g14 note: realm 8 lost

At 22:27 I restarted realm 8 for a LOS probe without checking whether a batch was using it; g14 was. The restart
killed g14's realm 8 server (run 2630, dead mid-run), and run.py exited on `Realm 8 exited with an unfinished run`.
`g14-collect.py` then took over realms 1-7 from run.py's private backups and FIFOs and closed them the way run.py
does. g14 therefore has 7 runs.

## g15 (ws-gd-1212f + route): three changes in separate segments, each judged by its own metric

1. **Side cobra 127019 pulled on purpose** (route, pack 377 `side=1` → `side=0`, `from=1708.0,662.0,131.3`, `hold=1735.0,638.5,129.6`). This replaces the g14 item, whose pull-point change is verified and kept: in g14, item 19 needed one pull in all 7 runs and los=false appeared 0 times (g13: 1–4 pulls, 11 los=false).
   - Three-line comparison:
     - **Human:** clear the pool's two cobras one at a time from dry land. Inferred from the mechanism; guides do not cover these trash mobs.
     - **Bot:** in g14 the pool cobra 127020 swims slowly toward the hold and stops at the pool's east edge. The tank goes into the water to meet it at about (1688,654), 17 yd from the unplanned cobra 127019, and pulls that one too. The fight then happens in the water.
       - 127019 engaged at 16.8–17.2 yd: g13 6/8 runs, g14 6/7 runs.
       - Pool member-seconds were 125–285 in g14 (g13: 35–613).
     - **Gap:** the route skips a mob that is engaged in almost every run anyway.
   - LOS: `g15-side-cobra-los.txt`, two passes. The block x 1702–1706, y 656–660 all has LOS. The chosen point's four neighbours all see the cobra, and the point is 20.1 yd 3D from it (aggro at about 17 yd).
   - Hold: the hold moved to 377a's hold, because the old one is 0.8 yd inside patrol 394's aggro + 5.
   - routecheck: the only flags left are CAMP 394 (22.3) and AGGRO_SPOT 394 (7.3), both with more margin than 377a's existing 0.8.
   - Metrics:
     - pool member-seconds (g14: 125–285);
     - pull attempts on 377b;
     - 127019 engaged before its pull;
     - non-tank damage from it.
2. **Swimmers' follow spot at z 0** (shared layer, `Formations.cpp` `MoveAheadFormation::GetLocation`).
   - Three-line comparison:
     - **Human:** a player following someone who swims stays next to them at their level and never dives to the bottom of the world.
     - **Bot:** the chaos formation's spot sits at the leader's z. Where the downward ground search finds no collision floor, it falls back to terrain at z 0, and the liquid check at z 0 finds no water. MoveTo skips its floor checks for swimmers, so the bot swam straight down. Seen in g13 r6 (pool, 120 yd down, 60 s), 1–4 times a batch in the channel in g9–g13, and in regress-2026-12-11 r2 realm5 (also GD). LOS probe: the pool spot lies under the bank lip (floor at 123.95 above the search start); the two channel spots have no floor within 50 yd.
     - **Gap:** the spot is never sanity-checked against the leader.
   - Change: a swimming bot whose spot is more than 10 yd below the leader and within 10 yd of him in 2D goes to the leader's spot instead.
   - Independent subagent review (read-only, given the code and evidence, not my conclusion):
     - *Leader in mid-air:* the leader can be in mid-air, for example during Azjol-Nerub's pit drop. The bot left on the ledge (regress-gd r1 realm4) was carried down by the old z-0 follow, and the first draft would have sent it to the leader's mid-air spot. **Adopted:** swimmers only. Walkers keep MoveTo's floor checks, so AN and Oculus drakes are unchanged.
     - *Placement:* the first draft was in FollowAction, so isUseful and the distance value still measured the z-0 spot, which would loop. **Adopted:** moved into `MoveAheadFormation::GetLocation` (chaos, near and line formations), which every caller reads.
     - *Stacking:* bots stacking on the leader is acceptable for a rare fallback. Logs follow the gravity-log style.
   - Metric: `fall_detect` rows with a follow destination at z 0 (g13: 4 of 8 runs); `formation ... under the leader` log lines.
3. **Pack 878 Frenzy 127102 skipped** (route, `side=1`).
   - Three-line comparison:
     - **Human:** the fish in the water under the ledge only bite swimmers, and the route's 15 other Frenzies are already skipped. This is inferred from the mechanism; no guide mentions it.
     - **Bot:** in all 40 runs of g9–g13 the tank walked to the ledge edge to pull it (1–2 tries each). It fell 13 yd into the water 13 times (gravity at the navmesh's edge, where collision has no floor), and the group followed it into the Frenzy pool. Each of the 11 engagements came after the tank closed to 9–18 yd. No run shows it coming out on its own.
     - **Gap:** an unneeded pull.
   - Metric: ledge drops at (1670,860); member-seconds in that water area; engagements of 127102 and the other Frenzies there.

The three act on different segments (along 419, the swims of the pool and channel, and along 878) and share no code. Change 2 is the only shared-layer one; it gets a cross-dungeon regression once GD is stable.

### Fallbacks g15 should starve (count after the batch)

The g13 and g14 triggers fall in the areas that g15 items 1 and 2 target:

| Fallback | Location | Triggers | g15 item |
|---|---|---:|---|
| Surfacing (`under water at z=`) | channel z-0 spots (1750,750) | 9 | 2 |
| Surfacing (`under water at z=`) | pool west (1640–1650,660) | 8 | 2 |
| Surfacing (`under water at z=`) | elsewhere | 4 | none |
| Navmesh-water hold | pool east (1680–1690,650–660) | 621 | 1 (the side-cobra fight) |
| Navmesh-water hold | channel (1780–1790,740) | 259 | none (Frenzy 1130, fought on the water by design) |

If a fallback still triggers in its area after g15, there is a cause I have not found.
