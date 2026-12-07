# vh_standoff: healers and ranged stand 16 yd off an open portal

Basis: across vh_door, vh_portal and vh_portal2, 8 of 25 deaths were "spawn-kills": a keeper's three or four
invaders appear within 2 yd of its portal every 20 s and kill a priest or mage at full health standing 3-5 yd off
inside a second. They include the first death of two of the three wipes (vh_door realm 5 at 198 s, vh_portal2
realm 5 at 809 s).

Change (playerbots VH strategy, on top of bf742070): trigger "portal spawn" - in combat, healer or ranged dps,
within 12 yd of a live, visible Teleportation Portal 31011; action "move from portal" (ACTION_MOVE + 5) - the
nearest of 16 points 16 yd round the portal whose ground is within 3 yd of the portal's height (same ledge) and
that sees the portal. Melee and tank unchanged.

Binary ws-vh-standoff d393bfc3...; route unchanged (1246ffbf...). The vh_ghost IsVisible change in the await is
reverted (its premise was wrong: the next portal only opens after the last one dies).

Measure: spawn-kills / deaths (baseline 8/25), kills/8, healer and ranged distance to the portal when keeper
trash appears, oscillation (move from portal executions per bot per fight).
Risk: the healer runs before healing (ACTION_MOVE + 5 is above heals); a point with no path; LOS from 16 yd to the
tank on the narrow ledges.
