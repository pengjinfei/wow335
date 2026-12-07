# VH change 4: in combat, damage dealers go to the seal first

## Evidence

In xevozz realm 6, at 998 s an Azure Binder (30663) and an Azure Mage Slayer (30963) stood at (1844.7, 806.8, 44.1) casting Destroy Door Seal. That spot is on the raised ledge by the door, 47 yd from the middle. The group engaged Cyanigosa in the middle at 1006 s and nobody went to the ledge. At 1036 s, with Cyanigosa at 41%, the seal broke and the event reset.

The dungeon-run strategy that drives route item 89 is the tank's and runs out of combat only (`+dungeon run` NON_COMBAT, mod-raidtest AttemptRunner.cpp:1530). In combat, the only priorities in the VH strategy were the portal keeper and the cell bosses. Nothing sent anyone to the seal.

## Change (playerbots, code)

- `VioletHoldSealInvader(bot, keep)` returns the casters of 58040 auras that are still on the Prison Door Seal (30896): the invaders actually draining it. It keeps the one already being fought, otherwise picks the nearest.
- Trigger `seal invader`: in combat, the bot is a damage dealer, and an invader exists.
- Action `attack seal invader`: `Attack(invader)`, at priority ACTION_RAID + 2, which is above the portal keeper (RAID + 1).
- Binary: ws-vh-seal (sha ca371d6b…), which contains changes 1 and 4.
- Route: unchanged from vh_door (ec4c3d36…; seal item 89 and Xevozz rim).
- Diffs: `playerbots-vh.diff` (this change) and `playerbots-full.diff` (all uncommitted playerbots changes).

## Metrics

- Seal breaches and kills, compared with vh_door.
- Invader-seconds at the seal per run.
- Time from an invader first casting 58040 to its death, split into in-combat and out-of-combat.
- Cyanigosa and boss-fight duration, to see whether damage dealers leaving costs boss time.
- Deaths while damage dealers are away. The healer and tank stay behind, so check whether the tank dies while the damage dealers are on the ledge.

## Risks

- All damage dealers leave the fight at once. Cyanigosa or a cell boss could get a longer fight, or the healer could lose line of sight to them on the ledge.
- Zuramat's multiplier zeroes AttackAction during Shroud of Darkness, so the change does nothing during it.
