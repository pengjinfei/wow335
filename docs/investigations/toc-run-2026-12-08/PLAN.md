# ToC full run, smoke batch toc-1208a

- Why: the Trial of the Champion has only isolated boss scenarios (Sept, pre upstream refactor 963d6948c/8c81db4af).
  The full run needs a route: entrance, then the herald's three gossip stages.
- Change: route 650 (new), scenario heroic-toc5-run-h5g (new), playerbots DungeonRunAdvanceAction checks the gossip
  option's DB conditions before clicking (menu 10614 option 3 needs aura Ride Vehicle).
- Measure: does each stage start (progress 0 -> 6 -> 8 -> 9), time per stage, wipes per stage, stalls.
- Risks: the leader may never mount (dungeon run advance vs toc lance/mount priority); joust phase was 2/5 in isolation;
  the gossip until= holds the leader by the herald during the mounted fight.
- Realms 1-4, one attempt each.

# toc-1208d: heal the marked member first

- Why: toc-1208b 7/7 kills but 4 of 6 deaths were Black Knight phase-3 ranged, each carrying Marked For Death (heroic
  67882, +200% magic damage taken, 10 s, a new target every 9 s): a Death's Bite on the marked is 7-11k of a 17k pool,
  and the healer (mana 13-17k of 21k, often idle) shielded members at 64-83% instead (see FINDINGS).
- Change (one variable): playerbots `PartyMemberToHeal` and the party-member health triggers use health / damage-taken
  factor for a member whose aura-87 factor is at least 2 and whose health is below almost full (85%). Nothing changes
  for anyone else. Binary ws-toc-1208d = ws-toc-1208c + this.
- Measure: deaths of marked members in phase 3 (toc-1208b: 4 of 15 non-tank marked windows >= 5 s); phase-3 deaths;
  kills. Guard: no new deaths elsewhere (the factor is >= 2 only for such debuffs).
- Risks: a member at 84% marked outranks a 40% unmarked one (84/3 = 28); the marked rotates every 9 s, so the others
  wait at most one window. Cross-dungeon regression needed before merge (shared layer).
- Realms 1-8, one attempt each.
- Second change in the same binary (asked and approved): `DungeonRunAdvanceAction::isUseful` is false while the bot is
  charmed. toc-1208c realm 4: the heroic Priestess mind-controlled the leader (67229, 339 s and 398 s); charmed, it saw
  no valid target in the remaining soldier groups, marked them done and stood at the herald until the 300 s abort.
  Measure: soldier stage stalls (toc-1208c 1/1) and leader mind controls per run (toc-1208b 0 on the leader in 7).
  Binary ws-toc-1208d sha256 07fd0d9c….

## toc-1208e (healer keeps the combat engine while its group fights out of its sight)

- Basis: 1208d realm 6, 211–234 s: Eressea's Polymorph + Blast Wave knocked the priest to (737.3,670.1), north of an
  east–west line-of-sight wall at y≈667 (x 708–784, the arena's north edge; `raidtest los` from the herald's spot sees
  nothing north of it, bots walk through it). The herald, so the grand champion fight, stands 5 yd south of it. With no
  attacker in sight the priest dropped to the non-combat engine (no heals, no "reach party member to heal") for 23 s at
  full mana; the shaman died at 232 s. Same in 1208b realm 5 (14 s, tank down to 7%). Priest north of the line in combat:
  11/15 runs, mostly 1–2 s.
- Change (playerbots, shared): `PlayerbotAI::HasFight` - in combat and an attacker in sight, or, for a healer, a group
  member within 2× heal distance on a threat list. Engine-sync and `DropTargetAction` use it.
- Metrics: anomalies.py `healer_nc_engine` and `tank_unhealed` in the champion fight (1208b+d: 3 episodes in 2/15 runs,
  37 s + 21 s); deaths per run; kills.
- Risk: healers in other dungeons now stay in the combat engine where they used to idle in the non-combat one with the
  group fighting out of sight (Tribunal) - cross-dungeon regression before merging.

## toc-1208f

- Basis: 1208e P3 deaths (realms 1, 4) - `HealerAutoSaveManaMultiplier` blocked Flash Heal on a marked member at
  55% mana every tick (non-tank branch has no low-health floor; raw health, not the mark). See FINDINGS.
- Change (one variable over 1208e): `ConserveManaStrategy.cpp` - `EffectiveHealthPct`, and `health >= LowHealth` guard on
  the non-tank LOW-efficiency rule. Binary `ws-toc-1208f` sha256 `2fdc0587…`; playerbots diff sha `908593e3…`.
- Metrics: P3 marked windows ending in death (1208e 2/24); "save mana made action flash heal" on a target under 45%
  effective health (expected 0); priest mana at the Black Knight's death (no OOM regression).
