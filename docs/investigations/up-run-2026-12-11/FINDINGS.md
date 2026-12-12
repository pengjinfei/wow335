# UP heroic full run — findings

## b1 baseline (ws-main-1211, main as of 12-11, route unchanged), 8 runs

| realm | run | result | deaths |
|---:|---:|---|---:|
| 1 | 2670 | wipe at Skadi | 8 (1 at Svala, 7 at Skadi) |
| 2 | 2655 | kill | 4 (all in the Skadi gauntlet) |
| 3 | 2666 | kill | 1 (gauntlet) |
| 4 | 2663 | wipe at Skadi | 12 (all in the Skadi gauntlet) |
| 5 | 2626 | kill | 2 (gauntlet) |
| 6 | 2595 | kill | 1 (gauntlet) |
| 7 | 2615 | aborted by me at 62 min | 3 (gauntlet); 2/5 alive at along=902 for >30 min, adds keep spawning, Skadi never lands |
| 8 | 2594 | wipe at King Ymiron | 1 gauntlet + 6 to Ymiron 26861 at (379–405,-330…-358) |

4/8 kills, 0/8 deathless. **Every run (8/8) lost someone in the Skadi gauntlet**, and the first gauntlet
death is always rogue 1158, killed by Warrior 26690 / Harpooner 26692 / Witch Doctor 26691 at
x 438–477, 40–86 yd from the tank (tank at the west trigger hold, x 382–418).

Mechanism (realm 3 traced, replay screenshot at 962 s checked): rogue triggers `skadi harpoon pickup`,
then `skadi harpoon launch` walks it straight east along y ≈ -512 at ~8 yd/s from (378,-513) toward
launcher 192177 (480,-524) — next to the add spawn (477,-485) and the start of the add path (479,-506).
It arrives alone in the add stream and dies before Grauf hovers. Same pattern as the 12 earlier runs
(r3 2667/2660, pullmargin/regress 1117/1118).

Not related to Skadi: realm 8 Ymiron wipe (6 deaths), realm 1 Svala rogue death at 367 s (Ritual Channeler).

## b2 — Skadi hold moved to the launcher end

See PLAN.md. Same binary, route line only.

| realm | run | result | deaths |
|---:|---:|---|---:|
| 1 | 2671 | kill | 1 (carrier, gauntlet) |
| 2 | 2656 | kill | 2 (Svala-area 26555 at 328 s; Ymiron 26861) |
| 3 | 2667 | kill | 1 (carrier) |
| 4 | 2664 | kill | 0 |
| 5 | 2627 | kill | 1 (carrier, gap 14) |
| 6 | 2596 | wipe in the gauntlet | 5 (carrier first, gap 48) |
| 7 | 2616 | kill | 1 (carrier) |
| 8 | 2595 | kill | 0 |

7/8 kills (b1 4/8), gauntlet deaths 8 (b1 30), no abort. The early-gauntlet risk did not show: no one died
before the first carrier. **The carrier still dies first in 5/8 runs**, 48–60 yd ahead of the tank in 4.

Realm 3 traced: the group now walks east fighting the add stream (tank x 337 → 420 by 910 s); at 910 s the
rogue picks up a harpoon at x 415 and walks 60 yd to launcher 192177 alone, dead 3 s after arriving
(17k hp, Witch Doctor + warriors at the spawn). The tank reaches 25 yd of a launcher in every run, 10–140 s
after the carrier left (realm 1 1035 s, 3 975 s, 5 1069 s, 7 939 s, 8 1009 s).

Next (b3, needs a compile): the carrier waits with the group until the main tank is within 25 yd of the
launcher it would use (`SkadiCarrierWaitsForTank`); while waiting, the SkadiMultiplier no longer freezes its
movement, so it follows the group. Tank dead → old behaviour.

## b3 — carrier waits for the tank (ws-up-1211a)

