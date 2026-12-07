# Findings: vh_pullnear (change 1) and vh_xevozz (change 2)

## Results

| Batch | Binary | Route | Result |
|---|---|---|---|
| vh_pullnear (8 runs, 18:47) | ws-vh-pullnear | unchanged | 0/8 |
| vh_xevozz (8 runs, 19:43) | ws-vh-pullnear | Xevozz east-rim line | **6/8** |

vh_pullnear runs by outcome:
- Xevozz wipe: 6 (realms 2, 3, 4, 5, 6, 8).
- Moragg wipe: 1 (realm 1, two deaths to trash first).
- Seal breach: 1 (realm 7).

vh_xevozz runs:
- Kills: realms 2, 3, 4, 5, 7, 8, at 956–1059 s, with one death in total.
- Seal breaches: realm 1 (about 590 s) and realm 6 (1036 s, during Cyanigosa at 41%).

## Change 1, Cyanigosa attacked at the tank: works

- In vh_xevozz, 6 of 6 runs that reached wave 18 engaged her 13–43 s after she was first sampled, and killed her.
- The baseline lanes 4 and 7 never engaged her.
- No run reached her in vh_pullnear, because every run died earlier.

## Change 2, Xevozz at the east rim: not exercised

- No run drew Xevozz, so the 6 kills partly reflect the boss draw.
- The mechanism behind the 7 of 7 Xevozz wipes (baseline realm 3 and pull-near realms 2, 3, 4, 5, 6, 8):
  - Spheres spawn at fixed points 7–23 yd from the middle.
  - They merge at the first check, 6 s after the summon.
  - Arcane Power (59474: +125% damage, 8 s) covers the first Arcane Barrage Volley, 16–20 s after engage.
  - The volley hits each member for 13–20k.

## Seal breaches: the next problem (change 3, vh_door)

The drain model fits the observed breach times (see vh_door/PLAN.md). Even the kills came close to breaching:

| Run | Estimated points lost |
|---|---|
| xevozz realm 4 | about 97 |
| xevozz realm 7 | about 101 |
| xevozz realms 3, 5, 8 | about 53 |

The estimate is rough:
- Only invaders within 50 yd of a member are sampled.
- The window runs from the first sample casting 58040 to the last sample, so it includes fighting after the pull.

## Harness bug (fixed in vh_xevozz/run.py and later)

- A finished run with empty notes lost its last column to `.strip()` and was never seen closed.
- The vh_pullnear runner waited on realms 1, 2 and 5 from 18:59 until they were closed by hand at 19:40, with `close_lane` through `~/wow335-work/vh-1207/close_stuck.py`.
- SIGINT does not reach a runner started with `&` from a non-interactive shell.

## Not verified

- The east-rim spot was not probed with `.raidtest los`; the ground there was only sampled.
- `boss_hp_min` still reads 100% for the summoned Cyanigosa. This is an observer gap.
