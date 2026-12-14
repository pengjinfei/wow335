# DTK heroic full run (heroic-dtk-run-h5g), home-mbp, 2026-12-13

## b1: baseline on fork main (ws-dtk-1213a), no changes

- Why: DTK was never closed (ledger: 10-04 entrance 4/4). Recent regressions, 10 DTK runs (regress-2026-12-11,
  regress-an/gd/gd-b/oc/uk): 9 kills, 1 wipe, deaths in 4 runs:
  - regress-oc-2026-12-12 r3/realm8: wipe 278-290 s, first hall (packs 301-360 chained with Trollgore 401);
  - regress-2026-12-11 r3/realm2: tank 1111 at 968 s; r3/realm3: 1114 at 1420 s;
  - regress-oc-2026-12-12 r3/realm2: 1074 at 1539 s.
- Change: none. Measure the current state on 8 lanes; if b1+b2 are 16/16 clean, DTK closes with no code change.
- Counts (run on each batch dir):
  - result per lane: `grep ^CLOSED b1.log`
  - member deaths with time: `for r in b1/realm*; do gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r '$2=="death" && $3>=1000 && $3<2000 {print r, $3, int($1/1000)}'; done`
  - where: `python3 ../../../tools/runlab/segments.py --route ../../../azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/600-drak-tharon-keep.route b1`
- Risk: none from code; a wipe in the first hall (1/10 historically) or a boss death would end the 16-run count.

## b2: T1 Tharon'ja skeleton Taunt (ws-dtk-1213b, DTK layer only)

