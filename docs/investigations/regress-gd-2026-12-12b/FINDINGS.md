# Regression ws-gd-1212f: findings

## Result: 15/16 kills, 1 abort, 3 deaths

| Round | Realm: dungeon, result |
|---|---|
| q1 | 1 VH kill 0 · 2 UK kill **1** · 3 AK **aborted** · 4 AN kill 0 · 5 FoS kill 0 · 6 Nexus kill 0 · 7 HoS kill 0 · 8 HoL kill 0 |
| q2 | 1 UP kill 0 · 2 DTK kill 0 · 3 CoS kill 0 · 4 ToC kill 0 · 5 PoS kill 0 · 6 HoR kill 0 · 7 PoS kill 0 · 8 FoS kill **2** |

- **PoS:** both runs killed with 0 deaths. The last regression's two PoS aborts were a config error, now fixed.
- **Swimmer guard (`yd under the leader`):** fired 0 times in all 16 runs, so the binary's one new shared-layer change does nothing outside GD.
- **Water fallbacks:** fired only in q1 AN (8 times), and that run killed with 0 deaths.
- **Deaths:** none is in a run where the guard or the water fallbacks fired.
  - **UK, mage, 241.9 s:** before the fight, a Dragonflayer Forge Master melees the mage (TARGETED 100%). The tank is 46 yd away drinking and looting. UK leftover; I have not found how the mob got onto the mage.
  - **FoS, shaman, 915.4 s:** splash from Bronjahm's Soulstorm (57%) and Magic's Bane (43%).
  - **FoS, tank, 1322.4 s:** splash from Devourer's Wailing Souls (100%). Both FoS deaths are known leftovers that the home-mbp FoS line (fos-2026-12-12) is working on.


## q1 realm 3, AK run 2705: aborted, no progress for 300 s at 697 yd

- **What happened:** From about 835 s, all five members stayed inside a 7 yd patch at (629–639, −815..−817, z 0.4–1.15), just above the edge of the AK ramp's navmesh island.
  - The tank logged "leading the group to the hold point of item=24 moved=true" 26 times. 103 `advance OK` lines were also logged; many are suppressed by TraceDue.
  - Several members keep coming back to the exact same point (632.27, −817.60, 1.15), the same spot across members. This looks like two nearest-point moves sending a unit back and forth between the same pair of points.
  - The followers' formation spots came out about 15 yd lower (z −12..−16), on the floor below. The floor guard refused all of them.
- **Not caused by this binary's changes:**
  - The swimmer guard fired 0 times. No one was in water; there was 1 gravity line (`no floor ... back to the navmesh`).
  - The 1212e water changes need water to act.
  - Earlier AK runs led to item 24 only 1–5 times before passing (regress-2026-12-11, regress-gd-2026-12-12).
- **Candidate cause, not proven:**
  - The candidate is the 12-08 `StepOntoDestinationPatch` ping-pong. It is the same shape as the 1208g Nexus leader bounce: two points that are each other's nearest point.
  - Its guard ("already on the target polygon within 2 yd") may not hold at this ledge.
  - Tracked as an AK issue: memories `ak-ramp-navmesh-island` and `ak-stall-band-pre-existing`. The stall band there is 826–947; 697 is new.
