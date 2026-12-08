# ToC full run, smoke batch toc-1208a

- Why: the Trial of the Champion has only isolated boss scenarios (Sept, pre upstream refactor 963d6948c/8c81db4af).
  The full run needs a route: entrance, then the herald's three gossip stages.
- Change: route 650 (new), scenario heroic-toc5-run-h5g (new), playerbots DungeonRunAdvanceAction checks the gossip
  option's DB conditions before clicking (menu 10614 option 3 needs aura Ride Vehicle).
- Measure: does each stage start (progress 0 -> 6 -> 8 -> 9), time per stage, wipes per stage, stalls.
- Risks: the leader may never mount (dungeon run advance vs toc lance/mount priority); joust phase was 2/5 in isolation;
  the gossip until= holds the leader by the herald during the mounted fight.
- Realms 1-4, one attempt each.
