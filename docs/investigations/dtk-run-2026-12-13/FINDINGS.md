# Drak'Tharon Keep heroic full run - findings (2026-12-13, home-mbp, branch dtk-2026-12-13)

## Result: stable - b20 + b21 16/16 kills, 0 deaths, 0 aborts (ws-dtk-1213m + route T11b-d)

Final inputs: core b852136f6 + F2 (uncommitted), playerbots e9344565 + F1, T1, T4, T5/T5b, T7, T8, T10, T11-T11d, T12,
T13 (uncommitted), raidtest 557d7a3. Binary sha 1b42d513..., playerbots diff sha 126a4d6e....

ws-dtk-1213c first met the criterion (b3 + b4 16/16, 0 deaths); b5 then lost two members to causes outside the
change it tested, so the line went on (F1, T3 v2, ...) until two clean batches on one binary and route (b20 + b21).

| batch | binary / inputs | kills | deaths | aborts | note |
|---|---|---|---:|---:|---|
| b1 | ws-dtk-1213a = fork main e4031b7d | 8/8 | 3 | 0 | rogue first hall (Belcher Cleave splash); shaman + mage after King Dred (fire elemental pulled two raptors) |
| b2 | ws-dtk-1213b (+T1) | 8/8 | 0 | 0 | skeleton taunts 2-5 per fight |
| b3 | ws-dtk-1213c (fork main 2165996f + T1 + T2) | 8/8 | 0 | 0 | |
| b4 | ws-dtk-1213c | 8/8 | 0 | 0 | |
| b5 | ws-dtk-1213c + route T3 v1 | 8/8 | 2 | 0 | shaman: fire elemental pulled cluster 2 mid-fight; rogue: Trollgore Corpse Explode |
| b6 | ws-dtk-1213d (+F1, T3 v2) | 8/8 | 0 | 0 | elemental engages 0 |
| b7 | ws-dtk-1213d | 8/8 | 1 | 0 | mage: Trollgore joined the cluster-1 fight early (Righteous Defense's 100 yd trigger, F2) |
| b8 | ws-dtk-1213e (+F2 core) | 8/8 | 3 | 0 | rogue + shaman at pack 1207 (walked into, T5); rogue at Tharon'ja's 55% threat wipe (T6) |
| b9 | ws-dtk-1213g (+T4, T5, T6) | 8/8 | 0 | 0 | Corpse Explode hits 0; T6 never acted (members stunned); 1207 opened by CC, tank 5.3 s late |
| b10 | ws-dtk-1213h (fork main e9344565 + T5b, T7, T8; T6 reverted) | 8/8 | 0 | 0 | King Dred room tank 2% (priest out of sight) |
| b11 | ws-dtk-1213h | 8/8 | 1 | 0 | rogue, first hall: three cleaves in 1 s from mobs on the tank (T9) |
| b12 | ws-dtk-1213h | 8/8 | 2 | 0 | realm 7 tank + shaman, King Dred room: priest wanding, walk to sight cut by Shoot (T10) |
| b13 | ws-dtk-1213j (+T9, T10, D1) | 7/8 | 5 | 0 | realm 8 wipe, first hall: patrolling Belcher aggroed a member at the hold (T11); T9 no effect |
| b14 | ws-dtk-1213k (T10 + route T11; T9, D1 reverted) | 8/8 | 0 | 0 | realm 3 King Dred room tank 7%: Bellowing Roar feared the priest (T12) |
| b15 | ws-dtk-1213l (+T12) | 8/8 | 0 | 0 | T12: priest roar-feared 7.6 -> 4.4 s/run; late north Belcher 7/8, realm 7 tank 12% (T11c) |
| b16 | ws-dtk-1213l | 7/8 | 5 | 0 | realm 1 wipe, first hall: late Belcher pulled at 35 yd beside cluster 2, 8 mobs (T11c) |
| b17 | ws-dtk-1213l + route T11b (away= dropped) | 8/8 | 1 | 0 | realm 7 mage, Novos: Evocation channel held it in Blizzard (T13); realm 8 late Belcher + 7 mobs, tank 7% |
| b18 | ws-dtk-1213m (+T13) + route T11c | 8/8 | 0 | 0 | late Belcher 5/8, none with cluster 2; T13 cut one Evocation in a Blizzard (1 tick) |
| b19 | ws-dtk-1213m + route T11c | 8/8 | 1 | 0 | realm 4 shaman, first hall: cluster 1 fought on the group's hold, Chain Lightning in the tank's pull phase (T11d); died twice (Reincarnation) |
| b20 | ws-dtk-1213m + route T11d | 8/8 | 0 | 0 | cluster-1 mobs on non-tanks 1 unit-s (b14-b19 24-73) |
| b21 | ws-dtk-1213m + route T11d | 8/8 | 0 | 0 | 0 unit-s; with b20 the 16 |

Baseline before this line: 10 archived DTK runs (12-11..12-13 regressions), 9 kills, 1 wipe (first hall), deaths in
4 of 10 (Tharon'ja skeleton phase 2, King Dred room 1, first hall wipe).

## Changes (uncommitted on dtk-2026-12-13; chains, counts and probes in PLAN.md)

- T1 (DTK layer, DTKStrategy.cpp): the skeleton-phase trigger asked for `"taunt"` - only the warrior context has it;
  DTK registers its skeleton Taunt (49613) as `"tharonja taunt"`. Tharon'ja's script calls ResetAllThreat at 55% and
  when the flesh phase ends, so with no taunt he turned on the Slaying Strike users. Skeleton Taunts per fight 0/9 ->
  2-5 (b2-b4, every fight that reached the phase); deaths in the skeleton window 2/9 -> 0/24.
- T2 (route): first-hall packs 301-315 and 360 `cc=0`. The priest's Shackle Undead opened cluster 1 from 26-33 yd in
  14/18 (b1+b2), the pack ran at the priest (first victim 16/16), the tank stepped forward to take it and came within
  ~17 yd of cluster 2 - both clusters became one fight in 16/16. After: shackle opener 1/16, first victim the tank
  16/16, cluster 2 a separate fight 40-60 s later in 16/16. The shaman's fire elemental opening a pack out of combat
  fell 4/16 -> 1/16 (pack 360 sat beside the merged fight).
- T3 (route): cluster-2 pull spot moved out of aggro - see below.
- F1 (shared, shaman; reviewed): in an instance Fire Elemental Totem only on a dungeon/world boss, and Totemic Recall
  no longer spares it in an instance. The Greater Fire Elemental is a guardian with an aggressive AI of its own
  (pet_shaman.cpp). DTK b1-b5: summoned on the first-hall trash and King Dred every run, packs engaging it first in
  19/40 runs, 3 deaths. b6: casts only on Trollgore and King Dred, engages 0/8. Review: spell-credited bosses
  (Tharon'ja, Mal'Ganis, ToC5, Tribunal, VH portal bosses...) never get it - before the change they relied on
  "balance", which one boss never reaches.
- Merged fork main 2165996f (Halls of Lightning line) before b3, at the user's request.
- F2 (core, spell_paladin.cpp; reviewed): Righteous Defense's effect 1 triggers 31980, a dummy that hits every enemy
  within 100 yd through walls; the script only prevented it at target launch/hit, and the trigger fires at launch,
  so every RD put the paladin on the threat list of every mob already in combat (AtTargetAttacked). Trollgore, who
  fights his own Drakkari Invaders out of group combat every 30 s, came across the hall 60-90 yd. Trollgore early
  12/56 (b1-b7, 9/9 checked with an RD 0-8 s before) -> 0/8; 31980 casts 0; taunts 31790 23-34 per run (b8).
- T4 (DTK layer): the Corpse Explode avoid knew one of the three invader entries (27709; 27753 and 27754 too) and
  ran from every corpse. Now only a corpse carrying the explode aura (49555/59807; 5 yd from its centre, no reach
  added for a creature caster), out to 7 yd at forced priority. Hits on members 27 in 18/56 runs (b1-b7).
- T5 (route): pack 1207 pull spot / hold (-341.0,-611.0,72.6), pull=30. It had none: route node 1199 passes 10.6 yd
  from it, the group stood 22-24 yd off after pack 1171, first victim a non-tank in 28/64 (stealth sap approach,
  members walking up to the tank) - two deaths in b8.
- T5b (route): pack 1207 `cc=0`. With a pull spot the trash-cc gate ran: shackle + polymorph from the hold, the two
  free mobs ran 28 yd at the casters and the tank's first spell on them came 5.3 s after the engage (Avenger's Shield
  blocked by the crowd-control protection multiplier; b1-b7 1.5-2.1 s). Pulled by the tank, as in the first hall.
- T7 (route): pack 1304 (3 Risen Drakkari Death Knight, one patrolling to pack 1336) pull spot / hold
  (-295.0,-674.0,101.9), pull=30, cc=0. The leader counted the group gathered at 35 yd from itself at the ramp foot,
  then walked 40+ yd up into it: first victim a non-tank 28/64, the priest > 40 yd away (still looting pack 1207
  below, dz 29) 11/64, tank unhealed 4 episodes / 21 s in b6-b8. No death so far. The b3 realm 2 "patrolling Death
  Knight" leftover is its patroller 127552.
- T8 (DTK layer): skeleton Taunt first. Turn Flesh (49356) stuns every member for 3 s as Tharon'ja wipes his threat;
  the DoTs ticking through the stun hand him to a DPS and he swings at it as the stun ends, with the gift on. The
  taunt (T1) sat below Touch of Life and Bone Armor: Bone Armor first 67/67, taunt 5.6 s after the gift on average,
  max 22 s; 521k non-tank damage from him in that window over 67 runs, the b8 realm 5 death (taunt at 10.6 s). Now
  first, only while he is off the tank.
- T10 (shared, PlayerbotAI.cpp; reviewed): an autorepeat shot (wand, Auto Shot) is never cast while moving and never
  stops a move. A "reach party member to heal" walk is a positioning move, which yields to a cast; the next tick the
  reach failed (its move pending) and the relevance-5 wand at the boss stopped the walk - about 1 yd a cycle. King
  Dred room, b12 realm 7: priest at full mana 26 yd from the tank, out of its sight behind the statues, wanding while
  the tank went 26.4k -> 0 in 9 s; b10 realm 4 the same to 2%. Shoot stopped heal walks 1015 times in b1-b12. b13:
  reach FAILED samples 2.9/run (5.9), tank under 50% with the reach failing in the Dred room 0 (17 samples in 96 runs).
  Review notes kept as leftovers: other filler casts (smite, an out-of-mana caster's frostbolt) can still cut a
  positioning walk; hunters re-arm Auto Shot only once standing; raid taunt fallbacks calling CastSpell("shoot").
- T11 (route): first-hall packs 301-306 wait at cluster 2's hold (-357.5,-619.7) with stay=1, the tank pulling from
  (-345.3,-630.1), and away=127404:26. The north Wretched Belcher 127404 patrols 21-25 yd from the old hold (path
  1274040, points 11-13): in 6 of 104 runs it aggroed a member waiting there (16-17 yd, never the tank), the tank
  hammered it and followed it 15-31 yd into the room, cluster 2 joined (9-10 mobs) in 3 of them, b13 realm 8 wiped.
  Same hold/stay/from/away pattern as Halls of Lightning 627/655 and Ahn'kahet 337.
- T9 (shared, melee out of other mobs' cleaves; reviewed, then reverted): Spell::SearchChainTargets jumps 10 yd from
  the victim within the caster's front half, and "set behind" only weighed the bot's own target - the rogue was in
  another mob's cleave arc 79% of the first hall. The new trigger fired 6659 times in 7 runs but set behind succeeded
  only 115 times more than in b12; exposure 82%, rogue cleave hits 4.75/run (4.5), damage -3%. Not kept.
- T12 (DTK layer): King Dred Tremor Totem. Bellowing Roar (22686, DoCastAOE, so it shows only as auras) fears
  everyone within 35 yd for 4 s at 67% and 34%. 112 runs: priest 217, shaman 210, rogue 120, mage 117, tank 105; every
  severe Dred-room tank low came as it feared the priest (b10r4 2%, b8r2 4%, b12r7 6% then dead, b14r3 7%). While Dred
  is above 30% a shaman keeps Tremor Totem down (30 yd pulse every 3 s; the priest was within 28 yd of the shaman at
  39/40 roars checked); its other earth totems and Call of the Elements are multiplied out meanwhile. Baseline b10-b14:
  tremor 0/run, priest feared 7.6 s/run, all members 26.8 s/run (roar.sh).
- D1 (diagnostic, priest reach rejects on map 600): previous_move_pending 230, duplicate_destination 129,
  movement_blocked 20 in b13; removed.
- T6 (shared, IsThreatSlipping at zero threat; reviewed, then reverted): meant for the same threat wipe, but the
  members are stunned through it - Hand of Reckoning in the window 0/8 in b9. Not kept: no case needs it.

## T3: cluster 2 was body-pulled

Exposed once T2 split the hall: the cluster-2 spot (-319.6,-638.7) stood 17.6-23.5 yd from five live mobs (heroic
level 80-81, detection 20, engage measured at 20.7 yd). The tank was aggroed walking to it, no pull was requested, so
the group was not released and the tank did not return to the hold (round the corner, out of the hall's sight). b3+b4:
leader pulled 6/16, tank > 25 yd from the hold 5 s after the engage 14/16, priest >= 4 s late into combat 8/16, tank
lowest HP <= 30% 5/16 (3%, 24%, 26%, 28%, 29%). No death, so it did not block closure.
v1 (-318.0,-630.0, b5) was wrong: its only sighted target 127429 is always pulled with pack 284 (24/24 runs) and dead
by then; the leader waited out the spot and walked in (pulled 4/8, AWAY 4/8). Lesson: a spot's target must be alive
when its item comes up - check engage times before choosing. v2 (-334.0,-630.0, b6+): sight at bot height to 127607 at
28.8 yd, nearest live statics 28.8/30.5, Soulmage wander edge 23.4, hold 25.7 yd. b6: pulled 6/8, AWAY 2/8, tank
lowest HP 39-85%. b6-b8 AWAY 2/8 each; the remaining ones are the tank chasing 127404 into
127607/127559 at 15-23 yd (no death, tank lowest 16%).

## T11c: the late north Belcher

- T11's new hold moved the cluster 1 fight off the north Belcher's loop, so it was often left behind (> 25 s after
  cluster 1: b10-b13 0/32, b14 1/8, b15 7/8, b16 5/8, b17 2/8). Item 306 pulled it at pull=35 (edge), past the
  paladin's ~30 yd spell range, while it walked beside cluster 2 (path points 10-12 are 3.5-10.9 yd from
  127606/127607/127439); "reach pull" walked the tank in. Late runs with cluster 2 along: b14-b17 6 of 15, 2-7 mobs
  each, the tank lows 0/7/10/12/22% and the b16 wipe. away=127404:26 on 306 also refused the pull at the nearest point.
- The loop's nearest point to the spot is 21.0-21.5 yd every time; within 23.1 yd centre the nearest cluster-2 mob is
  >= 11.2 yd (assistance 10, Avenger's Shield jump 10). Route: away= dropped (T11b), pack 306 pull=22 (T11c).
  Count `belcher.sh` c2_with_late_belcher.

## T13: a channel holds the bot in a ground AoE (shared)

- b17 realm 7: between Novos' phase-1 waves the group was out of combat (tank looting); the mage began Evocation at
  15% mana, Novos' Blizzard (dynobj r=8, 6 s) landed on the spot 1 s later; avoid aoe's move was accepted and never
  made (the server does not move a unit during a movement-preventing channel); three ticks + Wrath of Misery, dead.
- Fix: in AvoidAuraWithDynamicObj, after FleePosition has accepted the move, interrupt the bot's own (HasSpell)
  movement-preventing channel, not on a vehicle. The point movement generator relaunches the spline once the cast is
  gone. Independent review: ship with changes (interrupt only after the move is accepted; vehicle drivers) - both
  taken; long channel cooldowns are lost (Evocation, Tranquility, hymns) - accepted, watch in regression.
- Count `blizz.sh` blizz_3tick_channel: b10-b17 3 in 64 runs (one death) -> 0 in 32 (b18-b21). Non-channel 3-tick
  clouds 7 in 32 (leftover).

## T11d: fight cluster 1 ahead of the group (route)

- b19 realm 4: with the group waiting at the cluster-2 hold (T11), cluster 1 had no fight point, so the tank pulled from
  the spot and ran back to the hold - the pack came onto the group. The tank was still in its pull phase ("pull made
  action ... useless") until ~229 s; the shaman stepped 6 yd forward and opened Chain Lightning at 224.6 (the opening
  threat gate counts from the mobs' combat, spent on their run back). Two mobs turned on it, a Tormentor's Cleave
  splashed it, the Belcher hit it: 16.8k -> 0 in 3 s. Replay checked.
- Human: the tank stops ahead of the group and gathers the pack there. The route key exists for this (fight=, Oculus
  793). Packs 301-306 fight=-345.3,-630.1,11.9 (the pull spot, 16 yd ahead of the hold).
- Count `c1aggro.sh` (cluster-1 mobs with a non-tank victim, unit-seconds): b10-b13 11-33 per batch, b14-b19 24-73,
  b20 1, b21 0. The north Belcher joins cluster 1 within 3 s again (16/16; T11c pull=22 covers the 2 later ones).
- T12 over b18-b21: tremor 1.06/run, priest feared 3.6 s/run (baseline 7.6), King Dred room tank lowest 24%.

## Leftovers

- Novos phase 1: the group drops combat between waves and loots under Novos' Blizzard / Wrath of Misery.
- Ground traps and creature clouds (avoid aoe cases 2 and 3) have the same channel stall, not covered by T13.
- Blizzard full 3-tick clouds without a channel (8 of 11 in b10-b17): a cast-time spell in progress or a step that
  does not leave the 8 yd circle.

- Cluster 2 (307-315) is still fought on the group's hold: `c2aggro.sh` 32-93 unit-s per batch in every era (b20 42,
  b21 32), no death since b13. Same fix as T11d if it ever kills.
- First hall tank lows 14% (b20 realm 8) and 24% (b21 realm 8): cluster 1 + Belcher + 127606 by assistance (9.9 yd
  from 127609), 23k in 5 s; the priest's shield / Pain Suppression / Penance brought it back. No death.
- Cluster 2 still body-pulled in 2/8 (b6) - the Soulmage or the Belcher patrol walking in before the pull.
- King Dred room, b1 realm 8: the leader rode on to the next pack with Gutripper 127452 / Scytheclaw 127414 alive; why
  the route moved on is not in the log (TraceDue). 1/26.
- b3 realm 2: a patrolling Risen Drakkari Death Knight (26830) took the rogue to 15% on the walk up (along ~1240), out
  of group combat. 1/16.
- Shared layer, CC opener: when a CC caster opens a pack from a pull spot (trash-cc gate), the free mobs run at the
  caster and the tank, still out of combat, walks out to them with Avenger's Shield blocked by the crowd-control
  protection multiplier; its first spell on the pack comes 1-8 s after the engage (packs 1075/1077: CC opened 1-7/8
  per batch, tank first 1.1-8.1 s, single hits on non-tanks <= 6.9k, no death). Worked round in DTK with cc=0 where
  it mattered (first hall, 1207, 1304); the tank's pickup after a CC opener is not fixed.
- Shared layer, healer starved by "drop target" (99): a priest whose current target is its own shackled mob (invalid
  for the generic target check) ran "drop target" every tick for up to 40 s while heals were queued below it (b9
  realm 5 at pack 226: tank to 36%). 28 of 1797 low-HP samples (2%) in 9/72 runs; no death. What re-sets the target
  each tick is not established (InvalidTargetValue also returns true for no target at all).
- Cleave exposure (T9 did not fix it): melee behind its own mob stand in front of the others because the tank holds
  merged packs on all sides of itself (tank face weighs ranged members only). 2 rogue deaths in 104 runs, members
  under 35% from cleaves about 0.2/run.
- Risen Drakkari Death Knight Fear (51240): 268 casts in 104 runs on non-tanks (priest 86); feared priest, someone
  under 30% within 8 s in 15/86, tank to 17%, no death (packs 1304/1336). Fear Ward stays on the tank: it does help
  against King Dred's roar (see T12); a self ward for this trash would cost the tank's.
- Observation gap (raidtest): a boss's DoCastAOE (King Dred's Bellowing Roar 22686 and Fearsome Roar 59422) leaves no
  "spell" row, only the members' aura rows - a spell census by caster misses it. I wrote "no boss here fears" from
  such a census and drafted a fix on it. Check aura rows (or the boss script) before ruling a mechanic out.
- Replay page draws no player guardians (fire elemental shows as an unknown unit) - added to PLAYBOOK's list.
- Spot-wait restart in pb 2165996f (Nexus line's heads-up): DTK 0-2 restarts per run, never repeating, 0 stalls.
- Cross-dungeon regression of ws-dtk-1213m (shared: F1, F2 core, T10, T13; HoR left out): regress-dtk-2026-12-13. q1 (VH, GD, AK, AN, FoS, Nexus,
  HoS, HoL) + q2 (UP, UK, CoS, ToC, PoS, Nexus, AK, HoL): 16/16 kills, 0 aborts, 2 deaths, neither on a changed path:
  VH realm 1 rogue (a portal squad spawned on it, 4 melee in the same instant + Arcane Volley splash) and HoS realm 7
  rogue (in front of Dark Rune casters, Forked Lightning splash 77% + Cleave). Replays of these two not viewed; T13's
  lost channel cooldowns in the regression not counted.
