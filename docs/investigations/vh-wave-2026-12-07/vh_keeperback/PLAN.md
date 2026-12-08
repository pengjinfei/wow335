# vh_keeperback — the tank back to a keeper that stays on its portal

Base: vh_rez (core resurrection change, 8/8). Evidence vh_stairs2 realms 3 and 4: Portal Keeper 30695 stood 1–2 yd from
its portal the whole time and cast at the tank; the tank stepped 12–17 yd off ("portal spawn" drag) waiting for it to
follow; the rogue, free to melee it once it hit the tank, stood on the portal alone and the next invaders (3–4) killed
him in one tick. Every keeper type stays put some of the time (30695 14/94, 30893 17/99 within 3 yd of its spawn).

Change (one variable over vh_rez, `PortalSpawnTrigger` tank branch): once the tank is 14+ yd off the portal and the
keeper is still within 8 yd of it and not moving, that keeper is no longer dragged: the tank goes back into melee on it,
so the invaders step out beside the tank as well (user's option a, 12-08). A following keeper is moving or off the
portal and is dragged as before.

Binary `ws-vh-keeperback` d373f6de… (core.diff + playerbots.diff). Route unchanged. 8 runs, after the 12:00 reset.

Metrics: kills, deaths, deaths on a portal with a keeper alive, tank distance to a keeper that stays on its portal.

Instance reset pushed one year ahead on all 8 character DBs at 11:51 (servers stopped; run.py starts worldserver itself, so restart_realm.sh's step does not run).
