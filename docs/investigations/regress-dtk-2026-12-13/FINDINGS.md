# Cross-dungeon regression of ws-dtk-1213m (2026-12-14, home-mbp)

Binary ws-dtk-1213m (sha 1b42d513...), playerbots diff 126a4d6e... (DTK final inputs). Shared changes under test:
F1 (shaman fire elemental totem only on bosses in instances), F2 (core, Righteous Defense 31980), T10 (autorepeat
shots never stop a move), T13 (avoid aoe interrupts the bot's own movement-preventing channel). HoR left out (user).

| batch | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| q1 | VH kill, 1 death | GD kill | AK kill | AN kill | FoS kill | Nexus kill | HoS kill, 1 death | HoL kill |
| q2 | UP kill | UK kill | CoS kill | ToC kill | PoS kill | Nexus kill | AK kill | HoL kill |

16/16 kills, 0 aborts, 2 deaths (wipe_trace):
- VH realm 1, rogue at 793 s: a portal squad (Azure Invader/Binder/2 Mage Slayers) hit it in the same instant on
  spawn, plus the Portal Keeper's Arcane Volley splash. Same class as the UK regression's "portal spawned on the priest".
- HoS realm 7, rogue at 490 s: in front of Dark Rune casters fighting the tank - Forked Lightning splash 77%, Cleave 23%.
Neither member channels or shoots; no changed path involved. Replays not viewed.
