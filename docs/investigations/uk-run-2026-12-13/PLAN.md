# Utgarde Keep heroic full run (heroic-uk-run-h5g), home-mbp, branch uk-2026-12-13

Goal: 16 consecutive entrance full runs killed, zero deaths, no aborts.

## Baseline (12 archived UK runs, 12-10..12-13 regressions; all kills; 10 member deaths)

Deaths, `wipe_trace.py --deaths`:
- 6 in the forge room at 190-265 s: a non-tank member alone with Metalworker 206 / Forge Master 214, the tank 42-46 yd off (xd1 x2, regress r1, regress r2, an-r2, gd-12b q1).
- 1 first pull 69 s (an-r2): tank walks into pack 114 in melee (no ranged pull), 4-5 elites, mage at 10 yd.
- 1 pack 897 area 931 s (an-r2): rogue walks to the pack (cc mark/sap), Runecaster + Ironhelm.
- 1 proto-drake 335 s (an-r1), 1 Ingvar Woe Strike 1702 s (an-r2, priest walked 19 yd toward the boss).

## F1 - pack 205 pull spot off the navmesh island (route)

Chain: forge death <- member alone near 206/214 <- member walked north round the forge pit (path points
(333,-17.5) (337,-6) (339,-2.7) then east past 214/206) <- its follow move to the tank's side is a partial navmesh
path (`.raidtest path`, realm 8: type 0x04, 100 yd, ends 17.8 yd short) <- the tank fights pack 205 at
(375,-28)/(377.7,-26.6), a navmesh island (path out of it ends after 6.7 yd) <- route `from=375.0,-28.0` (first
departure from human play: a player tank fights where the group can walk to; the island is a navmesh artifact, the
floor is walkable, the tank reaches it with a straight move).
Human / bot / gap:
1. Human: the group stands together; the tank pulls the Forge Master from a spot in sight and the ranged walk the
   few yards straight to it (mechanics, no guide needed).
2. Bot: 12/12 runs at least one member walks 20-25 yd away from the tank towards 206/214; 16 first hits on a
   non-tank by 206/214/222 with the tank > 25 yd off; 6 deaths.
3. Gap: the fight spot is not reachable on the navmesh, followers take the incomplete detour path.
Change: `pack 205 ... pull=28 from=382.0,-44.0,22.75` (main navmesh: path from the group's spot type 0x01 28 yd; LOS
to the Forge Master 28.1 yd; side pack 186 21.5 yd away, dead by then in all 12 runs, killed with 196).
Count: `python3 tools/firsthit.py forge2 <realm dirs>` non-tank first victim with tank > 25 yd: 16/12 runs -> 0.
Risk count: pack 186 engaged in the 205 fight (segments chain list).
Not fixed (noted): any follower asked for a spot on a navmesh island takes the partial path; generic shared-layer
gap, no other UK spot shows it in walkaway.py (tools/walkaway.py).

## F2 - pack 114 pulled from the corridor (route)

Leader logs `approach item=2 target=Dragonflayer Weaponsmith los=false to=target` in 7/7 logged runs: its target
(125906 parked at (258,-66.9)) is behind a pillar from the whole corridor, so it walks until in sight, often to melee
(no `pull item=2` in 3/7). Metalworker 125900 is in sight from (240,-64) at 24.8 yd; the spot logic pulls any member
in reach and sight.
Change: `pack 114 ... pull=28 from=240.0,-64.0,24.7` (28 yd from pack 118's stationary Metalworker; path from pack 66
type 0x01; pulled pack can be led 41 yd back to node 53).
Count: `python3 tools/firsthit.py room1 <realm dirs>`: 118 Metalworker engaged within 15 s of the first 114 engage
9/12 -> fewer; non-tank first victims in room 1: 7 -> fewer; deaths in 114/118 fight 1.

## F3 - no crowd control before the pull on sap-failure packs (route)

Chain: rogue death (931 s pack 897, 335 s pack 435) <- rogue alone at the pack in melee <- leader `trash cc mark`,
rogue walks in to sap, the pack opens on the rogue (wipe_trace: tank did "trash cc mark" 2-4 s before) <- cc picked
for 3-mob packs (FoS/PoS use cc=0 for the same failure).
Change: `cc=0` on packs 435 466 897 909 1758 (packs where a mob opened on the rogue with the tank > 12 yd off).
Count: `python3 tools/openers.py --far 12 <dirs> | grep -- "-> 1053"` rows at those five packs (baseline 1758 area
25, 909 area 15, 435/466 13) -> near 0.

## Ingvar Woe Strike (1 death, not changed)

Woe Strike 59735 (heroic) is a 10 s curse: every heal the tank receives deals 1749 shadow to the healer (Spell.dbc).
Priest backlash every run: 2-26 hits, worst 5 s 3.3k-15.6k. The mage decurses the tank 1-3 times in 11/12 runs; in
the death run (an-r2) both logged attempts hit the global cooldown (result 67 NOT_READY) and none landed.
One case; watch in b1+ before touching the heal/decurse layer.

## b1 result (2026-12-13 08:32-09:02, ws-uk-1213a, route F1+F2+F3)

7 kills, 1 abort (realm 3: tank stuck 300 s at 369.0,-10.9), 4 deaths, all in the forge room at 246-298 s.
- F2 works: 118 chained within 15 s of the 114 engage 9/12 -> 1/8; room-1 non-tank first victims 7 -> 1 (a pet).
- F3 works: rogue openers at the five cc=0 packs 62/12 runs -> 2/8.
- F1 partly: NW wander (nw.py) 12/12 -> 1/8; forge2 non-tank first victim with tank > 25 yd 16/12 -> 6/8.
  New: pack 238 (side=1, Metalworkers at 393,-1.8) engaged 0/12 -> 6/8 (`tools/side238.py`); r1 death and the r3
  abort (238 Metalworker parked at 372,-13 out of reach, full hp, 300 s) come from it.

