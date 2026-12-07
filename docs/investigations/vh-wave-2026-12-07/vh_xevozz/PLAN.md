# VH change 2: fight Xevozz at the east rim

## Evidence (vh_pullnear batch, baseline vh-full-baseline)

Every Xevozz fight wiped the same way, 5 out of 5. The runs were baseline realm3 and pull-near realms 3, 4, 6 and 8. Each followed this sequence:

- The group held him at the room centre (1892.3, 805.7).
- His spheres were summoned 10 s after he engaged. They have fixed spawn points in `spell_target_position`: 54102 (1886.3, 810.2), 54137 (1886.1, 828.6) and 54138 (1888.3, 783.9). Spawn point 54102 is 7 yd from the centre.
- The spheres reached him at the first distance check, 6 s after the summon.
- Arcane Power applied (59474: +125% damage, 8 s).
- His first Arcane Barrage Volley (59483) landed in that window, 16–20 s after engage. It hit each member for 13–20k against a base of 3.6–4.2k, about 5×, which fits two sphere stacks.
- The group was dead within 3–20 s.

The October isolated fights were 4/5 with volleys of 0–9k. They fought him where he stands, at his cell, 28 yd from the nearest spawn point. The script (`boss_xevozz.cpp`) has no teleport-back, so distance from the spheres carries no penalty.

## Change (route only)

In `608-violet-hold.route`:

- Remove 29266 from the wave line (`summoned 91`).
- Add a Xevozz-only `summoned 91` line after it, with `hold=1917.5,829.0,38.7`.
  - Ground at this spot was sampled at z 38.6–39.9.
  - It is 31–33 yd from spawn points 54137 and 54102.
- The line goes after the wave line so that, with nothing in the room, the group still idles at the centre. The first repeat item with a hold is the idle point.

Same binary as the pull-near batch (ws-vh-pullnear, sha 09671e58…).

## Expected

- The spheres need about 10 s to cover 31 yd at about 3 yd/s, so the first merge comes 20–22 s after engage, after volley 1 (16–20 s).
- The second merge comes about 44 s after engage, between volleys 2 (36–40 s) and 3 (56–60 s).
- No empowered volley if he dies inside about 50 s.

## Metrics

- Per Xevozz fight:
  - engage→merge seconds
  - whether any 59483 hit landed under 59474
  - volley damage per member
  - kill time
  - wipe or not
- Whole run: kills and wipe locations, compared with pull-near.
- Cyanigosa engagement, carried over from change 1: did she enter combat, and how soon after landing.

## Risks

- The first merge margin is about 2 s against the volley's 20 s upper bound.
- The east rim slopes.
- The group may not reach the hold before Xevozz walks out. Check that the pull happened at the hold.
- Xevozz appears only in some runs (random cell bosses), so the sample may be small.