- Risk: more Flash Heals below 60% mana -> earlier OOM in long fights; shared layer, needs the cross-dungeon regression.
- Joust deaths untouched (separate change later).

## toc-1208g

- Basis: joust mounts lost after sitting on 0-1 Defend stacks with Defend ready (30% of the last 30 s vs 4% overall,
  1208b/d/e; 56% in 1208f's two losses). `ToCMountedAction::Execute` only Defends outside the charge cycle.
- Change (one variable over 1208f, ToC-only): Defend first when below 2 stacks (`joust-defend.patch`). Binary
  `ws-toc-1208g` sha256 `9d510721…`; playerbots diff sha `f2f7e899…`.
- Metrics (`mount.py`, `dismount.py`): share of mounted time at 0-1 stacks (1208f 8%), mounts lost before the stage
  dismount, joust deaths; joust duration (Charge held up to 2 s per Defend could lengthen it).
- Risk: slower champion kills in the joust.

## toc-1208h

- Basis: P3 marked deaths 9/97 windows (1208b-g), mage 5/31; Pain Suppression ready but never cast on the marked
  (generic protect target needs a melee attacker). Ice Block (10 s) covers the whole 10 s mark.
- Change (ToC-only): trigger "toc marked" -> ice block / cloak of shadows; "toc party member marked" -> Pain Suppression
  on the marked member. Binary `ws-toc-1208h` sha256 `67892447…`; playerbots diff sha `8aada0b1…`.
- Metrics: marked windows ending in death; casts of 45438 / 31224 / 33206 during marks; P3 length (mage idle in Ice Block).
- Risk: Ice Block/Cloak/Pain Suppression may already be on cooldown from earlier bosses; mage DPS loss lengthens P3.

## toc-1208i

- Basis: 1208h FINDINGS. 4 of 24 Paletress fights (1208b-h) had deaths, all in the Memory phase: back-to-back Holy
  Smite spikes (93-117% of max HP in 3 s). She is interrupt-immune; the priest already shields every ~4.6 s. In two
  cases the victim started the spike at 56% / 84%: the disc "almost full health" node has only Prayer of Mending and
  Renew, so the priest wanded while a non-tank sat at 60-85%. Option chosen with an independent sub-agent review
  (alternatives: Holy Fire positioning, variance, core scheduler change; Heroism timing kept as the next candidate).
- Change (one variable, ToC only): trigger "toc paletress top up" (healer, Paletress Reflective Shield on and her
  Memory alive, a non-tank in range below AlmostFullHealth 85%) -> Penance on the lowest such non-tank at
  ACTION_LIGHT_HEAL + 4 (14).
- Metrics: deaths in the Memory phase; non-tank health at spike start; time non-tanks spend below 70% in that phase;
  priest wand GCDs in that phase; priest mana at phase end. Death counts alone cannot separate ~4 Paletress fights.
- Risks: Penance channel (2 s) delays a shield when a spike starts; mana (bounded by save-mana below 60%).
- Result: 8/8, 3 deaths (2 Paletress Memory phase, 1 grand champions). Penance on non-tanks 3-5 -> 5-6 per phase,
  non-tank average health / time below 70% unchanged (`memhp.py`); both deaths were 6-7k spikes from 73-77%.
  Reverted (diff kept as `playerbots-1208i.diff`).

## toc-1208j

- Basis: 1208i. Non-tank damage taken in the Memory phase is steady at 1.6-2.5k/s in every batch (`memsrc.py`), so
  1208d-f (0/14 Paletress fights with deaths) vs 1208g-i (5/11) is chance, not a regression. Deaths are random spikes;
  the remaining lever on all of them is exposure time. Heroism went on the argent trash at 325-350 s in 8/8 runs of
  1208h (10 min cooldown), so the ~55 s Memory phase never had it, nor did the Black Knight (one run at 795 s).
- Change (one variable, ToC only, source = 1208h + this): `ToCHeroismMultiplier` zeroes Heroism/Bloodlust unless
  Paletress's Memory phase or the target is the Black Knight; the "toc paletress shield" node also pushes Heroism /
  Bloodlust (ACTION_RAID + 3) since the Memory is not a dungeon boss for the generic boost trigger.
- Metrics: Heroism cast time; Memory phase length (55-60 s baseline); deaths in the phase; Black Knight length and
  P3 deaths for Eadric runs (Heroism now there).
- Result: **8/8, 2 deaths**, both Black Knight P3 marks. Heroism at 487-511 s in the 3 Paletress runs (Memory phase
  46-50 s, was 53-60 s; 0 deaths in 3 fights) and on the Black Knight (664-711 s) in the other 5. Kept.

## toc-1208k

- Basis: 1208j deaths: realm 1 and 3 the shaman was marked twice running (698/707 s, 699/708 s); Pain Suppression
  (3 min) went on the first mark; realm 3 the shaman died on the second, realm 1 the priest was marked next and died.
  Death's Bite has an unlimited radius (SpellRadius 28 = 50000), so no positioning answer. The prot paladin knows Hand of
  Sacrifice (6940, never cast in ToC) and Divine Sacrifice (64205, only on "medium group heal setting").
- Change (one variable): paladin "toc sacrifice marked" (Hand of Sacrifice on the marked member, EMERGENCY + 6) and
  "toc divine sacrifice marked" (EMERGENCY + 5) when the marked member is 1.5 s into the mark with none of Pain
  Suppression / Ice Block / Cloak / Hand of Sacrifice.
- Metrics: P3 marked windows ending in death; casts of 6940/64205 and on whom; tank deaths/health in P3.
- Result: **8/8, 1 death** (rogue, grand champions, 203 s). P3: 0 deaths in 22 marked windows; Hand of Sacrifice
  cast in 6 runs, Divine Sacrifice in 4, each on a later mark after Pain Suppression. Kept.

## toc-1208l

- Basis: 1208k realm 3 rogue: Blast Wave 4.6k, then Fan of Knives 4.4k + the hunter's Lightning Arrows/Shoot 5.3k +
  4.9k within 0.25 s from 75%. Across 1208b-k the warrior champion's Bladestorm (63784, 8 yd, 6 s, every 15-20 s) is
  the largest champion damage on non-tanks: rogue 20.6k per fight on average (> its 18.5k), mage 13k, shaman 11k,
  priest 8k when it Intercepted them (it resets threat and Intercepts a player 8-25 yd away every 7 s).
- Change (one variable): non-tanks within 11 yd of a unit with the Bladestorm aura move away to 11 yd
  ("toc bladestorm" -> "toc avoid bladestorm", ACTION_RAID + 7). Only while the aura is up (6 s).
- Metrics: Bladestorm damage on non-tanks per fight with the warrior present; champion-fight deaths; rogue DPS loss
  (champion fight length).
- Result: **8/8, 1 death** (mage, champion fight, 213 s: warrior hit 8k after Poison Bottle DoTs). Bladestorm damage on
  non-tanks per fight with the warrior: 21-23k (1208k 22-33k; one run 1.8k). The avoid fires ("toc avoid
  bladestorm - OK"), but the fight is against the north wall: realm 2 priest/mage/shaman 3-7 yd from the warrior,
  the priest could only step from y 665 to 668. Kept (helps the rogue), not enough.

## toc-1208m

- Basis: 1208l. The ground fight happens where the champions regroup at the north wall (y ~650-668); ranged and the
  healer stand within Blast Wave (10 yd), Bladestorm/Fan of Knives (8 yd), and the warrior Intercepts a player 8-25 yd
  away every 7 s (hits on the Intercepted mage/shaman 12-16k per fight). Human answer: ranged at range.
- Change (one variable): non-tank ranged (incl. the healer), on foot, with a ground champion within 20 yd move to 28 yd
  from the champions' centroid towards the arena centre (bearing offset -0.5/0/+0.5 rad per bot), ACTION_RAID + 1.
- Metrics: champion damage on ranged (Blast Wave, Bladestorm, Fan of Knives, the warrior's hits); ranged distance to
  champions; champion fight length; champion-fight deaths; tank health (heals from 28 yd).
- Risks: healer moves before critical heals (priority 61) for ~3 s at the start; oscillation if the tank moves.
- Result: **8/8, 0 deaths**. Champion damage on ranged + healer per run 17-45k (1208k 38-80k, 1208l 38-98k).

## toc-1208n

- Same binary/source as 1208m, unchanged inputs: second consecutive batch for the stop criterion (two 8/8 zero-death
  batches in a row).
- Result 1208n: **8/8, 1 death**: realm 5 priest, Paletress Memory phase, 540 s, 100% -> 0 in 2.6 s (Holy Fire 2.5k,
  Smite 5.4k, Holy Fire DoT 3.7k, Smite 5.6k, Waking Nightmare 2x0.9k) at 24 yd from her. Criterion not met.

## toc-1208o

- Basis: healer deaths in the Paletress fight (1208h realm 4, which started that wipe; 1208n realm 5) both included
  Holy Fire, a random player within 30 yd (edge to edge). The tank stands next to her or her Memory (2-3 yd).
- Change (one variable): the healer (on foot) moves to 34 yd from Paletress when closer than 32 yd
  ("toc paletress range", ACTION_RAID + 1). HealDistance 38.5 keeps the tank in range.
- Metrics: Holy Fire hits on the priest; priest distance to Paletress; tank health; deaths.
- Risk: SpellDistance 28.5 filters some PW:S-on-party variants, so ranged on the far side may get fewer shields.
- Result 1208o: **8/8, 0 deaths**. Holy Fire on the priest: 2 hits in 4 Paletress fights.

## toc-1208p

- Same binary/source as 1208o, unchanged inputs: the second consecutive batch for the stop criterion.
- Result 1208p: **8/8, 2 deaths**, both joust: realm 2 and 3 mage lost its mount (130 s, 125 s) and died on foot 2.9 s
  / 7.3 s later to Charge 8.5k + Thrust 8k. Mount losses per batch 1208f-p: 4 3 3 2 3 4 3 3 3 3 4; deaths after a loss
  0 in 1208f-o (31 losses), 2 of 4 in 1208p.

## toc-1208q

- Basis: Defend (66482) is -30% damage taken per stack (aura 87, bp -30): 3 stacks take 10%, 2 take 40%. In the 30 s
  before a lost mount the rider sat below 3 stacks with Defend off cooldown 34% of the time (all riders 12%).
- Change (one variable): `ToCMountedAction` casts Defend first below DEFEND_MAX_STACKS (3) instead of below 2.
- Metrics: mounts lost per batch (baseline ~3), joust deaths, joust length (1208p 116-184 s), Defend stack distribution.
- Risk: Charge held back up to 2 s more often -> longer joust.

## toc-1208r

Fix the 1208o range move (one change): when straight back from Paletress leaves the arena, take the nearer rim point
(radius 39) that is still 34 yd from her; return false (so the heals run) when the spot is not at least 1 yd farther from
her than the bot is now. Self-check with the realm 8 geometry: rim point 39.0 from centre, 34.0 from Paletress, 14 yd
move, 32 yd from the rogue (within heal range). Metric: Paletress deaths, and in-place range ticks (expect 0).
Binary `ws-toc-1208r` sha256 `e496ea8b…`, playerbots diff `3bfdb52e…`.

## toc-1208s

One change: in the Memory phase a bot below 80% health casts Cloak of Shadows (EMERGENCY+6; only the rogue has it).
Smite, Shadows of the Past and Holy Fire are spells; the bleed is physical. Replaying the three deaths: the rogue
crossed 80% 1-3 s before the killing pair each time (realm 4 1208q 78% at 555 s, death 557; realm 8 77% at 565, death
568; realm 6 1208r 70% at 562, death 565). Cooldown 90 s; Black Knight P3 (Marked For Death, also cloak) starts more
than 90 s later. Metric: rogue deaths in the Memory phase, cloak casts there and their time vs the death pattern.
Binary `ws-toc-1208s` sha256 `8d3b2464…`, playerbots diff `067197ac…`.

## toc-1208w

One change, the sacrifice target (`FindUnprotectedMarkedMember`): check every marked member (marks overlap up to 1 s),
skip a mark with < 2 s left, and keep the 1.5 s grace only for mages and rogues (own Ice Block / Cloak). Replaying
1208v realm 6: no Hand at 742.5 s (1.8 s left), Hand on the priest at its mark. Metric: Black Knight P3 deaths, Hand and
Divine Sacrifice casts by remaining mark time. Binary `ws-toc-1208w` sha256 `925a7046…`, playerbots diff `29a59b4d…`.

## toc-1208x

Same as 1208w except the grace before Hand/Divine Sacrifice: 0.5 s for every class, so the marked member's own Ice
Block / Cloak / Pain Suppression (same-tick emergency actions) lands first and the paladin's cooldowns stay for the
next mark. Metric: Black Knight dips and deaths, Hand/Divine Sacrifice on already-protected marks.
Binary `ws-toc-1208x` sha256 `5918981b…`, playerbots diff `17b2c6dd…`.

## toc-1208y

One change to the champion spread: ranged and the healer also trigger when the warrior champion on foot (Mokra/Jacob)
is within 28 yd (Intercept 25 yd plus both object sizes, `IsInRange`), and the spread point is pushed to 31 yd from the
warrior, then clamped to the arena; when the spot is within 1.5 yd of the bot the action fails so the rotation runs
(the 1208q lesson). Metric: Intercepts on non-tanks (x: 20), champion deaths and dips, priest heal range to the tank.

## toc-1208z

One change: `toc mount near` is active whenever the bot is on foot and `ToCMountAction::FindMount` finds a free friendly
mount (was: a warhorse and a battleworg both within 100 yd). The instance counts a re-mount (`DATA_REACHED_NEW_MOUNT`),
and the spare mounts despawn when the champions dismount, so it only acts during the joust. Metric: time on foot after
a lost mount, deaths after a loss.

## toc-1209b

One change to `toc memory low` (Cloak of Shadows): active while Old Wounds is on the bot or below 50% health, in the
Memory phase (was: below 80%). The lethal pattern is the bleed plus two spells inside its 12 s; the Cloak (5 s, 90 s
cooldown) should cover the bleed, not a Smite dip before it. Metric: Memory-phase rogue deaths/dips, Cloak time vs the
first Old Wounds on the rogue.
