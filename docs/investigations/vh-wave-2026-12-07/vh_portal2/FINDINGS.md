# vh_portal2: confirmation of change 5 (identical inputs to vh_portal)

Binary ws-vh-portal 0c0db2cf..., route 1246ffbf..., eight lanes, 22:15-22:35 2026-12-07.

**7/8 kills**, 0 seal breaches. Deaths: realm 5 wipe (6), realm 8 two, realm 2 one. vh_portal + vh_portal2: 15/16.

Xevozz came out in realms 2 and 7: both killed at the east rim in 43 s (6/6 across vh_door, vh_portal, vh_portal2).

## Realm 5 wipe: keeper trash met the group on its way to the south-east ledge

(Corrected 23:05. The first reading - the group waited by a dead elite portal that a newer portal had robbed of its
death reports - is wrong: instance_violet_hold.cpp opens the next portal only on ACTION_PORTAL_DEFEATED, 3 s after
the last one dies, so two portals never stand at once.)

- About 730 s, the group stood at the elite portal at location 4 (1890.6, 753.5, south ledge) when its three elites
  (30668, 32191, 30667) stepped out; they were dead by 751 s and the portal with them.
- The next portal opened at location 3 (1927.6, 758.4, south-east ledge); Portal Keeper 30893 was sampled from 767 s.
- The leader went back to the middle (760-765 s), then made for the keeper by the ramp and the south balcony
  ("approach item=2 target=Portal Keeper dist=57.1 los=false"). Its first invaders (787 s) met the group on the
  balcony at 1900, 756 (790 s); the leader stopped there (dist=40.2 los=false moved=false) and the keeper was first
  hit at 809 s, after another wave.
- The rogue died at 809 s (three of the five hitting him had appeared within 3 s), the priest at 813 s, then the
  rest; the tank last at 848 s.

The leader waits by the portal only while nothing of the wave is in the room; here it had gone back to the middle
after the elites and had to cross the room to location 3.

## Realm 8 and realm 2 deaths: keeper trash spawns on the group

- Realm 8, 863 s: the priest (full 17,050 hp) died to four single melee hits (4.8k, 4.2k, 4.2k, 3.7k) inside one
  second from the trash of Portal Keeper 30695 (30918, 30664, 30963, 30662), first sampled that same second at
  1890.0-1890.8, 757.9-758.9: the spawn ring 2 yd from portal location 4. She stood at 1891.2, 764.0, about 5 yd away.
- Realm 2, 941 s: the mage, full 16,473 hp, the same way: four hits from 30962, 30662, 30663, 30961 spawned at the
  portal (1892-1894, 755-757); he stood 3 yd from them.
- Realm 8, 1025 s: the shaman to Cyanigosa (Uncontrollable Energy 59281, Blizzard 59369, Mana Destruction 59374) with
  no heals: the priest had been dead since 863 s.

Four heroic trash spawning within melee range of a clothie kill it before anything can react. The group stands on the
portal because the keeper stays at it; healer and casters stand there because they follow the leader. Not new with
change 5 (the keeper was fought at the same spot before it), but not yet counted across batches.
