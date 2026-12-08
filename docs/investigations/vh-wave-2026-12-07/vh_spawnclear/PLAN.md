# vh_spawnclear

One variable over vh_reflect2 (VH strategy only): while something is due out of the open portal (it has not yet
sent its keeper or elites; or the keeper's 20 s invader wave is 3 s off or 4 s past), non-tanks within 25 yd of the
portal or 22 yd of its walk's first 35 yd (violet_hold.h trash waypoints) move to a point 26/31 yd off it that sees it,
off the walk where one exists. Out of combat they wait off the portal from the moment it opens, not once the tank is there.

Why: the invaders/elites are level 80-81, detection 20 => 20 yd aggro radius; they attack whoever they first see in it
(npc_escortAI::MoveInLineOfSight), not the nearest; the 16 yd point was inside it. 12 of 13 deaths over vh_stairs..vh_reflect
(56 runs) were fresh spawns 2-20 yd from the portal (7 keeper invaders, 5 elites).

- Binary ws-vh-spawnclear 09577e3c… (also core rez, keeper-back (a), reflect + interrupt; awaitfollow committed).
- Metrics: deaths to fresh spawns (killers.py: keeper trash / elite squad), deaths overall, kills, kill time;
  non-tank distance to the portal at spawn (vh_wave2.py) should rise to >= 25.
- Risks: ranged out of range of a keeper on its portal (30 yd spells from 26-31 yd); oscillation at window edges;
  points below ledges without a walkable path.
