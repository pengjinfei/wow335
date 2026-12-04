# Tribunal: why the mage dies (logs only, 2026-11-16)

Data: all 25 HoS full-run batches under this evidence dir (93 Tribunal fights, 3021 protector spawns). No server, no build.
Scripts here; run from the repo root with `--route` first where they take it.

## Protector targeting (prot.py, prot2.py, prot4.py)
- At spawn `SetInCombatWithZone` engages every player at zero threat; the first victim is the first player in the map
  list: the shaman in 2979 of 3021 spawns. The mage is the first victim in 15. "Goes straight for the mage" is wrong.
- 526 switches onto the mage. At the switch the tank had never touched that protector in 177, had touched it but was on
  another target in 232, was on it in 117. Hand of Reckoning was on cooldown in 381.
- A protector stays on the mage median 2.0 s (p75 4.0 s); 272 go back to the tank (108 after a taunt), 88 end with the mage dead.

## Mage deaths (magedeath*.py, iceblock.py)
- Mage dies in 46 of 93 Tribunal fights, first death in 33; 20 of those 46 fights wipe.
- Last 10 s: 83% of damage from protectors; 2-3 distinct protectors in 36 of 46; median 18.2k taken vs 15.6k max hp;
  median 1 heal landed on the mage (zero in 15). The single healer (priest) spreads heals: tank 92, mage 60, rogue 50,
  shaman 47 in those windows. Priest in combat engine 18 of 22 samples.
- Tank is close: tank-mage distance at death median ~8 yd. The protectors hit the mage next to the tank.
- Ice Block (45438, known, 5 min cd) was ready in 29 of 46 deaths (never cast before, or last cast > 300 s ago) and was
  cast in none of the last 10 s. 36 of 46 deaths have no 1 s hp sample under 20%: hp goes from above the
  "critical health" trigger to dead between two samples, so the trigger never sees it.
- Mirror Image is used (85 casts in 93 fights).

## Tank AoE threat (prot3.py)
Casts per minute in Tribunal: consecration 2.9 (cap 7.5), hammer of the righteous 0.4 (cap 10), avenger's shield 1.2 (cap 2),
hand of reckoning 2.5, righteous defense 2.1. Tank mana median 87%, p10 53%: not mana-bound.
A HotR priority change was tried on Slad'ran on 2026-09-17 and was net negative (see TankPaladinStrategy.cpp comment).

## Not checked
- Tick-level: whether consecration was ready and lost to another action in Tribunal (needs LogInGroupOnly=0 traces).
- Mage threat on each protector (threat tables are not logged; damage is a proxy).

## Taunts spent at wave open (wave.py, rd.py)
- 1127 protector waves. Within 6 s of a wave the tank casts Righteous Defense in 913 (first spell in 458), Hand of
  Reckoning in 790, Avenger's Shield in only 217. RD targets at wave open: shaman 477 - the zone-combat first victim.
- A taunt only matches the highest threat (`ThreatManager::MatchUnitThreatToHighestThreat`). At spawn every player is at
  ~0 threat, so these taunts give the tank ~0 threat plus a forced 3-6 s; after that the mage's AoE threat wins.
  Protector age at a switch onto the mage: median 7.2 s, p25 3.9 s - right after the forced window.
- When protectors start on the mage before it dies, RD is on cooldown in 34 of 46 deaths (cast in 2).
- Priorities: "righteous defense on party" ACTION_HIGH+35 (55) beats "avenger's shield" on light aoe ACTION_HIGH+5 (25).
Candidate (not built): skip RD/HoR when the victim's threat on that creature is not above the tank's (the taunt adds
nothing; a damaging opener does), so the wave opens with Avenger's Shield/consecration and taunts stay ready for peels.