| realm | run | result | deaths |
|---:|---:|---|---:|
| 1 | 2672 | wipe at Skadi (closed as no progress) | 5: healer to Freezing Cloud 28351 at 1069 s, then Skadi killed the rest |
| 2 | 2657 | kill | 1 (Scourge Hulk 26555 at (471,-450), after Skadi) |
| 3 | 2668 | kill | 0 |
| 4 | 2665 | kill | 0 |
| 5 | 2628 | kill | 1 (King Ymiron) |
| 6 | 2597 | kill | 0 |
| 7 | 2617 | kill | 1 (King Ymiron) |
| 8 | 2596 | kill | 1 (King Ymiron) |

7/8 kills, 3/8 deathless. **Carrier deaths 0/8** (b2 5/8, b1 8/8); gauntlet deaths 1 run (b2 4 runs).
Trigger → Skadi landing 135–177 s (b2 101–177 s): waiting for the tank did not lengthen the gauntlet.

Realm 1: the healer (1157) stood at (440.1,-513.0) from 1051 s; at 1062.5 s the group dropped out of
combat between gauntlet packs, at 1063.6 s a Freezing Cloud (trigger at 440.1,-510.2, 2.9 yd away) hit it,
and at 1065.5 s it sat down to eat (`A:eat - OK`) and died at 1069.6 s (4656 + 6×2328). The same death
happened in b1 realm1 (out of combat, eating) and b2 realm6 (out of combat), each followed by the wipe.
Cause: `SkadiFreezingCloudTrigger` found Grauf with FindThreatTarget, so out of combat it never fired.
Next (b4): find Grauf by FindNearestCreature like the other Skadi triggers.

Remaining after Skadi: King Ymiron killed someone in 3/8 runs (b2 1, b1 1 wipe).

## b4 — freezing cloud trigger without threat (ws-up-1211b): worse

| realm | run | result | deaths |
|---:|---:|---|---:|
| 1 | 2673 | kill | 0 |
| 2 | 2658 | kill | 0 |
| 3 | 2669 | kill | 0 |
| 4 | 2666 | wipe in the gauntlet | 10 (healer to Witch Doctor at (485,-523) first) |
| 5 | 2629 | kill | 1 (Ymiron Bane) |
| 6 | 2598 | kill | 0 |
| 7 | 2618 | kill | 2 (Svala-area rogue at 367 s; Ymiron Bane) |
| 8 | 2597 | kill | 1 (rogue to Freezing Cloud) |

7/8 kills, 4/8 deathless, but the segment the change touches got worse: cloud hits per run 0–36
(b3 2–8), cloud damage up to 70k (b3 ≤ 21k), trigger → Skadi landing 135–221 s (b3 135–177 s).

Why: Grauf flies passive and is never on anyone's threat list, so with FindThreatTarget the freezing-cloud
avoid action **never ran in the gauntlet at all**, in or out of combat; b1–b3 relied on `skadi breath side`
only. b4 switched it on and exposed the action: it stepped away from the nearest breath trigger whether or
not it held a cloud. Triggers stand every 5 yd in two rows (y ≈ -510 and -516); a bot at y -516 on the
breath-safe side was pushed off a clean right-row trigger into the left-row cloud, then breath-side pulled it
back (b4 realm 8 rogue: y -511.7 ↔ -516 each second, 7 cloud hits from trigger 131, dead at 1045 s).

Cloud: 60020 is a persistent area of radius 3 yd (SpellRadius 15) at the trigger.
Next (b5): the avoid action considers only triggers with the cloud aura and moves (MOVEMENT_FORCED) to a spot
≥ 5 yd from every clouded trigger, straight away from the nearest one first, reachability checked with
EncounterHelpers::CanTakeStepTowards.

## b5 — avoid only clouded triggers (ws-up-1211c)

8/8 kills, 6/8 deathless, **0 deaths in the Skadi segment**. Cloud hits per run 0–6, damage ≤ 13k
(b3 2–8 / ≤ 21k, b4 0–36 / ≤ 70k); trigger → Skadi landing 103–187 s. Remaining deaths: realm 1 King Ymiron
Bane (1160 at (392,-333)), realm 6 rogue at Svala (294,-356) at 450 s (same spot as b1 realm1 367 s and
b4 realm7 367 s).

