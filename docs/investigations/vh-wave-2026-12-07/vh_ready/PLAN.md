# vh_ready: three fixes on top of vh_standoff

Binary ws-vh-ready 99de453d...; route fff754f9... (vh_portal route + repeat=1 on the Sinclari gossip).

1. GroupReady looks at every member before giving its reason, the dead and the fought first (shared layer).
   vh_ghost realm 2: a mage 55 yd off, listed before the priest under a Portal Guardian, hid the fight; the tank
   stood out of combat in the middle 22 s while the priest and mage died. Tank out of combat with members fighting
   for 8 s or more: 12 stretches in 32 runs (door, portal, portal2, ghost), one of them in vh_portal2 realm 5's wipe.
2. The dead are not waited for while an encounter is in progress (shared layer): resurrection is refused then
   (Spell::CheckCast, SPELL_FAILED_TARGET_CANNOT_BE_RESURRECTED). vh_standoff realm 4: Cyanigosa in progress on the
   hold, the group by the mage's body 325 s, 260 "resurrection - IMPOSSIBLE", aborted.
3. Sinclari spoken to again after a broken seal (route repeat=1 on the gossip; she counts as back when offering it
   within 5 yd of her spawn - during the event she offers it from outside the door, 14 yd off). vh_ghost realm 2.

Measure: kills/8; tank-out-of-combat-while-fighting stretches (12/32 before); aborts; any breach and what follows.
Risk: 1 and 2 change every dungeon's group gate - cross-dungeon regression before merging.
