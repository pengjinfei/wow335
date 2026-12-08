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