## b6 — non-tanks step out of Ymiron's Bane (ws-up-1211d)

8/8 kills, **7/8 deathless, 0 Ymiron deaths**. Bane on non-tanks: 6 hits / 24k (b1–b5: 30–63 hits,
122–233k per batch); tank 35 hits (b1–b5 24–53). Ymiron fight 75–96 s (b1–b5 67–102 s): stepping out
did not lengthen it. Gauntlet 135–178 s, cloud hits 2–10.

One death: realm 7, enhancement shaman (1160) at 919 s, early in the gauntlet at (371,-507), 2 yd from the
tank — a Ymirjar Warrior meleed it for ~21k in 15 s (the mage was at 1k hp too). Same family as b4 realm 4
(healer meleed at the launchers, tank 5 yd away): adds on non-tanks the tank does not take. 2 in 48 runs.

Next: b7, same binary and route, to see whether this holds, and collect gauntlet-aggro and Svala samples.

## b7 — repeat of b6, no change

7/8 kills, the 7 kills all deathless; b6+b7 = 14/16 deathless. Ymiron, Skadi landing and Svala: 0 deaths.
One wipe, realm 1 (run 2676), in the early gauntlet:
- 820 s: four warriors (332/333/337/338, plus 331 and 336) walk the gauntlet path west, stacked at (410,-510),
  out of combat; the group walks east to the new hold (tank 367 → 391, healer 353 → 376, following).
- 821.9 s: add 336 engages the tank (4.7 yd). 0.3 s later 331/332/333/337/338 all engage **the healer**
  at 15–18 yd, although the tank stands 0.1–2 yd from them; their threat on the healer is 0 (`t1=1157:0`).
- 823.3 s: four warriors hit the healer at once (5.1k + 4.0k + 4.2k + 4.8k), dead in 1.2 s from engage.
  No reaction is possible in that time; the tank had just hit 336.
Same family: b4 realm 4 (witch doctor + warrior engage the healer at 16 yd, tank 14 yd from them) and
b6 realm 7. 3 in 56 runs since the hold moved east, 2 of them wipes.
Open: why packmates that join the tank's fight pick the 0-threat healer (not the assist target, not the
nearest). Candidates: heal threat forwarding, or zone combat from Skadi's combat trigger.

## b8 — gauntlet tank opener: Avenger's Shield on packs, Consecration on 2+, no Divine Plea (ws-up-1211e)

8/8 kills, 7/8 deathless, 0 gauntlet deaths; the one death is realm 7 at 154.8 s (enhancement shaman to a
Dragonflayer Fanatic 26553 in the first trash, 3 yd from the tank) — not looked at yet.
But the segment metrics did not move, so the clean gauntlet is within noise (base rate 3 in 56 runs):
| batch | gauntlet engages on non-tanks | packs (≥3 engages in 1.5 s) | pack → first tank AoE (median / p75 / max) | AoE before engage | tank mana p10 |
|---|---|---|---|---|---|
| b5 | 41/192 (21%) | 19 | 2.0 / 2.4 / 5.0 s | 0 | 0.61 |
| b6 | 38/195 (19%) | 20 | 1.6 / 2.4 / 4.7 s | 1 | 0.54 |
| b7 | 48/187 (26%) | 20 | 1.6 / 2.0 / 2.1 s | 1 | 0.54 |
| b8 | 37/198 (19%) | 19 | 1.5 / 3.6 / 26.1 s | 5 | **0.04** |
The opener fired (5 packs met with AoE at or before engage vs 0–1), but the share of engages on non-tanks is
unchanged, and blocking Divine Plea drained the tank (mana p10 0.54 → 0.04; one pack waited 26 s for AoE).
Verdict: Divine Plea block is harmful → revert. The opener is neutral. Packs choosing a 0-threat non-tank at
engage (≈20% of gauntlet engages) is still the open question; the tank's AoE cannot beat a 1.2 s kill.