## F4 - pack 206 pulled from the west side of the forge pit (route)

Chain (b1 r3/r4/r5 logs): forge death <- 206 opens on a member that arrives first from the west (333,-17) while the
tank is 45 yd off on the east strip <- after the 205 kill the leader logs `approach item=10 target=Dragonflayer
Metalworker dist=62 los=false to=target` and walks north along the east strip (375,-26)->(375,-13)->(374,3), passing
pack 238 at 20 yd; trailing members path round the west <- pack 206 has no pull spot (first departure: a player tank
walks the group back round the west corridor and pulls the Metalworker from range; mechanism inference).
Change: `pack 206 ... pull=28 from=326.0,-24.0,22.75` (LOS true 25.4 yd; complete navmesh paths from 205's spot
(382,-44) 60.9 yd, from the group spot 35 yd, to 214 36.7 yd and 222 47.3 yd; 214 is 36 yd, 222 43 yd away).
Counts: `tools/side238.py` runs with pack 238 engaged 6/8 -> 0; `tools/firsthit.py forge2` 6/8 -> 0;
stalls at the east strip (abort note "tank at 36x,-1x") 1/8 -> 0.

## b2 result (2026-12-13 09:08-09:35, ws-uk-1213a, route F1-F4)

8/8 kills, 0 deaths, 0 aborts (zero-death streak starts here: 8/16).
- forge2 non-tank first victim with tank > 25 yd: 6/8 -> 1/8; pack 238 engaged 6/8 -> 2/8 (realms 1, 8).
- In realms 1 and 8 the tank left the 205 pull spot one second after the throw and walked round the forge ring
  (FM died at 371.9,6.1 / 377.6,3.7 instead of 383,-38); pack 214 and 238 joined; nobody died this time.

## F5 - the pull does not end on the tick the throw lands (shared layer, PullTriggers / PullStrategy)

