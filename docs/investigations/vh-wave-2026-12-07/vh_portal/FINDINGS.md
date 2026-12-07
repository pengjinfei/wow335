# Findings: vh_portal (change 5, wait at the open portal)

Batch: 8 runs, 20:33–20:55, binary ws-vh-portal (0c0db2cf; changes 1 and 5), route 1246ffbf (seal item 89, Xevozz at the rim, await=31011).

## Result: 8/8 kills

- Kill times: 951–1283 s.
- Deaths: 5 in total (realms 4, 5 and 7 one each; realm 8 two).
- Seal breaches: 0.
- Xevozz appeared twice (realms 4 and 6) and was killed both times, in 44 s and 42 s.

## Change 5 at work

- The leader logged "awaited at Teleportation Portal" with distances down to 0–10 yd.
- raidtest does not sample the portal (friendly), so the measure below is: from a keepers or elites first sample to its first sample in combat.

| Measure | vh_door | vh_portal |
|---|---|---|
| Elites, first sample to combat | 8.4 s (n=126) | 5.8 s (n=157) |
| Keepers, first sample to combat | 12.8 s (n=55) | 9.3 s (n=52) |
| Elites, first sample to death | 25.4 s | 23.9 s |
| Keepers, first sample to death | 35.6 s | 34.7 s |

The bias runs against vh_portal: with the group at the portal, units are sampled from the moment they spawn.

- The two vh_door wipes were on the south ledge portal. There were none here.
- Seal-seconds (rough): 0–236 per run, about the same as vh_door. The breach count is the reliable measure, and it is 0.

## Cumulative (heroic-vh-run-h5g, home-mbp)

| Batch | Result |
|---|---|
| baseline | 1 |
| pull-near | 0/8 |
| xevozz | 6/8 |
| door | 6/8 |
| portal | **8/8** |

## Not verified

- One batch only. A repeat with identical inputs is running (vh_portal2).
- The Xevozz merge margin is about 2 s.
- The realm 1 self-killed death in vh_door was not investigated.
- Change 4 (seal invaders in combat, ws-vh-seal) has not been run. It looks unneeded while breaches stay at 0.