## Core read: why gauntlet adds pick a 0-threat non-tank (after b8, no batch)

Divine Plea block reverted → binary ws-up-1211f (sha 9fd74b64…, diff sha b0499960…), not run yet.
- Not the path-end SetInCombatWithZone: path 2669000 ends at (318.2,-503.9); b7 r1 adds engaged at x≈393.
- Not assistance: CreatureFamilyAssistanceDelay = 2000 ms, radius 10; the 5 engaged 290 ms after the first.
- The healer cast nothing 821–822.3 s (only `drop target`, follow); it was 15 yd behind the tank.
- It is proximity aggro: SmartAI::MoveInLineOfSight → CanStartAttack (within GetAggroRange = detection_range 20 yd
  at equal level, LOS) → AttackStart(who) with threat 0. It runs for whichever player the relocation notifier visits
  first, not the nearest. b5–b8: 157/164 gauntlet engages on non-tanks had the victim within 20 yd; in 101 of them
  another member was >1 yd closer. Retail-like behaviour, not a core bug.
- So the cause is geometry: walking packs (8.5 yd/s, westward) meet the group head-on while the healer follows
  15 yd behind the tank, i.e. inside the packs' 20 yd aggro radius when the tank picks up the first add.

## b9 — non-tanks stop at 25 yd from an unengaged gauntlet add (ws-up-1211g)

8/8 kills, 7/8 deathless. Gauntlet deaths 0. The one death: realm 8 at 830 s, fire mage to Gortok's Impale (59268)
and Withering Roar while out of the healer's sight (healer 36 yd back in the hallway; `reach party member to heal`
FAILED for 5 s, cause not logged on map 575; reach-heal failures at that spot are rare across b5–b9).
Segment metrics unchanged: non-tank engages 43/199 (22%; b6–b8 19–26%), healer >40 yd from tank 1.4% (b6–b8 2–6%),
gauntlet length unchanged. The stop fired only 2–4 times a run. Reverted (source back to the ws-up-1211f diff).
Engage location b6–b9: non-tank share is high at x≈400 (52/190, the walk east meeting packs head-on; both gauntlet
deaths since b6 were here, x 371 and 393) and x≈480 (61/248, the hold, where adds start their path).
Why 25 yd failed: the pack is already ~10 yd from the tank by then, the gap does not grow.

## b10 — stop at 45 yd, only while within 28 yd of the tank and the tank is nearer the add (ws-up-1212a)
sha 6ad3633d…, diff sha c2d25fd3…. Expected gap at contact ≈ 15 + 7·(45−15)/15.5 ≈ 28 yd.

## b10 result
7/8 kills (realm 1 aborted), 6/7 kills deathless. Walk-phase engages (add x<415) on non-tanks 5/67 (7%) vs b6 39%,
b7 43%, b8 12%, b9 23% — the targeted segment moved. All engages on non-tanks 17%. Healer >40 yd 0.6%.
But the gauntlet got longer (140–213 s vs 115–167 s), and:
- realm 1 abort (no progress 300 s at 1014 yd): adds 332–334 stood still out of combat at the launchers
  (478–482,-507…-514) for 20+ s; the healer, 25–34 yd from the tank, saw them within 45 yd with the tank nearer and
  held at x≈431–439. The leader at the hold point never gathered the group → "skip item=17 … hold never gathered"
  (DungeonRunActions.cpp:445) → walked the route on to the north, Skadi reset. Own regression (two layers waiting on
  each other).
- realm 7 death (1137.6 s, shaman): walked through three clouded breath triggers (480,-526 → 472,-513) in 3 s, 15.4k
  Freezing Cloud + 5.6k warrior, no heal in that window. Not tied to the hold.
## b11 — hold back only for walking adds (`add->isMoving()`) (ws-up-1212b, sha 7bfcdb1f…, diff sha 17b37d82…)

