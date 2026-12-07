# vh_ready: GroupReady sees every member; no rez wait in encounters; Sinclari again after a breach

Binary ws-vh-ready 99de453d..., route fff754f9..., 23:36-23:55 2026-12-07. Source: playerbots-full.diff here.

**7/8 kills, no aborts** (vh_standoff 7/8 with one abort, vh_ghost 7/8 with one abort). 9 deaths, 2 spawn-kills.

| | runs | tank out of combat, members fighting, 8 s+ | aborts |
|---|---|---|---|
| vh_door + portal + portal2 + ghost | 32 | 12 | 1 (ghost realm 2, breach) |
| vh_standoff | 8 | 2 | 1 (realm 4, rez deadlock) |
| vh_ready | 8 | 1 | 0 |

- The one stretch left (realm 8, 820 s, 20 s): the leader in the middle logging itself "eating or drinking" /
  "mana low" while Portal Keeper 30893 hit the shaman for 18.6k. Not looked into further.
- No seal broke, so the Sinclari re-gossip was not exercised (one gossip per run).
- No rez deadlock seen; Cyanigosa was fought in all seven kills.

## Realm 2 wipe

- 714-726 s: the group crossed from the north side to the keeper portal on the south ledge behind the leader.
- 726 s: the priest, 10 yd from the portal and still walking in, died to four invaders that had just appeared
  (four hits inside 50 ms); the others died 775-815 s.
- The case vh_tankfirst is for: the others wait off the portal, not walk onto it with the tank.