Probes (realm 8, 09:45): every path from the FM 205 spawn (385.8,-16.2) is incomplete (0x04, 3 points): the spawn is
a navmesh island; the FM walks down on the core's straight-line fallback. From the group spot only (364,-43) on the
ring is complete; the east ring (370-384) is a separate island. So no pull spot gives the FM a complete path.
Chain: 238/214 joined <- tank walked round the ring (b2 r1 202-212 s, r8 233-240 s) <- `reach melee` toward the FM
coming down the island at 15 yd (path goes round) <- PullMultiplier no longer blocking: `T:pull end` on the tick
after `A:pull action - OK` (r1 line 77039, r8 86693; good lanes r4/b1 r5 keep "Multiplier pull made action ...
useless" for 5 s and the tank waits) <- PullEndTrigger fires at the instant of aggro: the mob is in combat but has
not picked a victim (GetVictim() == nullptr counts as "fighting someone else") or has not taken its first step
("not moving, I am at the pull position -> it is not coming", meant for casters that fight from their spot).
Human / bot / gap: a tank that throws at a melee mob waits for it to come / the bot ends the pull on the next tick
and runs to meet it / the end rules do not give the mob time to react.
Change: "fighting someone else" needs a non-null victim; the not-moving rule is skipped for 1.5 s after the throw
(throw time set in PullAction::Execute, cleared in OnPullEnded).
Counts: `python3 tools/pullend.py <dirs>` pulls ended within 1 tick of the throw: b1+b2 83/225 -> near 0 (the rest
are mobs already in melee). `tools/fm205.py`-style: tank leaves the 205 spot before the FM arrives 2/8 -> 0;
`tools/side238.py` 2/8 -> 0.
Risk: shared layer, all dungeons; reviewed by an independent read-only agent before compiling (below).

## F6 - the 205 fight and the walk on start on the main floor (route)

b2 realm 7: 206 died early (147 s), so after 205 the leader went for 214 (`approach item=11 ... to=target`) from
(384,-41), where it had stepped to melee the FM. Probes (realm 8, 10:05): (384,-41) and (381,-42) sit on the slope the
navmesh snaps to the east island; paths from there are incomplete (to 323,-6: 0x04, 80 yd, via the island and the
north ring past pack 238); from (382,-44), (380,-44), (378,-46), (378,-48), (376,-47) they are complete.
Chain: shaman alone at 214 <- tank walked over the island north <- leader started from the slope spot <- the FM
stops at melee range north of the tank, on the slope, and the tank steps up to it <- the tank throws from (382,-44)
and stays there (the paladin's 29.5 yd centre range keeps the throw spot within 2 yd of the slope).
Change: pack 205 `fight=378.0,-48.0,22.75` (the tank backs 5.7 yd onto the main floor after the throw; the FM comes
fully down; LOS true; complete paths to 326,-24 (57.8) and 323,-6 (71.1) and from the group spot (24.7)); pack 214
`pull=28 from=323.0,-6.0,22.75` (route node 194; LOS true 26.8 yd; complete paths from 382,-44 (74.2) and from 214
(27.2); 222 is 27 yd off and next on the route). Pack 186 (16 yd from the fight spot) was dead before the 205 pull in
16/16 b1+b2 runs.
Count: `python3 tools/island.py <dirs>` runs with the tank on the east island within 90 s of the 205 engage:
b1+b2 13/16 -> 0. `tools/firsthit.py forge2` 1/8 -> 0. `tools/side238.py` 2/8 -> 0.
island.py is moved by F5 and F6 both, so it is not the per-change count. F6 own count: `python3 tools/tank205.py <dirs>`
runs with the tank off the main floor (y >= -43) at the 205 kill (only fight= moves where the tank stands). F5 own
count: pullend.py. Different counts, so they share b3.

## F5 review (independent read-only agent, 2026-12-13 09:58) and what was done

Evidence check: during the missile flight the mob is not in combat (core Spell.cpp:8778 suppresses the reference at
launch; Spell.cpp:2724 puts it in combat at the hit), so between the hit and the creature's next update only the
null-victim rule or the not-moving rule can end the pull; the 15 s cap counts from RequestPull (can include the
reach-pull walk). The 83 early ends cannot be split by rule from the old logs.
1. should-fix: the non-null-victim requirement was permanent; a passive / between-victims mob would hold the pull to
   the 15 s cap (every action but follow/facing zeroed), e.g. a melee puller without "pull back". DONE: the no-victim
   exemption holds only inside the grace (`victim != bot && (victim || !IsJustEngaged())`).
2. should-fix: grace counted from the cast; Avenger's Shield is a missile, its flight eats the 1.5 s. DONE: grace
   counted from the first tick PullEndTrigger sees the target in combat (`NoteEngaged`, cleared on a new request and
   on pull end); the cast-time stamp is gone.
3. note: a mob that cannot path does not move within 1.5 s; not-coming fires after the grace and the tank walks out.
   Covered for 205 by F6 (`fight=` puts the tank on the main floor, where the FM's straight-line fallback lands).
4. note: casters that fight from their spot hold the tank up to 1.5 s longer - accepted.
5. note: the cap can end a pull right after the throw if reach-pull took ~14 s - the new reason log shows it (`cap`).
6. note: no record of which rule ended the pull. DONE: `pull end bot= target= reason=<gone|other-victim|no-victim|cap|
   not-coming|reached> engaged_ms= dist=` in Playerbots.log.
Counts for F5 in b3: `pullend.py` early ends 83/225 -> down; `grep -a "pull end bot=Mgbgxhanfive" realm*/Playerbots.txt.gz`
reasons not-coming/no-victim with engaged_ms < 1500 = 0 by construction (check it is 0: proves the grace works).

## b3 result (ws-uk-1213b, F1-F6, 09:58-10:25)
8/8 kills, 1 death (realm 4 mage, pack 435), 0 aborts. Streak restarts at b3 (new binary): 7 clean of 8.
- F5: pulls ended within 1 tick of the throw 83/225 -> 0/127 (`tools/pullend.py`). Pull end reasons in b3:
  reached 53, other-victim 86, gone 31, not-coming 31, cap 11; none of no-victim / not-coming inside the grace.
- F6: tank off the main floor at the 205 kill 16/16 -> 4/8 (`tools/tank205.py`; 2 of the 4 are at y -42.6, 0.4 yd past
  the line, in melee by the fight spot); tank on the east island 13/16 -> 2/8 (`tools/island.py`); pack 238 engaged
  2/8 -> 0/8; forge-room deaths 0.
- Death: pack 435 (drake + 2 handlers). Tank threw at handler 162 at 398 s and backed 20 yd to its pull spot; the
  handler stopped 16 yd short (344.2,178.6) from 405 s; the tank stood in the pull 402-411 s, every action zeroed
  ("party member melee aggro" fired 21 times), while drake 87 of the same pack hit the shaman and killed the mage
  (418 s). Pull ended at the 15 s cap. Not caused by F5's grace (the hold was 13 s), but F5 lengthened the hold of the
  83 early ends, and with it this exposure: `tools/lockhit.py` (non-tank damage from mobs in seconds the tank is held
  in a pull) 51.7k/run (b1+b2) -> 66.5k/run (b3).

## F7 (shared layer): any mob on a party member ends the pull
Human: waiting at the corner, the tank goes for any pack member that turns on a healer or caster. Bot: only the pull
target's victim is checked; another mob on a party member leaves the tank idle until the pull target arrives or the cap.
Fix: PullEndTrigger ends the pull (reason member-hit) when an alive group member other than the puller, within 50 yd,
has attackers. Count (F7's own): `python3 tools/lockhit.py b4/realm[1-8] | tail -1` per-run damage 66.5k (b3) ->
down; `grep -a "reason=member-hit"` count > 0. Review: pending.

### F7 review (independent agent) and decision: F7 withdrawn, replaced by F8
- S1 should-fix: HasPullStarted is true from RequestPull, before the throw; member-hit would cancel the pull before it
  is thrown, the leader re-requests it, and after MAX_PULL_ATTEMPTS=20 the pack is skipped (passes with
  OnlyPassAttackers, MemberHeldNotFighting, wave-wait timeouts, the chat "pull" command).
- S2 should-fix: "any attacker" is too wide: a stuck mob on a member ends every pull at the throw spot, raid members
  fighting another tank's pack, charmed members, duels; CC'd mobs stay in getAttackers (stun/fear/confuse do not
  AttackStop).
- N1 (pre-existing, likely the direct cause): the "at the pull position" checks use GetRange("follow") = 0 while
  GetDistance subtracts the bot's size; ReturnToPullPosition only walks back beyond FollowDistance 1.5. A tank 1.5-3
  yd (exact) from the spot neither walks back nor counts as there and waits out the 15 s cap. VERIFIED on b3 realm 4:
  the tank stood at (345.9,162.4), node 383 (346.2,159.5,31.3) is 2.96 yd exact away.
Decision: root cause first. F7 removed from the code (kept as a candidate if lockhit stays high), F8 below.

## F8 (shared layer): the pull position reach equals ReturnToPullPosition's
Both arrival checks in PullEndTrigger use max(GetRange("follow"), FollowDistance). Counts (F8's own):
`gzcat b4/realm*/Playerbots.txt.gz | grep -a -c "pull end bot=Mgbgxhanfive.*reason=cap"` 11/127 (b3) -> ~0; lockhit per run 66.5k (b3) -> down.
Review: pending.
F8 review (independent agent): dead band confirmed from code (Object.cpp:1314 GetDistance minus size; PlayerbotAI.cpp
GetRange("follow") = 0; PullTriggers.cpp:128 / PullActions.cpp:299 walk back only beyond FollowDistance). Nothing
else reads the pull position; bots without "pull back" return "reached" before the position checks; ranged pullers
never get "pull back" from AiFactory; chat "pull" from the spot is unchanged. Notes, not changed: (1) "reached" on a
mob's opening cast has no grace (pre-existing, now within 3 yd instead of 1.5); (2) the distance is 3D, so a pull
node more than ~3 yd above/below the floor still leaves the band (node 383 is 0.5 yd above the floor here).

## b4 result (ws-uk-1213c, F1-F6 + F5 + F8, 10:38-11:07)
8/8 kills, 3 deaths (realms 4, 5, 6), 0 aborts.
- F5 holds: early ends 0/145. F6: off main floor 2/8, island 1/8, 238 0/8, forge-room deaths 0.
- F8 barely moved its counts: cap 11 -> 9; lockhit 66.5k -> 64.2k per run. 9 caps: 4 with the target in melee
  (dist 0.1-1.7: Metalworker x3), so the dead band was not the main cause; the tank is in melee with the pull target,
  more than FollowDistance from the pull position, never gets there, and the pull holds every other action to the
  cap. Next: why the walk back does not reach the spot (pull position z / MoveTo stop / ReturnToPull not firing).
- Deaths (none in the forge room, none tied to F5/F8 by mechanism):
  - realm 6 rogue, 78 s, pack 114: tank requested the pull from the corridor; the rogue did "dps assist", stealthed
    and struck Metalworker #16 itself (67.1 s) before the throw; one 16,492 melee hit at 78.4 s. Non-tank first
    strikes are common and unchanged across batches (`tools/firststrike.py`: rogue 60/76/61/73 in b1-b4).
  - realm 5 priest, Ingvar 1512 s: Woe Strike splash 7.4k + Dreadful Roar 7.9k + Dark Smash 4.3k at 25 yd gap; 2nd
    Woe Strike death (baseline had 1). The mage decursing the tank is the lever; not yet traced.
  - realm 4 shaman, 558 s, pack with Strategist 145 / Ironhelm 158 / Runecasters 153, 154: engaged while the leader
    was on "dungeon run advance"; the shaman stood 3-6 yd from the pack (Rune of Flame splash 9.8k) and took melee
    from the strategist and ironhelm. Not yet traced.

## b5 = diagnostic batch (ws-uk-1213d = 1213c + DIAG pullback-move in MovementAction::MoveTo)
Live result from the first pulls (all 8 realms): every failed "return to pull position" MoveTo is
previous_move_pending; the blocking move is either the tank's own earlier walk back (normal, it is on its way) or
`issuer=reach pull` (the bug): walking back from pack 114's throw spot (240,-64) to its pull position, node 53
(199.1,-62.3), 41 yd behind, the tank leaves pull range of the mob; "pull action" (default action 105) then runs its
prerequisite "reach pull", a 5 s MoveTo back toward the mob, which blocks the walk back (same priority). The tank goes
back and forth until the 15 s cap, every other action zeroed. Pre-F5 the 83 pulls that ended at the throw never met
this, so F5 exposed it; F8's dead band was a smaller part.

## F9 (shared layer): no "reach pull" once the pull target is in combat
PullAction::getPrerequisites returns none for a target in combat (Execute refuses it anyway).
Counts (F9's own): `cat b6/realm*/... | grep -a "pullback-move" | grep -c "issuer=reach pull"` -> 0 (diag kept for b6);
cap ends `gzcat b6/realm*/Playerbots.txt.gz | grep -a -c "pull end bot=Mgbgxhanfive.*reason=cap"` 9 (b4) -> ~0;
lockhit per run 64.2k (b4) -> down. Review: pending.

## F10 (dungeon layer, UK): healers hold heals on a Woe Strike target above 35%
IngvarThePlundererMultiplier zeroes CastHealingSpellAction whose target has 42730/59735 and > 35% HP. Count (F10 own):
`python3 tools/woe.py b6/realm[1-8]` backlash per run (b1-b4 above) -> down; no tank death at Ingvar.
woe backlash per run mean 13445 max 28445 runs 32
F9 review (independent agent): no breaking case. Execute already refuses in-combat targets (PullActions.cpp:194), so only walking changes. Chat pull / rti / my target end as other-victim before pull action; MagePullMultiplier only lets reach pull through; ranged pullers never use it; NPC-fighting targets are Attack()ed by dungeon-run; patrols unaffected (guard off before the throw); nothing relied on reach pull for melee. Only other enqueue path of reach pull: none (grep). isUseful guard redundant, not added.

## b5 result (ws-uk-1213d = c + DIAG, 11:13-11:43): 8/8 kills, 2 deaths (both priest), 0 aborts
F9 baselines from b5: pullback-move rejected with issuer=reach pull 658; cap ends 5; lockhit 69.2k/run; woe
backlash 16.4k/run (max 31.9k).
- realm 3 priest, Ingvar 1543 s: Dark Smash (59709) 33,330 at 9.7 yd straight in front of the boss (boss o=3.63
  facing the tank, priest behind the tank on that line). "ingvar dark smash non tank" fired; "ingvar evade dark
  smash" and "ingvar keep range" both FAILED (MoveTo reject reason unknown: the diag only covers pull-back). Big Dark
  Smash on a non-tank: 1 in 40 runs; evade FAILED 20x in b5, 1x each in b2-b4.
- realm 4 priest, 1383 s, Bonecrusher pack at the top of the stairs (229,-1,178.5): the tank engaged at the top while
  the priest, still out of combat, followed it up the stairs to 2.4 yd: Knockdown Spin 9.8k + Rune of Flame 10.1k.
Both left for now (single cases); watch in b6.

## F11 (dungeon layer, UK): ranged Dark Smash / clearance step turns its bearing when a wall clips it
MoveBehind (keepsRange) tries the bearing, then +-30/60/90/120 deg, first point beyond 10.5 yd after collision.
Count (F11 own): get-behind moved=false with boss_dest_dist<10 (ranged reasons): b1 96, b2 96, b3 4, b4 45, b5 152 -> ~0;
Dark Smash > 15k on a non-tank: 1 in 40 runs.

## b6 result (ws-uk-1213e: F1-F6, F5, F8, F9, F10 + DIAG, 11:45-12:13): 8/8 kills, 0 deaths, 0 aborts
- F9: pullback-move issuer=reach pull 658 (b5) -> 0; cap ends 5 -> 1; lockhit 69.2k -> 38.3k per run; early ends 0/122.
  Pull end reasons: reached 64, other-victim 60, not-coming 61, gone 19, cap 1.
- F10: woe backlash per run 16.4k -> 11.2k; most of what is left is on the tank itself (paladin self-heal procs,
  not a decision a healer makes); priest share max 14.7k in one run.
## b7: ws-uk-1213f = e + F11 (UK Dark Smash / clearance bearing turn). Streak restarts at b7 (new binary).

## b7 result (ws-uk-1213f = e + F11, 12:16-12:45): 8/8 kills, 1 death (realm 2 rogue), 0 aborts
- F11: ranged get-behind refused with destination < 10 yd 152 (b5) -> 0; no Dark Smash > 15k on a non-tank.
- F9 holds (cap 5, lockhit 44.2k/run; issuer=reach pull 29 are pre-throw walks, target not yet in combat).
- Death: realm 2 rogue 1053 s, pack 1084/1092 (Runecasters 149/150, Ironhelm 157, Strategist 142). The tank marked
  Runecaster 150 "cross" for the rogue (trash cc mark, dist 22.6); the rogue stealthed (1045.3 s) and walked 20 yd
  to it; Runecaster 150 hit it at 1050.3 s before any Sap; the pack joined; dead in 3 s at 24-30 yd from the tank.
  Third sap walk-in death (packs 435, 897 before; F3 put cc=0 on five packs). AK also set cc=0 for stealth saps.
  Same symptom across packs and dungeons -> the cause is upstream, in how the rogue approaches its CC target
  (detected before Sap range), not in the route. Next: trace the rogue's approach (path, facing, distance at
  detection, stealth detection range for level 82 elites) before any change.

## F12 (shared layer, user chose plan A 2026-12-13): rogue sap approach like a player
Three lines:
- Player: Sap is melee (Spell.dbc 51724 range index 2 = 5 yd + reach). Approach stealthed from behind, keep out of
  every mob's front; Distract (1725: 30 yd, 10 yd radius, 10 s, no threat, keeps stealth) turns the pack away first.
  Rules from core: CanDetectStealthOf (front half only; behind only inside combat reach), TriggerAlert (alert radius
  = detection x1.08 + 1.5 turns the mob to face the rogue), EffectDistract / DistractMovementGenerator.
- Bot: TrashCcSapAction walks straight to 11 yd (comment thought Sap was 10 yd) and stops - never in melee range:
  b1-b7 109 sap assignments, 5 saps cast. The spot ignores facings; b7 realm 2 walked into the front of Runecaster
  150 at 8.3 yd (68 deg) and died alone. Distract: action class exists, never registered; 0 casts b1-b7.
- Gap: stop distance and facing. First deviation = the approach itself (not the route; cc=0 per pack was the
  surface patch, packs 435/466/897/909/1758).
Change: RtiAction.cpp TrashCcSapAction::Execute: alert radius per out-of-combat hostile within 40 yd of the target
(core formula, live values); sap when behind and in melee range; else move to a spot behind the target (5 angles)
if the spot and the straight line to it stay out of every front alert zone (+2 yd); else Distract 4 yd past the
target; else stage 22 yd short if hidden; else nothing. Binary ws-uk-1213g.
Counts (run per batch; baseline b1-b7):
- sap landed / rogue assignments: `gzcat bN/realm*/events.tsv.gz | awk -F'\t' '$2=="spell" && $3=="1053" && ($5=="51724"||$5=="11297"||$5=="6770"||$5=="2070")' | wc -l` vs `gzcat bN/realm*/Playerbots.txt.gz | grep -a -c "^trash cc mark: .* for Mgbgxhcnfive"`  -> 5/109 baseline
- Distract casts: same awk with $5=="1725" -> 0 baseline
- mobs opening on the rogue with the tank > 12 yd away: `python3 tools/openers.py --far 12 bN/realm[1-8] | grep -c -- "-> 1053"` -> 27-60 per batch (mean 40)
- step mix: `gzcat bN/realm*/Playerbots.txt.gz | grep -a "^trash cc sap: " | awk '{print $4}' | sort | uniq -c`
Risks: straight-line check vs navmesh path; mobs turn back when Distract ends; sapped mob woken by AoE or later
(the trash-cc chain marks it skull once only sapped ones remain - path barely exercised before since saps never
landed).

## b8 result (ws-uk-1213f, 12:47-13:17): 8/8 kills, 2 deaths (realm 7), 0 aborts
- r7 mage 1352 s: stood 7-8 yd from a Bonecrusher/Runecaster pack the tank held: Bolthorn's Rune of Flame 59618
  (Runecaster self-buff 59617, magic, periodic fire 10 yd around the Runecaster) x4 = 14.2k, then Knockdown Spin
  43936 (8 yd) x2 = 9.1k. -> F13.
- r7 rogue 1654.5 s (Ingvar P2): Dark Smash 59709 effect 1 stuns everyone within 200 yd for 2 s (priest stunned
  1648.4-1650.4, "Unit state lost control"); priest stood ~31 yd from the rogue; after the stun it cast Prayer of
  Mending, then Prayer of Healing and "reach party member to heal" (walk) instead of a single-target heal; rogue sat
  at 34 % for 6 s and Dreadful Roar 59734 (60 yd, 7.5k) killed it. Open: why the priest stands > 30 yd at Ingvar
  and why Flash Heal is IMPOSSIBLE at 31 yd (b6 near-deaths 3/5 also at Ingvar). Not changed yet.

## F13 (shared layer): purge / spellsteal any attacker, not only the current target
Three lines:
- Player: a shaman purges (a mage spellsteals) the Rune of Flame off every Runecaster in the pull. Mechanism
  inference: 59617 is a Magic aura (Spell.dbc dispel 1) that pulses 59618 fire in 10 yd every 2 s.
- Bot: PurgeTrigger / SpellstealTrigger are TargetAuraDispelTrigger = current target only. b7+b8: 57 Runecasters
  hit non-tanks with the rune, 34 never purged/stolen, they did 1.07M of the 1.34M rune damage to non-tanks (80 %).
  Rune damage to non-tanks per batch b1-b8: 295k-488k (largest non-tank trash damage source).
- Gap: who the dispel is cast on.
Change: value "attacker to dispel" (EnemyHealerTargetValue.*: current target if it has one, else nearest attacker in
spell range + LOS with HasAuraToDispel); AttackerAuraDispelTrigger (CureTriggers.*); PurgeTrigger, SpellstealTrigger,
CastPurgeAction, CastSpellstealAction use it. Hunter tranquilizing shot / warlock devour magic unchanged.
Counts:
- rune damage to non-tanks per run: `gzcat bN/realm*/events.tsv.gz | awk -F'\t' '$2=="damage" && $5=="59618" && $4>=1052 && $4<=1055 {s+=$7} END {print s}'` -> b1-b8 37k-61k per run
- never-purged Runecasters: `python3 tools/rune.py bN/realm[1-8]` (never_purged / casters) -> b7+b8 34/57
- purge/spellsteal casts per run (cost side): `python3 tools/purge.py bN/realm*` ; shaman/mage mana at 0 count

### F12 review (independent read-only subagent) and handling
1 must (walk under way keeps going when no longer hidden) -> fixed: if moving and the line to the last move
  destination is no longer hidden, StopMoving ("stop" step).
2 must (Distract ends while the rogue stands at the sap spot; neighbours turn back) -> fixed: the sap spot must also
  be hidden from every distracted non-target foe's home facing (DistractMovementGenerator::Finalize).
3 should (Distract point turns far-side members toward us) -> fixed: predict post-Distract facings (foes within
  9.5 yd of the point face it) and cast only if that opens a hidden back spot within the 10 s window.
4 should (foes only around the target) -> fixed: search 40 yd around the target and 30 yd around the rogue.
5 should (stage spot clipped by a wall -> livelock) -> fixed: skip a stage spot moved > 1 yd by the collision check.
6 should (no-hidden-way keeps the cc gate waiting 12 s + up to 25 s) -> not changed: time only, the old code wasted
  the same wait (5 saps in 109); listed as residual.
7 should (detect-stealth aura radius 1000) -> fixed: cap at GetAttackDistance + reach.
8 should (moving foes) -> fixed: a moving foe counts as facing every direction.
9 note (Distract hits everything within 10 yd) -> log line lists the predicted turned foes.
10 note (facing part of the sap gate redundant) -> fixed: sap whenever in melee range.
11 note (cost) -> accepted.

### F13 review and handling
1 must (restoration shaman purges ahead of heals) -> fixed: healers keep current-target-only.
2 should (Spellsteal fires on unstealable buffs, mage mana) -> spellsteal reverted to current target; F13 = purge only.
3 should (current target without range/LOS) -> fixed: same range/immunity/sight test, falls through to the scan.
4/5 should (immunity; HasAuraToDispel vs core) -> fixed: Unit::GetDispellableAuraList with the purge SpellInfo
  (what Spell::CheckCast uses) + IsImmunedToSpell; trigger IsActive = value non-null.
6-10 notes -> recorded; 7 (skull-marked idle pack in "attackers") applies only outside dungeon-run pulls.
Binary ws-uk-1213h = 1213g + F13 (reviewed).

## Cross-dungeon evidence from the AK line (ak session, ws-ak-1213j = F5/F8/F9 verbatim + AK P3), AK b9 8 runs
- Tank pull-end reasons: not-coming (Twilight Darkcaster 16, Deep Crawler 16, Spell Flinger 8, Apostle 5, Cave
  Beast 4), reached (Cave Beast 16, Deep Crawler 5), other-victim (Nadox 8, Forgotten One 6, Initiate 4), cap
  (Slasher 6, Deep Crawler 3). Casters that see the tank at its return spot stay and cast -> not-coming -> tank or
  melee walk in.
- Two new AK failures caused by that behaviour (F5/F9 logic itself judged correct):
  1. 1280 caster at its spawn casts on the tank from 37 yd; IsChaseLeashed anchors on the healer (38.8 > 38.5),
     the healer follows the tank -> mutual wait, 300 s, abort. Pre-existing shared deadlock, newly reachable.
  2. rogue walked with the tank to the pull spot to sap; pull ended not-coming after the tank returned; rogue alone
     in pack 262, died twice (F12 changes this sap walk).
- AK handling: kept F5/F8/F9, dropped P3, route fight=<from> on 245/262/273/1180/1182/1185 (ws-ak-1213k).
- For the cross-dungeon regression: count pull ends "not-coming" on casting mobs, chase-leash mutual waits
  (healer anchor > 38.5 yd), and aborts by dungeon.
- AK (reply): will not apply F12/F13 until AK is stable; final cross-dungeon regression with F5/F8/F9/F12/F13 together. AK cc=0 only on 199/221/245/1897; 262/273/twilight hall get saps (F12 reaches them). AK shaman is elemental (F13 will fire); whether Twilight casters/Apostles carry purgeable buffs is unchecked.

## b9 result (ws-uk-1213g = F12 v2, 13:18-13:48): 8/8 kills, 1 death (realm 6 mage), 0 aborts
F12 counts: sap landed 0 / 10 rogue assignments; Distract 0; steps: no-hidden-way 22, stage 10; mobs opening on the
rogue with the tank > 12 yd away 30 (baseline 27-60, mean 40). The rogue never walked into a front (safety part
works) but never sapped either.
Why (offline replay tools/sapsim3.py of the real positions/facings, alert radius 11.7 + 2): from the 22 yd stage
the Distract point (4 yd past the target) was within range but turned a mob standing beyond it toward us, and the
home-facing condition (review item 2) rejected every sap spot with a neighbour whose home facing covers it.
With stage 19 yd, Distract 4-9 yd past the target and a round-trip time budget instead of the home-facing test,
3 of 5 b9 situations open (r7 150, r8 110, r3 78 at stage 16); r1 150 and r3 9 stay closed (spread packs).
-> F12 v3 (ws-uk-1213i): stage 19 yd; Distract point 4/6/8/9 yd past the target, first that opens a hidden way;
home-facing test replaced by 2 x walk + 1.5 s <= Distract time left (the rogue's follow takes it back out).
- r6 mage 1330.8 s: Proto-Drake pack (item 48 / pack 1729 area, (241,-163)): the mage had been 37 yd behind,
  ran 40 yd after the tank and arrived on the tank (1.3 yd) as the pull started; the drake meleed it, Knock Away and
  Rend finished it.
Proto-drakes are the largest non-tank damage source in UK: 650k-890k per batch (b1-b9), ~100k/run.
b7-b9: Knock Away 49722 (10 yd around the drake) 1.03M non-tank (rogue 507k), Flame Breath 59692 (front cone 15 yd)
806k spread evenly over priest/mage/shaman/rogue (36-46 hits each). Geometry (tools/breath.py, b9): 54/62 breath
hits on a non-tank had the victim within 45 deg of the tank's direction from the drake (group stacked on the tank's
side), 22/62 within 5 yd of the tank, 36/62 with the tank > 8 yd from the drake. Next to investigate.

## F14 (UK dungeon layer): members out of the Enslaved Proto-Drake's breath cone and Knock Away ring
Three lines:
- Player: melee at the drake's flank/rear, ranged and healer at the flank/rear outside 10 yd; the tank keeps the
  drake facing away. Mechanism (utgarde_keep.cpp): Flame Breath at its victim (59692, 15 yd front cone, every
  11-12 s), Knock Away (49722, 10 yd around, knockback, every 7-8.5 s), Rend.
- Bot: the group stands on the tank's side; Knock Away throws the tank 15-44 yd, the drake turns and walks after
  it, the breath cone covers the group (b9: 54/62 breath hits on non-tanks within 45 deg of the tank direction).
  Drakes are the largest non-tank damage source: 650k-890k per batch.
- Gap: member placement relative to the drake's facing. RearFlankAction exists (shared, used by BWL drakes).
Change: UKTriggers/UKActions/UKStrategy: trigger "uk proto-drake front" (non-tank, engaged drake within 40 yd from
"attackers": in its front half within 15 + reach + 2, or not melee and within 10 + reach + 2) -> action
"uk proto-drake rear flank" (RearFlankAction 90-150 deg; ranged at 10 + reach + 2 from the centre), ACTION_MOVE + 5.
Counts (per run, b1-b9 baseline):
- breath on non-tanks: `gzcat bN/realm*/events.tsv.gz | awk -F'\t' '$2=="damage" && $6=="24083" && ($5=="59692"||$5=="50653") && $4>=1052 && $4<=1055 {s+=$7} END {print s/8000 "k"}'` -> 29k-42k
- Knock Away on priest/mage/shaman: same with $5=="49722" && $4!="1053" -> 15k-28k
- trigger rate / oscillation: `gzcat bN/realm*/Playerbots.txt.gz | grep -a -c "uk proto-drake: "`

### F12 v3 review and handling (-> v4)
1 must (false return hands the tick to follow/return-to-stay: ping-pong, Distract window wasted; Distract cooldown
  30 s) -> fixed: Distract skipped while on cooldown; while waiting (melee range without energy, no way yet) the
  rogue holds ("hold" step) - only before the pull (target and group out of combat) and only on a hidden spot.
2 should (turned walkers still count as moving) -> fixed: predicted-turned foes moving = false.
3 should (distracted foes not covered by our budget trusted at their temporary facing) -> fixed: such foes are also
  tested at their home facing unless our own Distract budget covers the walk.
4 should (single stage spot) -> fixed: stage 19/22/25 yd x 0/+-0.5 rad.
5 note (walk back after sap not checked) -> accepted; 6 note (LOS first) -> done; 7 (Sap aggro) -> Spell.dbc 51724
  and 1725 both carry SPELL_ATTR3_NO_INITIAL_AGGRO and SPELL_ATTR1_NO_THREAT: sap does not put the rogue in combat.
Binary ws-uk-1213i = F1-F11 + F12 v4 + F13 + F14 (+ DIAG pullback-move). b10.
Extra F12 count: `... grep -a "^trash cc sap: " | awk '{print $4}' | sort | uniq -c` now also shows hold.

## b10 result (ws-uk-1213i = F12 v4 + F13 + F14, 14:01-14:30): 8/8 kills, 0 deaths, 0 aborts (streak 8 on 1213i)
- F12: sap landed 5 / 17 rogue assignments (b1-b7 5/109, b9 0/10); Distract 6; steps approach 19, distract 6,
  hold 33, sap 5, stage 9, no-hidden-way 1; mobs opening on the rogue with the tank > 12 yd away 42 (27-60).
- F13: rune damage to non-tanks 28.9k/run (b1-b8 37k-61k). tools/rune.py counts the mage's stolen rune (src 1054,
  hitting enemies) as casters; real never-purged Runecasters 6 of 15 (b7+b8 34/57): 148 x3, 61 x3, shaman 8-34 yd
  away (tools/rune2.py). Purge casts 34 (shaman), spellsteal 15 (mage, current target only, unchanged).
- F14: Flame Breath on non-tanks 9k/run (29k-42k), Knock Away on priest/mage/shaman 13k/run (15k-28k).
  "uk proto-drake:" executes 3581 (priest 1204, rogue 542, mage 980, shaman 855) - RearFlankAction picks a random
  angle each execute; watch heal uptime in drake fights.

## b11 result (ws-uk-1213i, 14:32-15:09): 7/8 kills, 0 member deaths in kills; realm 8 aborted (no progress 300 s at 1746)
- realm 8: drake 1729 fight on the ledge (drake at 248,-147, z 190). Knock Away hit the shaman (1509 s), the F14
  rear-flank point (RearFlankAction: random angle, no ground check) lay past the ledge edge (238.95,-134.12):
  shaman walked 1510-1515 s, fell 1516-1549 s to z 11, then died twice down there (1921/1928 s); group held at 1746.
- F12: sap 3/19, Distract 7, steps approach 15 distract 7 hold 23 no-hidden-way 7 sap 3 stage 16; openers on rogue 35.
- F13: rune on non-tanks 33.7k/run; never-purged Runecasters 5.
- F14: breath on non-tanks 16k/run (b1-b9 29k-42k), Knock Away on ranged 14k/run (15k-28k).
F14b (UK layer, same action): candidates 90-150 deg (15 deg steps) both sides at the same radius; each needs ground
within 4 yd of the bot's z at the point and every 2 yd along the walk, plus CheckCollisionAndGetValidCoords not
moving it > 1 yd; nearest wins; none -> no move. Count: member falls in drake fights
`gzcat bN/realm*/events.tsv.gz | grep -a -c fall_detect` (by run) and `grep -a "found=0"` share.
DIAG pullback-move removed (reverse of diag-pullback.diff). Binary ws-uk-1213j (fab053a5...) = candidate final. b12.

## b12 result (ws-uk-1213j = final candidate, 15:13-15:47): 8/8 kills, 0 deaths, 0 aborts (streak 8 on 1213j)
- F14b: breath on non-tanks 14k/run, Knock Away on ranged 4k/run; no member fall to a lower floor.
- F12: sap 5/19, openers on rogue 34. F13: rune on non-tanks 48.9k/run (b10 28.9k, b11 33.7k; spread is wide).
- Lows: realm 6 shaman 11% (482 s), mage 16% (1523 s). b13 on the same binary started 15:49.

### b12 lows (realm 6), both survived: the tank leaves the mob that is on it to pick up an add hitting a non-tank
- 482 s shaman 11%: drake 87 pulled by the tank (462 s). Proto-Drake Handler 163 (24082) joined at 465 s on the rogue
  and mage; tank "tank assist" -> 163 (465-469), back to 87 (470-472), 163 again (473-476). Drake 87 fell to the mage
  (469-472) then the shaman (477-480: melee + Flame Breath, 17.2k -> 1.9k), back on the tank at 481 s.
- 1523 s mage 16%: Skarvald 58 on the tank; Dalronn's skeleton 359 (28878) hit the shaman/priest (1517-1519 s);
  tank "reach melee" to 359 (1518-1519 s, about 8 yd off Skarvald); Skarvald turned to the mage (1519-1525 s:
  5.9k + 2.5k melee, charge 43651), mage 16.5k -> 2.7k.
Player: hold the big hitter in melee and pick the add up from range (Hand of Reckoning / Avenger's Shield /
Righteous Defense on the non-tank), or let the add come. Bot: walks to the add. Gap: tank target choice between two
mobs - shared layer, not a death in b10-b12 (24 runs). Left as a remaining item, not changed during the closure batch.

## b13 result (ws-uk-1213j, 15:49-16:23): 8/8 kills, 0 deaths, 0 aborts. Closure: b12+b13 16/16 clean on 1213j.
- F12 sap 2/16, openers on rogue 46; F13 rune 31.6k/run; F14b breath 12k knock 8k.
- Lows: realm 3 rogue 17% (1060 s), realm 4 rogue 2% (1354 s, drake 1729 first victim; 6/31 runs b10-b13 non-tank).