## b11 result (ws-up-1212b, hold back for walking adds only)
8/8 kills, 6/8 deathless, 0 gauntlet deaths, no stall ("hold never gathered" 0 in 8). Gauntlet engages on non-tanks
19/190 (10%; b5–b9 19–26%), walk phase 7/61 (11%), gauntlet length back to 92–165 s, healer >40 yd 3.0%.
Hold fired 2–8 times a run. Keep.
Deaths (both the rogue, neither in the gauntlet):
- realm 8, 243 s, early trash: Dragonflayer Deathseeker #92 had turned to the rogue (assassination burst), melee
  8.5k + Deathseeker #91's Cleave on the tank splashing 7.0k + Chain Lightning 3.8k in 0.3 s.
- realm 6, 406 s, Svala's ritual. Same death in b1 r1, b4 r7, b5 r6: always the rogue, always at the channelers
  below the altar (z 90), healer upstairs at 57–59 yd (z 105) in every case. Mechanics (boss_svala.cpp + Spell.dbc):
  channelers carry Shadows in the Dark 59407 (heroic), a proc on being struck (procFlags 0x222a8) that puts 59408,
  a 3 s shadow DoT, on the attacker; the rogue's hits and poisons re-applied it ~30 times, ticks 4.9k → 7.3k → 9.4k.
  The sacrificed player itself is never damaged in this core (the ritual-strike damage lands on the Ritual Target
  creature), so in most runs nobody touches the channelers and nothing happens. Options (need the user): the healer
  follows down to the altar during the ritual, or DPS leave the channelers alone. Not changed tonight.
## b12 — repeat of b11, same binary, for samples

## b12 result (repeat of b11)
8/8 kills, 7/8 deathless, 0 gauntlet deaths, no stall. Gauntlet non-tank engages 22/193 (11%), walk phase 2/55.
b11+b12: 13/16 deathless; the three deaths: rogue at Svala's channelers ×2 (b11 r6, b12 r1 — 5th case overall),
rogue to early-trash Deathseekers ×1. The gauntlet change holds.
## b13 — Svala: the healer goes down to (285,-326,86.4) while a channeler lives (ws-up-1212c)
sha d1ab3d2a…, diff sha a226c85a…. Option 1 of the two put to the user (the human way: heal the ones killing the
channelers); taken overnight because it changes nothing upstairs and option 2 leans on the core's harmless sacrifice.
Spot = where healers that walked down the ramp stood in b2 r2, b5 r2, b8 r4, b9 r1, b10 r5 (25–30 yd from the
channelers). Metrics: healer distance to the altar during the ritual, rogue deaths at the channelers, kills.

## b13 result (healer goes down during Svala's ritual)
8/8 kills, 6/8 deathless. In every run where the healer was not the one sacrificed it reached the spot by +10 s
(24–26 yd from the altar, z 86). Both deaths: the rogue at the channelers in the two runs where the healer was the
sacrifice (paralyzed at the altar; Shadows in the Dark on the rogue 17.5k and 4.3k+). Across b1–b13 (by who was
sacrificed): tank 21 runs, rogue went in 20, died 4 (all before b13); healer 14 runs, rogue went in 9, died 2 (b13
r4, r6; also b12 r1); mage 17 / shaman 27 / rogue 25 runs: rogue rarely went in, died 0. With the healer down
(b13, non-healer sacrifices) rogue Shadows damage 1.3–5.4k, no deaths.
## b14 — plus: nobody hits a channeler without a healer able to act within 40 yd (ws-up-1212d)
sha 88847067…, diff sha b8c82fdc…. Trigger `svala channeler no cover` → `svala channeler stop` (stop melee,
interrupt, clear target) at ACTION_RAID+5; SvalaMultiplier zeroes actions aimed at a channeler without cover.

