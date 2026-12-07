# vh_standoff: healers and ranged stand 16 yd off an open portal

Binary ws-vh-standoff d393bfc3..., route 1246ffbf..., 23:08-23:31 2026-12-07.

**7/8 kills**; realm 4 aborted (below), unrelated to the change. 7 deaths.

| | runs | deaths | spawn-kills | priest | mage | shaman | rogue | tank |
|---|---|---|---|---|---|---|---|---|
| vh_portal + portal2 + ghost (same inputs) | 24 | 18 | 5 | 3 | 6 | 6 | 2 | 1 |
| vh_standoff | 8 | 7 | 2 | 0 | 2 | 4 | 1 | 0 |

- The priest did not die once (3 in the 24 before). Too few runs to call it.
- The two spawn-kills left are outside the change: the rogue (melee, at the keeper; realm 3, 257 s) and the mage at
  an elite portal's spawn (realm 8, 692 s) - elites step out while the group waits there out of combat, and the
  trigger only acts in combat.
- The shaman's four deaths: Erekem's guards twice, elites, keeper trash - none at a spawn.
- "move from portal - OK" logged 1-16 times per run (action lists are sampled); no back-and-forth seen.

## Realm 4: aborted - waited by a body nobody could raise

- 1076 s: the mage died to a Portal Guardian and its trash on the east ledge.
- Cyanigosa then landed on the hold, her encounter in progress, out of combat.
- Resurrection is refused while an encounter is in progress (Spell::CheckCast, Spell.cpp:6043,
  SPELL_FAILED_TARGET_CANNOT_BE_RESURRECTED): the priest stood by the body, full mana, out of combat, and logged
  "resurrection - IMPOSSIBLE" 260 times.
- GroupReady kept counting the dead mage, so the leader went back and forth between the body and the ramp for
  300 s ("leading the group to the hold point") until the stall watchdog.

Fixed in vh_ready: the dead are not waited for while an encounter is in progress.