- Chain (9 historical Tharon'ja fights): mage dies to Tharon'ja melee (16.8k / 20.6k TARGETED) at 1420 s and 1539 s,
  both inside the skeleton window (members' skeleton casts 1410-1430 s, 1530-1549 s)
  <- the boss turns on a Slaying Strike user <- at 55% and again when the flesh aura ends the script calls
  `ResetAllThreat()` (boss_tharon_ja.cpp) and only skeleton spells are usable (TharonjaMultiplier)
  <- the tank never casts the skeleton Taunt 49613 (0 in 9 fights; non-tanks cast Slaying Strike 50799 3-9 times each)
  <- DTKStrategy asks for action "taunt", the DTK context registers it as "tharonja taunt"; "taunt" exists only in the
  warrior context, so for the paladin tank the action never resolves.
- Human: the tank uses the skeleton Taunt right after the transformation, DPS Slaying Strike, healer Touch of Life
  (the skeleton bar's purpose; by mechanism: threat is reset and only skeleton spells work).
- Change: `NextAction("taunt")` -> `NextAction("tharonja taunt")`. DTK layer only; no shared code.
- Counts:
  - tank skeleton Taunts per fight (baseline 0/9 fights):
    `for r in bN/realm*; do gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r '$2=="spell" && $3%10==1 && $5==49613 {n++} END{print r, n+0}'; done`
  - member deaths inside the skeleton window (baseline 2 in 9 fights): death time between the first and last 50799/49609/49617 cast.

## b3: T2 first hall without trash cc (route only, cc=0 on packs 301-315 and 360), plus T1

- b1: every run fought both first-hall clusters (301-306 and 307-315) as one 74 s fight (segments: chained 8/8);
  realm 4 rogue died in it (Belcher Cleave splash on the tank, 242 s); regress-oc-2026-12-12 r3/realm8 wiped in it.
- Chain: cluster 2 joins <- the tank steps ~15 yd east of the hold (-345,-630) to meet cluster 1, within ~17 yd of
  cluster 2 (creature_engage victim_dist 15-20) <- cluster 1's first victim is the priest at 26-33 yd (18/18 runs)
  <- the priest's Shackle Undead (10955) on a Ghoul Tormentor opens the pull (same second in 14/18 runs; the others:
  the patrolling Belcher 127404 walks onto the priest).
- Human: the tank pulls cluster 1 back to the hold and fights it there; a shackle goes on after the tank has the pack.
  (By mechanism: Shackle Undead aggroes the target's linked pack on the caster.)
- Change: route `cc=0` on the 16 first-hall packs (the key UK and FoS use). No code.
- Counts:
  - cluster 1 first victim is the priest (b1+history 18/18): creature_engage of spawn 127608, victim name ends "bnfive".
  - shackle 10955 before cluster 1 engages (14/18).
  - first-hall chain: segments.py `chained` for pack 311 (b1 8/8).
- Risk: without the shackle cluster 1 is 3 Ghoul Tormentors + Flesheating Ghoul + Belcher on the tank at once.

### b1/b2 results

- b1 (ws-dtk-1213a, main): 8/8 kills, 3 deaths - realm 4 rogue 242 s (first hall, Belcher Cleave splash), realm 8
  shaman 949 s and mage 953 s (after King Dred: the shaman's Greater Fire Elemental left idle pulled raptors 127452
  and 127414 while the tank rode 40-60 yd ahead to the next pack; 1 in 18 runs, left as a leftover).
- b2 (ws-dtk-1213b, T1): 8/8 kills, 0 deaths. T1: tank skeleton Taunts 2-5 per fight in the 7 fights with a skeleton
  phase (baseline 0/9); deaths in the skeleton window 0 (baseline 2/9). Realm 7 never entered it (no member cast a
  skeleton spell; the boss went from full to dead).
- First hall in b2: shackle opener 8/8, cluster-1 first victim priest 8/8, chained 8/8, 0 deaths.

### b3 input change besides T2

- playerbots fast-forwarded to fork main 2165996f (Halls of Lightning line: DungeonRunActions, FoodActions,
  PlayerbotAI, HoL layer), at the user's request. The 16-run count restarts at b3 on ws-dtk-1213c.

### Watched in b3 (no change yet): the shaman's Greater Fire Elemental opening packs out of combat

- b1+b2: a mob's first victim was the elemental (15438) while the group was out of combat in 4/16 runs: pack 360
  (127604/127605/127558) after the first hall in 3 (b1 realm 2, b2 realms 3-4), the Dred-room raptors in 1 (b1 realm 8,
  2 deaths). Totemic Recall keeps a Fire Elemental Totem within 30 yd on purpose (`fire_elemental_protected`, upstream
  Shaman Overhaul), so the elemental stays where the fight was.
- Pack 360 sits ~18-20 yd from cluster 2; with T2 the first-hall fight should stay at the hold (-345,-630), so this
  count may fall without a change. Count: creature_engage with victim_entry=15438 while the tank's team_stage is not
  fighting.

### b3/b4 results (ws-dtk-1213c): 16/16 kills, 0 deaths, 0 aborts - closure criterion met

- T2: shackle opener on cluster 1 1/16 (b1+b2: shackle in 14/18, first victim priest 16/16); cluster-1 first victim tank
  16/16; cluster 2 engaged 40-60 s later as its own fight. Fire elemental opening packs out of combat 1/16 (was 4/16).
- New exposure, not a death: cluster 2 is body-pulled. Its spot (-319.6,-638.7) is 17.6-23.5 yd from five live mobs
  (routecheck AGGRO_SPOT; heroic level 80-81, detection 20, engage measured at 20.7 yd centre). The pack aggroes on the
  tank walking to the spot, no pull is requested, so there is no ReleaseGroup and no return to the pull position: the
  tank fights at the spot 40-47 yd from the hold, the priest stays at the hold (out of the hall's sight by design) and
  joins 4-12 s late. Count (`./t3count.sh b3 b4`): leader pulled 6/16; tank >25 yd from the hold 5 s in 14/16; priest
  >= 4 s late 8/16; tank lowest HP <= 30% in 5/16 (3%, 24%, 26%, 28%, 29%).

### b5: T3 - cluster-2 pull spot moved out of aggro (route only, same binary)

- Human: the tank pulls the west corner from beyond aggro with a ranged pull and backs up round the corner to the group.
  Bot: walks to a spot inside aggro, is aggroed on the way, fights there. Gap: the spot.
  Chain: tank at 3% <- priest 35-40 yd away, out of sight, late into combat <- fight 40+ yd from the hold <- no pull
  started (body pull) <- spot inside aggro (route data, chosen as "> 16 yd from the rest" in 10-02).
- Change: packs 307-314 from= (-319.6,-638.7) -> (-318.0,-630.0). Probe (realm 8, `.raidtest los` at the vmap floor
  11.8): sight to 127429 at 27.6 yd; nearest live mobs 25.5 (east guard 127567), Soulmage wander edge 26.1, Belcher
  patrol 28.5, 127607 30.6. Return to the hold is 40.8 yd (< PULL_BACK_MAX_DISTANCE 50).
- Count: `./t3count.sh b5` - expect pulled >= 1 in nearly all runs, tank <= 25 yd from the hold 5 s after the engage,
  priest into combat <= 2 s; tank lowest HP in that fight. Fails if pulled stays ~6/16 or AWAY stays ~14/16.
- Risk: Avenger's Shield bounce or the walk to the spot touching the east guard (25.5 yd) - watch pack 315's engage
  time vs cluster 2's.

### Note: spot-wait restart stall in pb 2165996f (heads-up from the Nexus line)

- The HoL change restarts the 120 s pull-spot wait after any gap > 10 s; mobs engaging near a spot can keep it from
  ever running out (Nexus 1640 stalled 2/6). DTK b3+b4: "pull spot wait ... restarted" 0-2 times per run (items 35 and
  44, never repeating), 0 stalls in 16. Their fix (restart only when > 40 yd from the spot after the gap) is not in this
  binary; re-check after merging it.

### b5 result (ws-dtk-1213c + T3 v1): 8/8 kills, 2 deaths - T3 v1 invalid, deaths on other causes

- T3 v1 was wrong: its only sighted target, Risen Drakkari Warrior 127429, is always pulled with pack 284 (engaged
  within 0-16 s of 127425 in 24/24 runs of b3-b5), dead long before cluster 2. With nothing in sight the leader waited
  out the spot and walked in: pulled 4/8, AWAY 4/8 (`./t3count.sh b5`).
- realm 4 shaman (213 s): the shaman's Greater Fire Elemental, summoned on the cluster-1 fight, engaged 127607, the
  Soulmage, 127559 and 127551 at 205-208 s; tormentors and a ghoul turned on the shaman (TARGETED 45%) - see F1.
- realm 8 rogue (399.6 s): Trollgore's Corpse Explode (59809, 5 yd round a Drakkari Invader corpse, 15.1k) at 54%
  after Consume; the rogue stood still 12 s, 4.85 yd from a fresh corpse. The DTK avoid (6 yd) exists; why it did not
  move the rogue is not in the logs (non-tank actions are not traced). Corpse Explode hits on members 2-9 per batch.
  Left as a leftover (1 death in 40 runs).

### b6: F1 (shared, shaman) + T3 v2 (route)

- F1 human/bot/gap: players keep Fire Elemental Totem for bosses in instances and recall totems after the fight; the
  bot summons it on any trash pull with balance <= 50 and Totemic Recall deliberately leaves the elemental standing.
  The Greater Fire Elemental is a guardian with its own aggressive AI (pet_shaman.cpp): it aggroes whatever comes in
  reach. DTK b1-b5: summoned twice per run (first hall trash + King Dred) 40/40; packs whose first victim was the
  elemental in 19/40 runs; 3 deaths (b1 realm 8 x2, b5 realm 4). December regressions (156 runs, 9 dungeons):
  elemental opened a pack with the group out of combat in 22 runs.
  Change: in an instance (Map::IsDungeon) the trigger fires only on a dungeon/world boss target; Totemic Recall's
  "fire_elemental_protected" exception only outside instances. Review: pending (read-only subagent).
  Count: totem 2894 casts on non-boss targets in DTK -> 0 (baseline 1 per run, first hall); packs engaging the
  elemental first per run (baseline 19/40 runs >= 1); Totemic Recall after King Dred.
- T3 v2: packs 307-314 from= (-334.0,-630.0,11.7): sight (bot-height probe) to 127607 at 28.8 yd; nearest live
  statics 28.8 (127607), 30.5 (127569); Soulmage wander edge 23.4; Belcher patrol 32.7; hold 25.7 yd.
  Count: `./t3count.sh b6` pulled >= 1 and not AWAY in most runs (baseline b3+b4 6/16 and 14/16 AWAY).
- F1 review (read-only subagent): ok, no must-fix. Compiles; one trigger serves both elemental and enhancement
  branches; Totemic Recall (effect 110) unsummons the totem and its guardian. Counterexamples: IsDungeonBoss is set only
  for kill-credit rows in instance_encounters, so spell-credited or unlisted bosses never get the elemental (Tharon'ja,
  Mal'Ganis, ToC5 champions/Eadric/Paletress/Black Knight, Tribunal, Violet Hold portal bosses, Infinite Corruptor,
  Drakkari Colossus, one of Skarvald/Dalronn) - before the change they relied on "balance", which a single boss never
  reaches, so the loss is mainly multi-elite fights (Grand Champions). Event waves after a boss (CoS Meathook, HoR
  Falric) recall an elemental near the end of its 2 min. Battlegrounds/arenas unaffected (IsDungeon is instance/raid);
  raid bosses keep it via isWorldBoss. An encounter stuck IN_PROGRESS (Hadronox's climb) still blocks the recall, as
  before. Handling: as written; OR-ing in encounter IN_PROGRESS rejected (VH/Skadi/Hadronox keep it across trash).

### b6/b7 results (ws-dtk-1213d: F1 + T3 v2)

- b6 8/8, 0 deaths; b7 8/8, 1 death (realm 6 mage, 317.6 s). 15/16 clean, so not closure.
- F1: fire elemental totem only on Trollgore and King Dred (16/16); packs engaging the elemental first 0/16 (was 19/40).
- T3 v2 (`./t3count.sh b6 b7`): leader pulled 14/16; tank > 25 yd from hold 5/16 (was 14/16); tank lowest 15-86%.
- b7 realm 6 mage: Trollgore joined the first-hall cluster-1 fight from his room (first member threat 295 s, cursor
  along 300); Trollgore melee 59% of the damage in the last 15 s. Not T3.

### b8: F2 (core, Righteous Defense trigger spell)

- Human / bot / gap: a paladin's Righteous Defense turns up to 3 attackers of the friendly target. Here every cast also
  casts 31980 ("Righteous Defense Trigger Spell": dummy, SRC_CASTER + UNIT_SRC_AREA_ENEMY, radius 100 yd, NO_THREAT +
  SUPPRESS_TARGET_PROCS). spell_pal_righteous_defense prevents effect 1's default only in LAUNCH_TARGET and HIT_TARGET;
  Spell::EffectTriggerSpell also runs in LAUNCH mode and 31980 does not need a caster-provided target
  (SpellInfo::NeedsToBeTriggeredByCaster false), so it is cast every time (1336 casts = every Righteous Defense in
  b1-b7). Its hit calls Unit::AtTargetAttacked(target, canInitialAggro=false) (Spell.cpp ~3073): idle mobs are left
  alone, but every enemy already engaged with someone else gets the paladin added to its threat list
  (EngageWithTarget); heal and energize threat on the paladin then grows it.
- Chain: mage died <- Trollgore merged into the cluster-1 fight <- Trollgore switched from his invaders to the tank and
  ran 60-80 yd <- tank on his threat list <- 31980 hit him while he fought his invaders (out-of-combat event every 30 s)
  <- spell script misses the launch phase (first deviation, core).
- Evidence: Trollgore joined before his item in 12/56 runs (`./f2count.sh b?/realm*`, EARLY); each of the 9 checked
  had a Righteous Defense 0-8 s before. b6 realm 8: 31980 at 217.6 s, the tank selected Drakkari Invader 208 at
  219.9 s (90 yd away), Trollgore at 223 s t1 = tank 67, invader 208 t1 = tank 67.
- Change: spell_paladin.cpp, OnEffectLaunch prevents effect 1's default too (same pattern as spell_mage_arcane_blast).
  The taunt is done by SpellEffects.cpp case 31789 (effect 0, up to 3 attackers, 31790) and is untouched.
- Scope: every paladin casting Righteous Defense (bot or player), everywhere; far mobs engaged with NPCs (escort and
  event fights) are no longer engaged onto the paladin. Review: pending (read-only subagent).
- Counts (`./f2count.sh b8/realm*`): trigger31980 -> 0 (baseline = rd, 1336 in 56 runs); taunt31790 > 0 per run
  (baseline 1716 in 56 runs, 18-40 per run); EARLY -> 0 (baseline 12/56).
- F2 review (read-only subagent): ok, no must-fix. Confirmed: effect 1 casts 31980 in LAUNCH mode (no hook there);
  31980 ignores LOS; an engaged enemy hit gets SetInCombatWith + EngageWithTarget (paladin at 0 threat), an idle one
  is not engaged but still loses hit-breakable auras/stealth and fires SmartAI "on spell hit" (e.g. CoS Infinite
  Hunter casts Accelerate on any spell hit). The taunt (effect 0, 31790) is untouched; the effect-1 hit handler was
  already a no-op (31790 on self fails). Nothing in core, DB or modules uses 31980. Counterexamples: none found in
  code; residual risk = an escort/event mob fighting only an NPC that the bots picked up only through this side
  effect (AN Hadronox, VH, CoS, HoR, ToC, UP) - left to the cross-dungeon regression. PvP: no more 100 yd combat
  with in-combat enemy players. Handling: as written, comment notes "through walls".

### b9: T4 (DTK layer, Trollgore Corpse Explode) on top of F2 - ws-dtk-1213f

- Human / bot / gap: players step out of the corpse Trollgore has just set off (Corpse Explode 49555/59807: aura on
  a dead Drakkari Invader, damage 49618/59809 at its second 1 s tick, 5 yd exact 3-D from the corpse - Trollgore is
  not player-controlled, so no combat reach is added, Spell.cpp WorldObjectSpellAreaTargetCheck). The DTK trigger and
  action only knew entry 27709; the conditions allow 27709, 27753 and 27754, so two corpses in three were never
  avoided. b5 realm 8: the rogue meleed Trollgore 4.85 yd from a 27754 corpse that had been there since <= 375 s and
  died to it at 399.6 s (15.1k). The old check also stepped away from every 27709 corpse, exploding or not.
- Change (src/Ai/Dungeon/DTK only): IsExplodingInvaderCorpse = dead, any of the three entries, carrying the Corpse
  Explode aura; trigger and action use it; the step out is straight from the corpse to 7 yd (turning up to 90 degrees
  off a wall, none if every spot stays inside 5 yd), at MOVEMENT_FORCED like the PoS hazard escapes.
- Count (`./cecount.sh b9/realm*`): Corpse Explode hits on members, baseline b1-b7 27 hits in 18/56 runs (b2 9, b7 7),
  1 death -> near 0.

### b8 result (ws-dtk-1213e = 1213d + F2): 8/8 kills, 3 deaths

- F2 worked: 31980 casts 0 (was every Righteous Defense), taunts 31790 23-34 per run, Trollgore early 0/8 (was 12/56).
- realm 2 rogue (1146 s) and realm 6 shaman (1172 s): pack 1207 (2 Risen Drakkari Warrior, 2 Drakkari Guardian)
  engaged a non-tank at 16-24 yd before the leader pulled it: the rogue on a stealth sap approach, the shaman walking
  up to the tank, who stood 24 yd from the pack after pack 1171. Replays confirm both.
- realm 5 rogue (1575 s): Tharon'ja's 55% ResetAllThreat; he kept the tank as victim through Turn Flesh, then hit the
  rogue (top of the wiped list, 4372) for 15.7k; the tank never tried a taunt.
- T4 was not in this binary; Corpse Explode hit once (realm 6, 12.3k).

### b9: ws-dtk-1213g = 1213e + T4 + T5 (route) + T6 (shared)

- T5 (route): pack 1207 had no pull spot; route node 1199 passes 10.6 yd from its centre and the group gathers 22-24
  yd from it after pack 1171. Human: pull it from down the corridor and fight there. Pull spot / hold
  (-341.0,-611.0,72.6): 28.4 / 29.0 yd to the near Guardian / Warrior, 36-38 to the far two, all four in sight
  (realm 8 probe at the measured floor 72.61). Count (`./t56count.sh b9/realm*`, T5): first victim not the tank
  28/64 -> 0; deaths within 30 s of its engage (2 in b8).
- T6 (shared, PlayerbotAI::IsThreatSlipping): the `own <= 0 -> not slipping` early return skipped exactly a wiped
  threat list. Human: taunt at the threat-wipe yell. Count (T6): runs with Hand of Reckoning in the window 2/64 ->
  most; non-tank damage from Tharon'ja in the window (207.7k over 64 runs, max 15.7k) -> down; window mean 3.8 s.
  Review: pending (read-only subagent).
- T4 as above (`./cecount.sh b9/realm*`).
- T6 review (read-only subagent): ok, no must-fix; std::max dropped (GetThreat is clamped >= 0). Callers:
  LoseAggroTrigger (paladin/warrior/druid/DK tanks; warrior Taunt keeps its own gate, Growl and Dark Command do not),
  Hand of Reckoning isUseful (also Tribunal pickup protector), TankTargetValue level 2. The server turns a mob when
  someone exceeds 110% of the current victim's threat, so at 0 any threat turns it: the flag is true exactly when the
  mob is about to turn. Side effects: at pull start mobs drawn in by heal threat rank level 2 and may be taunted a
  little earlier (check taunt budgets on Hadronox and Tribunal in the regression); wasted taunts only where the mob
  would not turn (taunt state, leader in Ice Block/Divine Shield). No ping-pong (other tanks skipped). Caveat
  raised: victim reselection may run during his cast, so the gain could be <= 1 s; the b8 realm 5 trace disagrees
  (no Hand of Reckoning pushed 1572.5-1575.5, i.e. his victim stayed the tank) - the T6 count settles it.

### b10 (prepared during b9): merge fork main e9344565 + T7 (route)

- Merge: fork main playerbots 2165996f -> e9344565 (Nexus line, Windows): the pull-spot 120 s wait restarts only when
  the leader goes > 40 yd from the spot and back, or dies (fixes the stall 2165996f could cause). Shared layer,
  reviewed and regressed on that line. Needs a rebuild: the consecutive-16 count restarts at b10. Count: route stalled
  at a pull spot 0 (DTK has 20 pull spots); "pull spot wait ... restarted" lines per run.
- T7 (route): pack 1304 (3 Risen Drakkari Death Knight; 127552 patrols to pack 1336 and back, path 1275520,
  -282.8,-699.7 <-> -279.9,-737.6) has no pull spot. The leader counts the group gathered at 35 yd from itself,
  then walks 40+ yd up the ramp and into it at 16.75 yd: in b7 realm 8 the priest was still looting pack 1207's
  bodies 70 yd below (dz 29). Human: gather at the top of the ramp, pull from there. Candidate pull spot / hold
  (-294.0,-672.0): 28.0 yd to 127556, 31.4 to 127557, 29.9 to 127552 at its home end; floor and sight to be probed
  after b9. Counts (packstat.py over b1-b8, 64 runs): first victim not the tank 28 -> 0; priest > 40 yd from the tank
  at its engage 11 -> 0; anomalies.py tank_unhealed at pack 1304 (4 episodes, 21 s in b6-b8) -> 0.

### b9 result (ws-dtk-1213g = + T4, T5, T6): 8/8 kills, 0 deaths

- F2 holds: 31980 0/8, taunts 31790 21-37 per run, Trollgore early 0/8.
- T4: Corpse Explode hits on members 0/8 (27 in 18/56 before).
- T5: pack 1207 now opened from the hold, deaths there 0/8 (2 in b8). Its count was the wrong one: with a pull spot
  the trash-cc gate ran - the priest shackled a Warrior and the mage polymorphed a Guardian from the hold, the two free
  mobs ran 28 yd at them, so the first victim is the CC caster by design (8/8). What it cost: non-tank damage from the
  pack in its first 30 s 75.3k over 8 runs (max 21.8k; b1-b7 13.5k-65k per batch), the tank's first spell on it 5.3 s
  after the engage (b1-b7 1.5-2.1 s): Avenger's Shield blocked by the crowd-control protection multiplier, the tank
  walking out to the free mobs out of combat. Pull it like the first hall instead: T5b `cc=0`.
- T6 did nothing: Hand of Reckoning in the window 0/8. 49356 (Turn Flesh) carries aura 12, MOD_STUN, on every member
  for 3 s from the threat wipe: the tank cannot act, the DPS's DoTs tick on, he swings at a DPS when the stun ends,
  the gift (52509) is on and only the skeleton Taunt (49613) works. The review's caveat was right that T6 cannot act
  there. T6 reverted (shared layer, no case it is needed for).
- The real gap is the skeleton taunt (T1): below Touch of Life (+5) and Bone Armor (+4) at +2, the tank armoured
  itself first in 67/67 runs and taunted 5.6 s after the gift on average (max 22.1 s; b8 realm 5 10.6 s, the death).

### b10: ws-dtk-1213h = fork main e9344565 + F1 F2 T1-T5 + T5b + T7 + T8, T6 reverted

- Merge (see above). Count: route stalled 0; "pull spot wait ... restarted" lines.
- T8 (DTK layer): "tharonja taunt" at ACTION_NORMAL + 6, above Touch of Life and Bone Armor, and only while
  Tharon'ja's victim is not the tank (DTK CastTauntAction::isUseful). Count (sk.sh): gift -> first skeleton taunt mean
  5.6 s / max 22.1 s -> about one global cooldown; bone armor before the taunt 67/67 -> 0; non-tank damage from
  Tharon'ja from the stun to the first taunt (521k in 53 of 67 runs) -> down.
- T5b (route): pack 1207 `cc=0`. Count (p1207.sh): tank's first spell on the pack 5.3 s -> ~2 s; non-tank damage in
  its first 30 s 75.3k/8 -> down; deaths 0.
- T7 (route): pack 1304 hold / pull spot (-295.0,-674.0,101.9), pull=30, cc=0. Probe on realm 8 (started and stopped
  by me): floor 101.90 there, sight to 127556 / 127557 / 127552 at 26.3 / 30.3 / 28.4 yd; the nearby candidates
  (-294,-672), (-292,-673), (-290,-671) have no vmap floor, (-296.2,-669.3) has no sight. Its proximity engage is
  16.75 yd (5 runs), 9.5 yd inside the hold. Counts (packstat.py): first victim not the tank 28/64 -> 0; priest > 40 yd
  at its engage 11/64 -> 0; tank_unhealed at pack 1304 -> 0.

### b10 result (ws-dtk-1213h): 8/8 kills, 0 deaths, 0 aborts

- T5b: the tank's first spell on pack 1207 at 0.0 s in 8/8 (b9 5.3 s); non-tank damage from it 9.5k over 8 runs
  (b9 75.3k).
- T7: pack 1304 first victim not the tank 0/8 (28/64), priest > 40 yd 0/8 (11/64).
- T8 (sk.sh, re-referenced to the stun + 3 s: the gift aura is sampled once a second and the first version missed a
  taunt cast just before the sample, reading the second one 10 s later): Bone Armor before the taunt 3/7 (all in
  b1-b9; the 3 are runs where he came out of the stun on the tank), non-tank damage from him from the stun to the
  first taunt 2.5k over 7 runs, max hit 1.2k (b2-b9 14-70k per batch, max hits 4.5-15.7k).
- T4 0/8, F2 31980 0/8; merge: spot-wait restarts 1-3 per run, route stalled 0.

### Found during b11: the King Dred room healer can lose sight of the tank and not walk to it

- b10 realm 4 1009-1019 s (along 925, Dred + raptors 892/895/896): the tank fell to 647 HP (2%). The priest, full
  mana, 35 yd off at (-512.8,-719.8) with the tank at (-533.2,-691.3), wanded King Dred the whole time; its only
  heal-side action was "reach party member to heal" (pushed when the target is out of range or out of sight), FAILED
  every tick, no heal spell queued. 35 yd is inside heal range, so out of sight; the replay shows the room's stone
  statues between them. No game object in the room (two herbs only).
- Same in 7 runs of 80 at along 925 (b3 r6, b5 r7, b8 r2, b10 r4/r5/r6, ...), at 12-56 yd; tank lowest 4% (b8 r2)
  and 2% (b10 r4). The two lowest tank HPs in the room over 80 runs are both this.
- ReachPartyMemberToHealAction::Execute: out of sight and > 10 yd + reaches -> ReachCombatTo(target, 8). Its stage
  trace is on only for map 599, so which exit fails (movement_blocked / inside_requested_range / path_type_rejected /
  move_to) is not in the logs. Next: `.raidtest path` from the priest spots to the tank spots on a realm with a DTK
  run on it, and `.raidtest los` for the same pairs.

## b11 result (ws-dtk-1213h): 8/8 kills, 1 death (realm 4 rogue, 233.7 s, first hall), 0 aborts

- The rogue died to three cleaves in one second (Ghoul Tormentor 51917 x2, Wretched Belcher 40504): 79% of the damage in
  its last 5 s. At the moment it stood 1.4 yd from the tank, in the front half of all five mobs on the tank. The tank's
  "tank face" had walked it round the pack twice (226 s, 230 s); the rogue had been behind its own target before.
- Core rule (Spell::SearchChainTargets): a melee chain jumps up to 10 yd from the primary target (the tank) to the nearest
  unit in the caster's front half. b1-b11 (88 runs): 2 deaths with cleave >75% of the last 5 s (b1 r4, b11 r4, both the
  rogue, both first hall); 27 times a member under 35% within 3 s of a cleave, all four non-tanks.
- First hall, fights with >=3 mobs on the tank (1935 samples): the rogue is in the front half of a mob on the tank within
  10 yd 79% of the time (priest 35%, mage 33%, shaman 44%; their median distance to the tank 8.7-11.4 yd). It is behind
  its own target 76% of the time; the exposure is the neighbours. A spot behind every mob on the tank within 5 yd of one
  exists 62% of the time; the rogue stands in one 20%. Mobs all on one side of the tank 88%.
- Tank steps (>1.5 yd) raise the rogue's cleave rate only 0.017 -> 0.023 /s: the tank moving is not the lever.
- Human: melee stand behind the whole pack, not behind one mob; the ranged stand out of cleave reach.

## b13 plan (ws-dtk-1213i)

- T9 (shared, MovementActions/GenericTriggers/TriggerContext/MeleeCombatStrategy): "set behind" also runs when the bot
  is in the cleave of a mob on someone else (new trigger "in cleave of mob on other", same action and relevance as
  "not behind target", which is left as it was: the rogue openers read it). The action picks, nearest first, a spot
  behind its own target at 108/135/162 deg either side that no other mob's cleave reaches; none clear and already
  behind: stays; none clear and not behind: the two flank spots as before.
  - Universal: no player stands in front of a mob that is not on them; the rule follows the core's chain-target test.
  - Counts (`./cleave.sh bN/realm*`, `python3 exposure.py 300 bN/realm*`): baseline b9-b11 (24 runs) cleave hits on
    non-tanks 8.5/run, rogue 4.5/run, members under 35% from a cleave 0.2/run, rogue damage done 1.63M/run,
    "set behind" OK 69.5/run; b1-b11 rogue first-hall exposure 79%. Target: rogue hits and exposure clearly down,
    no new under-35% from cleaves, rogue damage within 10%, run time not up.
  - Ranged/healer exposure (33-44%) is not touched: leftover.
- D1 (diagnostic, logging only): the healer reach traces (MoveTo reject reason, ReachCombatTo stage) also on map 600, to
  see why "reach party member to heal" FAILED every tick in the King Dred room.
  Count: `gzcat bN/realm*/TribunalTaunt.txt.gz | grep -a -o "stage=[a-z_]*\|reason=[a-z_]*" | sort | uniq -c`.

### T9 review (independent read-only subagent, before compiling) and handling

Verdict "ship with changes". Findings and what I did:
1. HIGH, mobs that cannot cleave counted (casters, mobs running in or chasing): a caster facing the tank from 30 yd has
   the whole 10 yd circle round the tank in its front half, so no spot is ever clear. HoR's own version hit this ("ran
   7-16 yd round one into the next one's front every second"). Done: the mob must be meleeing its victim
   (IsWithinMeleeRange) and not moving.
2. HIGH, radius 10 yd too small: the core's chain test adds the unit's size. Done: 10 + own size + 1 (12.5 for players,
   as HoR's HOR_CLEAVE_JUMP_CLEAR), 3d distance (stairs).
3. MED-HIGH, spots at 135/162 deg in a tail's reach (RearFlankAction: 90-120 deg; UK proto-drake rear flank,
   Cyanigosa, Keristrasza). Done: at most 0.67 pi (120 deg); the extra reach comes from distance instead (the bot's,
   3.5 and 4.2 yd centre to centre, under the 5 yd nominal melee range).
4. MED, per-tick cost in the steady state (behind, in a cleave, nothing clear: 6 collision queries every 100 ms). Done:
   geometry test first, collision only for spots out of every cleave; nothing clear while behind sets lastMoveTimer so
   isUseful waits moveInterval (1 s).
5. MED, it pre-empts dungeon positioning (ACTION_MOVE+4/5: Novos, arcane field, spikes, Loken stack, flame sphere,
   Epoch stack, UK proto-drake rear flank) for the whole pack fight, and multipliers that whitelist SetBehindTargetAction
   (GD Slad'ran, Kara, BT, Hyjal, SSC) now let more of it through. Done: the new trigger pushes "set behind" at
   ACTION_MOVE+1 (the old "not behind target" keeps +7), under all of those. The whitelists are left: the action only
   ever moves to a spot out of every cleave, which is what they allowed it for. HoR's abomination-behind (ACTION_RAID+2)
   uses the same rule (12.5 yd, front half, meleeing), so the two agree on what is clear.
6. LOW: escort/pet-only mobs not in "attackers" (blind spot, not a regression); 2d distance on stairs (now 3d);
   counting every mob in front, not just the nearest jump target (conservative, kept).
Regress before merging: UK (proto-drakes), HoR escape, GD Slad'ran, DTK Novos, AN (part of the cross-dungeon run).

Offline estimate with these limits (b1-b11, rogue samples in a cleave): a clear candidate exists 53% (first hall),
55% (along 316), 67% (along 336). Expect the rogue's cleave hits about halved, not gone.
Binary ws-dtk-1213i a66f30e2e50ca0d78b9f5cf89de56eecfea30c9a153fd27f9d3465ff27cd8822, playerbots diff a15cf750.

## b12 result (ws-dtk-1213h): 8/8 kills, 2 deaths (realm 7: tank 969.9 s, shaman 981.3 s, King Dred room), 0 aborts

- Same as the b10 realm 4 near miss: the priest, full mana, 26 yd from the tank at (-522.7,-722.1), out of its sight,
  wanded King Dred (5019 every 1.3 s) while the tank went 26.4k -> 0 in 9 s; the shaman died after.
- Mechanism (cast-vs-move log): "reach party member to heal" walks are POSITIONING moves, which yield to a cast. The
  next tick the reach fails (its move is pending), the relevance-5 "shoot" runs, its cast stops the walk
  (MotionMaster::Clear + StopMoving): about 1 yd per cycle, never into sight. Shoot stopped heal walks 1015 times in
  b1-b12 (b12 r7 10, b10 r4 10); Penance 34, Flash Heal 12 (heals on someone in sight: fine).
- Human: a healer who cannot see the tank walks until it can; a wand is filler shot standing.
- Cleaves in b12: rogue hits 18 (2.3/run), members under 35% from a cleave 3, no cleave death.

## b13 plan (ws-dtk-1213j): T9 + T10 + D1

- T10 (shared, PlayerbotAI.cpp CanCastSpell / TryYieldMovementForCast): an autorepeat shot (wand, Auto Shot) is never
  cast while moving and never stops a move; it resumes when the bot stands.
  Count: `./shoot.sh bN/realm*` shoot_yields_heal_walk (b1-b12: 1015, b12 0-10/run) -> 0; Dred room tank lowest HP
  (b1-b12 lows 0% death, 2%, 4%) and reach FAILED with the tank under 50% (b1-b12: 7 runs of 96).

### T10 review (independent read-only subagent) and handling

Verdict "ship"; no regression found. Non-autorepeat spells behave exactly as before; pulls stop the bot themselves
before shooting; flee/chase/vehicles unchanged; isMoving() clears when a point move ends. Notes:
1. Other filler casts can still cut a POSITIONING walk (priest smite/holy fire/mind blast under "healer should attack",
   an out-of-mana caster's frostbolt: CanCastSpell ignores mana, CastSpell stops the move before prepare fails). Not
   seen here: of 1064 heal-walk yields in b1-b12, Shoot 1015, the rest heals on someone in sight. Leftover: the general
   rule would be that no lower-relevance action stops a higher-relevance move in flight.
2. Hunters re-arm Auto Shot only after a walk ends (small damage loss; no hunter in these groups). Leftover.
3. Raid taunt fallbacks calling CastSpell("shoot"/"throw") are refused during positioning moves. Raid only. Leftover.
4. The shoot_yields count drops to 0 by construction. Measure the outcome instead: `./shoot.sh bN/realm*`
   reach_failed_samples (b1-b12 5.9/run), Dred room tank lowest HP under 20% (7 of 96 runs),
   dred_reach_failed_tank_lt50 (17 samples in 96 runs), and D1's trace for what still fails.
Binary ws-dtk-1213j e6be6272a26d1b95019c38ed283941db375b0a6b9e5c70e7422bfe94ff33d6f0 (T9 + T10 + D1),
playerbots diff 17f3e45a.

## b13 result (ws-dtk-1213j: T9 + T10 + D1): 7/8 kills, 1 wipe (realm 8, 235 s, first hall), 0 deaths elsewhere

- Wipe chain: the north Wretched Belcher 127404 patrols 21-25 yd from cluster 1's hold (-345.3,-630.1) (waypoints 11-13
  of path 1274040). Passing, it aggroed the mage waiting 3 yd ahead of the hold (194.2 s, 17 yd); the tank hammered it
  (stunned 10 yd out), reached melee and "tank assist" took it 31 yd into the room, where cluster 2 joined (10 mobs in
  15 s). Belcher-first engages on a non-tank at the hold in b1-b13: 6 of 104 runs (b1r6 b2r3 b7r2 b7r7 b9r2 b13r8),
  victims standing at the hold itself, 16-17 yd; in 4 of them the tank went 15-31 yd forward (9-10 mobs), 1 wipe.
- Human: a group waits out of a patrol's reach and only the tank steps up to pull. Cluster 2 already pulls that way.
- T9 (melee out of other mobs' cleaves): no effect -> reverted. Trigger fired 6659 times in 7 runs, set behind OK only
  +115 over b12 (583 vs 468), rogue cleave exposure in the first hall 82% (b1-b11 79%), rogue cleave hits 4.75/run
  (4.5), members under 35% from cleaves 3 (b9-b11 0.2/run), rogue damage -3%. Diff kept as t9-d1-reverted.diff.
  The cleave exposure stays a leftover: melee behind its own mob is in front of the others because the tank holds
  merged packs on all sides of itself (tank face only weighs ranged members).
- T10: reach FAILED samples 2.9/run (b1-b12 5.9), tank under 50% with reach FAILED in the Dred room 0 (17 in 96 runs),
  Dred room tank lowest 24-79% (realm 8 wiped before Dred). D1 trace (priest reach rejects, 8 runs):
  previous_move_pending 230, duplicate_destination 129, movement_blocked 20. D1 removed (logging only).

## b14 plan (ws-dtk-1213k: T10 + route T11; T9 and D1 reverted)

- T11 (route): packs 301-306 hold= moved to cluster 2's hold (-357.5,-619.7; 37 yd from the belcher's path), stay=1
  (the group stays there while the tank pulls from from=-345.3,-630.1), away=127404:26 (the tank goes to from only
  while the belcher is 26 yd or more from it; its path comes to 21 yd). Same pattern as Halls of Lightning 627/655.
  Count: `./hall1.sh bN/realm*` c1_first=127404 with a non-tank victim (b1-b13 6/104) -> 0;
  members_max_from_new_hold at cluster 1's first engage (b13 ~16 yd) -> under ~6.
- T10 unchanged; `./shoot.sh` as above.

## b14 result (ws-dtk-1213k: T10 + route T11): 8/8 kills, 0 deaths, 0 aborts

- T11: cluster 1 first engaged by the tank 8/8 (belcher-first on a member 0/8; b1-b13 6/104), the group 0-3 yd from
  the new hold at the engage (b13 16-19 yd), no stall (engage 200-279 s, as before).
- T10: reach FAILED with the tank under 50% in the Dred room 0; reach FAILED samples 1-9/run.
- Near miss: realm 3, King Dred room, tank 7% at 1046 s. The priest healed it until 1038.5 s, then a flee and King
  Dred's Bellowing Roar (22686, aura on the priest 4 s) - no heal for 8 s while the tank went 26.4k -> 1.6k; Pain
  Suppression at 1046.6.
- Correction: "no boss here fears" (the T12 fear-ward draft) was wrong - Bellowing Roar is cast with DoCastAOE and
  shows only as auras, not in spell rows. It fears everyone within 35 yd at 67% and 34% (boss_dred.cpp). In 112 runs it
  feared the priest 217 times, the shaman 210, rogue 120, mage 117, tank 105; every severe Dred-room tank low came with
  a priest roar fear: b10r4 2%, b8r2 4%, b12r7 6% (tank dead 14 s later with the wand problem), b14r3 7%. The ward on
  the tank does help here, so the fear-ward draft is dropped.

## b15 plan (ws-dtk-1213l: T10 + T11 + T12)

- T12 (DTK layer): King Dred Tremor Totem. While Dred is alive, fighting and above 30% (both roars still to come), a
  shaman with Tremor Totem keeps one down (dred tremor totem, ACTION_HIGH + 5); its Strength of Earth / Stoneskin /
  Earthbind / Call of the Elements are multiplied out meanwhile (they would put the bar's earth totem back). Human: a
  Tremor Totem for Dred's roars. The priest was within 28 yd of the shaman at 39 of 40 priest roars checked (pulse 30 yd).
  Count: `./roar.sh bN/realm*` tremor casts (b10-b14 0/run) -> >= 1/run; priest_fear_s (7.6 s/run) and all_fear_s
  (26.8 s/run) down; dred_tank_low (severe lows < 10%: 4 in 112 runs).
- b15 + b16 on ws-dtk-1213l make the 16 (b14 was on 1213k).

## b15 result (ws-dtk-1213l: T10 + T11 + T12): 8/8 kills, 0 deaths, 0 aborts

- T12: tremor 1-2/run (b10-b14 0); priest roar-feared 3-6 s/run, mean 4.4 (7.6); all members 9-22 s, mean 15.8
  (26.8); Dred room tank lowest 27-67% (b1-b14 severe lows 2/4/6/7%).
- T11: tank-first 8/8, group 0-3 yd from the new hold.
- Regression from T11's away= (realm 7, tank 12% in the first hall): with the cluster 1 pull gated until the north
  Belcher is 26 yd off, it is mostly not pulled with cluster 1 - Belcher engaged > 25 s after cluster 1: b10-b13 0/32,
  b14 1/8, b15 7/8 (`./belcher.sh`). Item 306 then pulls it on its own as it patrols past cluster 2; realm 7's tank
  walked 27 yd from the spot to reach it and body-pulled 127607/127606/127559, the south Belcher and 127551 (6 mobs,
  tank 12%, unhealed 4 s at 42%). The other 6 late Belchers came alone (tank lowest 50-89%).
- T11b (route, after b16): drop away=127404:26 from 301-306, keep hold/stay. The away gate only stopped the Belcher
  from aggroing the tank at the spot, which is harmless now that the group waits 37 yd back. Count: belcher.sh late
  (> 25 s) -> 0-1/8; hall_tank_low; hall1.sh belcher-first on a non-tank stays 0.

## b16 result (ws-dtk-1213l, route with away=): 7/8 kills, 1 wipe, 0 aborts

- Realm 1 wipe (266-293 s), the T11 away= regression: the north Belcher was left out of cluster 1 (engaged 46 s after
  it); item 306's pull took the tank from the spot (-344.9,-629.7) to (-332.2,-638.4) and cluster 2 came (127607 and
  127439 at 16.6 yd, then 127404, 127403, 127559, 127604, 127558, 127605): 8 mobs, rogue first dead at 266.6 s.
  Realm 3: Belcher late as well, tank 10% in the hall. Belcher late b16 5/8 (b15 7/8, b10-b13 0/32).
- T12: tremor 1/run in the 7 that reached Dred; priest roar-feared 1-5 s (7.6 before); all 5-18 s (26.8).

## b17 plan: ws-dtk-1213l + route T11b (away= dropped; hold/stay kept)

- b17 + b18 on these inputs make the 16. Counts: belcher.sh late -> 0-1/8; hall1.sh belcher-first on a non-tank 0;
  roar.sh as b15.

## b17 interim + T11c (route, after b17)

- b17 realms 1 and 8: Belcher late again (60 s, 44 s) with away= gone - the late Belcher comes from the new hold
  (fight 37 yd back, off its loop), not from the gate. Realm 8: item 306 (pull=35) started with the Belcher at ~36 yd
  between path points 9-10, beside cluster 2; pull action FAILED (out of the ~30 yd spell range), "reach pull" walked the
  tank 13 yd to (-333.8,-638.5), pull ended on the cap at 23.6 yd and cluster 2 came (127607, 127439, 127559 ...).
- Human: wait at the doorway for the patrol to come by and pull it at its nearest point, away from the next squad.
  Bot: item 306 fires at 35 yd (edge), past the paladin's spell range, as the Belcher walks along cluster 2
  (path points 10-12 are 3.5-10.9 yd from 127606/127607/127439); the tank walks after it. b14-b16 had away=127404:26 on
  306 as well, which refused the pull at the nearest point (21 yd) and let it go only on the far side.
- Geometry (waypoint_data 1274040 + unit samples b14-b16, pre-engage): closest approach to the spot 21.0-21.5 yd on
  every loop; with centre <= 23.1 yd (edge 22) the nearest cluster-2 mob is >= 11.2 yd (assistance radius 10,
  Avenger's Shield jump 10). Belcher bounding radius 0.725.
- T11c: s=127404 pull=35 -> pull=22. Count: `./belcher.sh` c2_with_late_belcher -> 0 (b14-b16: 5 of 13 late runs, 2-7
  mobs each; those 5 are the tank lows 0/10/12/22/50%); hall_tank_low.
- b18 + b19 on ws-dtk-1213l + route T11b+T11c make the 16. b17 (T11b only) does not count.

## b17 realm 7 death + T13 (shared, avoid aoe; under review)

- Mage died at 813 s in the Novos room (along 662): Evocation 12051 begun at 806.4 (mana 15%), Novos' Blizzard 59854
  (dynobj r=8, 6 s, a tick every 2 s) placed on the spot at 807.6; ticks 3373 x3 at 809/811/813 + Wrath of Misery 59856
  2.2-2.5k. Position unchanged 807-813. Log: "avoid aoe - OK" once, then FAILED: the escape MoveTo was accepted and
  never made - the server does not move a unit during a movement-preventing channel. First Novos death in b1-b17.
- Human: break the channel and step out. Bot: keeps channeling, the escape waits for the channel's end. Dungeon layers
  already interrupt before their own escapes (HoL, PoS, FoS, HoR, several raids); the shared avoid aoe does not.
- T13: AvoidAuraWithDynamicObj - before FleePosition, if a channel prevents movement and is the bot's own spell
  (HasSpell), InterruptSpell(CURRENT_CHANNELED_SPELL). Only when the bot carries a harmful dynobj aura of radius
  <= MaxAoeAvoidRadius and not whitelisted (existing checks above).
- Count `./blizz.sh`: blizz_3tick_channel (b10-b16: 2 in 56 runs; b17 1, the death) -> 0. blizz_3tick (8 in 56) and
  blizz_2tick (65) are context; non-channel 3-tick clouds (cast-time spells in progress, a step not out of r=8) are not
  this change.

### T13 review (independent read-only subagent): ship with changes - handling

1. Interrupt fired before knowing a move happens (FleePosition can fail: 1 s flee interval with 5 yd steps, no point,
   MoveTo refused when rooted / floor guard / vehicle passenger / pending move); avoid aoe has no back-off
   (lastMoveTimer only set when TellWhenAvoidAoe), so a rooted caster would be interrupted every GCD. -> Taken: the
   interrupt moved inside `if (FleePosition(...))`. Verified PointMovementGenerator::DoInitialize sets
   i_recalculateSpeed while movement is prevented by casting and DoUpdate relaunches the spline once it is not, so the
   accepted move starts when the channel is gone.
2. No interrupt/recast loop: avoid aoe moves are TACTICAL, CanCastSpell/CastSpell refuse channels while moving. Noted.
3. Long cooldowns lost (Evocation, Tranquility, Divine Hymn, Hymn of Hope): accepted, against standing in the cloud;
   AreaDebuffValue takes any harmful dynobj (also DUMMY), filtered only by whitelist and 15 yd. To watch in regression.
4. Gameobject/item channels fail HasSpell; SPELL_ATTR5 move-allowed channels excluded; Penance (47757/47758 vs learned
   47540) untouched as today. Noted.
5. InterruptSpell is right (RequestSpellInterrupt loses a tick; generic casts return early from UpdateAI). Noted.
6. Vehicle driver: the vehicle moves, the bot's channel does not block it. -> Taken: `!bot->GetVehicle()`.
   Ground traps / creature clouds have the same stall, not covered (not a regression; leftover).

## b17 result (ws-dtk-1213l, route T11b): 8/8 kills, 1 death (realm 7 mage, Novos Blizzard during Evocation -> T13)

## b18 plan: ws-dtk-1213m (sha 1b42d513..., T10 + T12 + T13) + route T11b + T11c

- b18 + b19 on these inputs make the 16. Counts: belcher.sh c2_with_late_belcher -> 0; blizz.sh blizz_3tick_channel
  -> 0; hall1.sh, roar.sh as before.

## b18 result (ws-dtk-1213m + T11c): 8/8 kills, 0 deaths, 0 aborts
- T11c: late Belcher 5/8, cluster 2 with it 0 (b14-b17 6 of 15). T13: one Evocation cut in a Blizzard (realm 5, 884 s),
  the mage stepped out after one tick (blizz_3tick_channel 0).

## b19 result (same inputs): 8/8 kills, 1 death (realm 4 shaman, first hall, 234 s)
- wipe_trace: the tank pulled cluster 1 from the spot at 218 and ran back to the hold (-357.5,-619.7) where the group
  waits (stay=1, no fight=): the pack lands on the group. The tank was in its pull phase until ~229 ("pull made action
  ... useless"), no AoE threat yet; the shaman stepped 6 yd forward and opened Chain Lightning at 224.6 (the opening
  threat gate counts 4 s from the mobs' combat, spent on their 9 s run back). At 231-232 Drakkari #109 and Tormentor
  #150 turned on it, Tormentor #152's Cleave splashed it (5564), the Belcher hit it; 16.8k -> 0 in 3 s.
- Count `./c1aggro.sh` (cluster-1 mobs with a non-tank victim, unit-seconds, first hall): b10-b13 (fight at the spot)
  11-33 per batch, 4-7 runs of 8; b14-b19 (fight on the group) 24-73, 6-8 runs of 8.
- Human: the tank stops ahead of the group and gathers the pack there. The route key for it exists (fight=, Oculus
  pack 793: "fought on the hold, the pack stood on the healer").

## T11d (route): packs 301-306 fight=-345.3,-630.1,11.9 (the pull spot, 16 yd ahead of the group; cleave chain ~12.5)
- Group still waits at the hold (37 yd from the north Belcher's loop); only the tank stands at the spot (21 yd from it
  at its nearest; tank aggro is harmless). Count: c1aggro.sh unit_s back to <= b10-b13 (~21/batch); hall member deaths
  0; belcher.sh, hall1.sh unchanged. b20 + b21 on ws-dtk-1213m + route T11b-d make the 16.
- Not changed: cluster 2 (307-315) also fights on the hold (since T2), `./c2aggro.sh` 32-93 unit-s per batch in every
  era, no death in b14-b19 - leftover.

## b20 result (ws-dtk-1213m + route T11b-d): 8/8 kills, 0 deaths, 0 aborts
- T11d: c1aggro.sh 1 unit-s in 1 run of 8 (b14-b19 24-73 per batch). The tank stands 8/14 s after the pull at the spot
  or up to 9 yd ahead of it. The north Belcher joins cluster 1 again (7/8 within 3 s, like b10-b13); c2_with_late 0.
- Hall tank lows 14% (realm 8) and 22% (realm 1): cluster 1 + Belcher + 127606 (cluster 2, 9.9 yd from 127609, comes on
  assistance - also before T11d) on the tank, 23k in 5 s; the priest shielded at 208.5, Pain Suppression 210.7, Penance
  211.7, the tank recovered. Not a new failure; watch in b21.
- c2aggro.sh 42 (in range of earlier batches).