## b14 first try — crash (kept as b14-crash/)
ws-up-1212d segfaulted on realm 4 at Svala (~355 s): SvalaChannelerAimedAt read GetEntry() through the "current
target" value, a raw pointer left dangling by a despawned channeler (crash report in b14-crash/). The monitor
stopped; I sent `raidtest stop` + `server exit` to the other 7 realms (b14-crash/commands.jsonl) and killed the
relays. Fixed in ws-up-1212e (sha 1ee28300…, diff sha 4420bb50…): channelers are matched by pointer against a fresh
grid list of live ones, never dereferenced; same for the multiplier's action target.

## b14 result (ws-up-1212e): 8/8 kills, 8/8 deathless
Ritual by sacrifice: healer 1157 once (r1) — rogue did not hit the channelers, only the tank took 2.2k; mage 3,
shaman 3, tank 1. Rogue Shadows peak 23.5k (r4, healer below with it) survived. First fully clean batch.
## b15 — unchanged repeat of b14 for the 16-run streak

## b15 result (repeat of b14): 8/8 kills, 7/8 deathless
Death: realm 4 rogue at the channelers, 393.7 s, tank sacrificed, healer at the spot 23 yd away and healing
(penance, flash heal, mending). Channeler 261's DoT kept ticking and ramping after 261 died (source logged as 0, same
3 s cadence: 5.3k, 7.6k, 1.8k, 10.6k, 9.4k); the rogue then hit channeler 259 and took a second (3.1k, 8.4k). 15.4k →
4.8k in one second at 391 s. Two-source cases b11–b15: 20, 1 death (this); the 4 one-source deaths were all without
heal cover (fixed in b14).
## b16 — plus: nobody hits a channeler other than the one whose Shadows they carry (ws-up-1212f)
sha 548da136…, diff sha 8bcacba3…. `SvalaChannelerBlocked` = no heal cover, or `HasAura(59408)` without
`HasAura(59408, thisChanneler)`; used by the stop trigger and SvalaMultiplier. Streak restarts at b16.

## b16 result (ws-up-1212f): 8/8 kills, 7/8 deathless; Svala 0 deaths
Svala: no two-channeler Shadows on any non-tank; rogue peak 16.1k (r1). The tank still collects 3 sources (Consecration
and Holy Shield strike the channelers without an action aimed at them) — harmless (≤6.9k).
Death: realm 2 healer at 672.8 s in the pack before Gortok (241,-448): Bloodthirsty Tundra Wolf cast Fixate (49026,
smart_scripts every 19–23 s, random target) on the healer at 664.5 s; tank, rogue and shaman were all on the wolf; the two
Ymirjar Flesh Hunters (ranged, never tanked) kept shooting the healer; finish = 2 Multi-Shot + Shoot, 12.9k in 0.6 s at
6.7k HP. The healer healed itself (flash heal, renew), PW:S blocked by Weakened Soul. Wolf/hunter damage on non-tanks is
20–50k in all 72 runs b8–b16; this is the only death from it. Candidate (shared, not done tonight): disc priest casts
Pain Suppression only on the main tank (DiscPriestStrategy.cpp:108), never on itself.
## b17 — unchanged repeat of b16

## b17 result (repeat of b16): 8/8 kills, 5/8 deathless, 4 deaths
- r1 mage at Gortok (818 s): Gortok 59268 7.2k, mage at 7.5k unhealed 10 s before.
- r4 rogue (721 s) and r6 mage (491 s): wolf + Flesh Hunter packs (wolf Fixate). Wolf-pack deaths: 0 in b8–b15
  (64 runs), 3 in b16–b17 (16). Not from the Svala change: the channelers despawn 25 s after the ritual and no Svala
  rule fires later (checked heal-spot actions after +60 s: none). Treated as variance, watched.
- r6 mage again (1067 s, after a revive), out of combat and drinking at the Skadi hold (482.3,-514.7): Freezing Cloud
  17.5k over 6 s from creature 30684 Harpoon Loot Sparkles at (481.3,-510.4). Core: the left-pass area spell 47574
  has no target condition (47594 has `31 3 28351`), so it also clouds the gauntlet adds and the sparkles over dropped
  harpoons — damage by emitter b10–b17: 28351 406 hits, 26691 28, 30684 25, 26690 19, 26692 9. The bot dodge only
  looked at 28351. Harpooners now die at the moved hold, so sparkles lie next to it. Non-tank cloud damage per run from
  other emitters: b14 1.5k, b15 2.5k, b16 0.3k, b17 5.2k (breath triggers 8–13k).
  Root fix would be a core condition row for 47574 (needs upstream evidence; not done, for the user).
## b18 — plus: cloud trigger and dodge see Freezing Cloud on every emitter entry within 20 yd (ws-up-1212g)
sha 37344a8b…, diff sha 7c3404a7…. `SkadiFreezingClouds` (28351, 30684, 26690–26692, HasAura(Freezing Cloud)).
Metric: non-tank Freezing Cloud damage per run by emitter (other vs trigger), deaths in clouds.

## b18 result (ws-up-1212g): 8/8 kills, 8/8 deathless
Non-tank Freezing Cloud damage per run from non-trigger emitters: 0 (b14–b17: 1.5k, 2.5k, 0.3k, 5.2k); from breath
triggers 9.9k (8–13k before). Streak 8.
## b19 — unchanged repeat of b18

## b19 result: 8/8 kills, 8/8 deathless — closure
b18+b19 = 16 consecutive full runs, all kills, 0 deaths, 0 aborts on ws-up-1212g (sha 37344a8b…, playerbots diff
sha 7c3404a7…). The diff is UP-only (src/Ai/Dungeon/UP/*, 575 route); the UP strategy loads only on map 575, core and
raidtest are unchanged → no cross-dungeon regression needed. Uncommitted, awaiting the user.
Open for the user: (1) core condition row for 47574 (left Freezing Cloud area → target 28351 only);
(2) disc priest Pain Suppression on itself (shared; wolf Fixate deaths b16 r2, b17 r4/r6);
(3) Svala approach (healer goes down; no channeler without heal cover; no second channeler's Shadows).

## Wrap-up (12-12, merged to main)
- Core: `data/sql/updates/pending_db_world/rev_1797036402917175000.sql` adds the missing condition
  `13/1/47574/31/3/28351` (left Freezing Cloud area → Breath Trigger only), mirroring 47594. The omission came from
  TrinityCore's 2016 Skadi update (`2017_02_18_26_world_2016_08_25_06_world.sql` conditions 47593/47594/47563, not
  47574), which AC ported as `2026_03_24_02.sql`. No sniff; a reasoned fix from the right/left symmetry and the clouds
  seen on 26690–26692/30684. 47574 has no heroic id (only the aura 47579 → 60020), so one row covers both modes.
  Dry-run in a rolled-back transaction on acore_world: imports cleanly. The world DB updater (EnableDatabases 7) applies
  it on the next worldserver start. **Not batch-verified** (user's call).
- Bot side kept as tested: the cloud trigger and dodge still read every emitter entry, which costs nothing once the
  core condition is in and still covers a core without it. Only the comments were updated.
- Cleanup: removed the temporary `skadi-hold` LOG_DEBUG from SkadiHoldBackAction; wrapped one >120-col line. No other
  diagnostic code in the diff; core and raidtest carry no diagnostics.
- Left open (recorded, not fixed):
  1. Wolf Fixate (26672, 49026 every 19–23 s on a random target) plus two untanked ranged Flesh Hunters (26670) kill
     the fixated player: b16 r2, b17 r4, b17 r6 — 3 deaths in 32 runs on the final code path, 0 in b18/b19 and 0 in
     b8–b15 (64 runs). Unchanged by this work, so the b18/b19 zero is not a fix. Candidate: disc priest Pain
     Suppression on itself / non-tanks (shared class code, every dungeon; needs the user's go-ahead and a
     cross-dungeon regression).
  2. Gortok (b17 r1, 818 s): the mage went 10 s at 7.5k without a heal and died to Gortok 59268 (7.2k). Seen once,
     not investigated.
