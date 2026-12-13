# Regression ws-uk-1213j: findings

Binary ws-uk-1213j (sha fab053a5…), the final UK binary: shared pull layer F5/F8/F9, shared F12 (rogue Sap approach with
Distract), shared F13 (shaman Purge of attacker buffs), UK layer F10/F11/F14b, UK route F1-F4/F6. Uncommitted;
playerbots diff sha 44941cdc…. Plan and metrics: [PLAN.md](PLAN.md).

## Result: 15/16 kills, 1 abort (environment), 4 deaths

| Round | Realm: dungeon, result, deaths |
|---|---|
| q1 | 1 VH kill **1** · 2 GD kill 0 · 3 AK kill 0 · 4 AN kill 0 · 5 FoS kill 0 · 6 Nexus kill 0 · 7 HoS kill 0 · 8 HoL kill **1** |
| q2 | 1 UP kill 0 · 2 DTK kill 0 · 3 CoS kill 0 · 4 ToC kill 0 · 5 PoS kill 0 · 6 HoR **aborted** · 7 AK kill **1** · 8 HoL kill **1** |

Previous regression (ws-gd-1212f, [regress-gd-2026-12-12b](../regress-gd-2026-12-12b/FINDINGS.md)): 15/16, 1 abort, 3 deaths.

## HoR abort: access quest missing on realm 6 (environment)

- Server.log: `TeleportToRaid: rejected Uffbgianfive to map 668: enter_reason=11` (CANNOT_ENTER_UNSPECIFIED_REASON),
  then `teleport stage timeout`, 0 ms into the run.
- `dungeon_access_requirements` for map 668 needs quest 24710 (Alliance) / 24712 (Horde) rewarded. The realm 6
  `heroic-hor-run-h219` leader has neither (acore_characters6). No earlier home-mbp regression ran HoR.
- Not the binary. HoR is not covered by this regression. Granting the quest writes to the character DB and needs the
  user's OK.

## Deaths: none on a code path these changes touch

Each traced with `wipe_trace.py --at` and looked at in the replay page at the death second.

- **q1 VH, disc priest, 532.2 s:** a portal opened next to the group; its Azure Invader, Binder and Mage Slayer spawned
  at 531.7 s and all three hit the priest 0.5 s later (15.1k TARGETED melee on 13.1k HP; earlier 4k Arcane Volley
  splash). No pull, rogue or shaman action involved. Random portal placement; VH had 0 deaths in the last
  regression; left as a VH item, not chased.
- **q1 HoL, fire mage, 382.4 s:** pack Hardened Steel Reaver 90 + Berserker 95. The pull ended `other-victim` 3.1 s
  after engage (past F5's 1.5 s grace, so F5 did not decide it). The tank held the Reaver; the DPS burst the Berserker
  (65k → 11k in 4 s) and the mage's threat on it (22.3k) passed the tank's (11.9k); 16.9k melee in one second. The mage
  stood 2-3 yd from the tank. Tank threat on the second mob of a pack - the same gap as UK leftover 2 (tank target
  choice), pre-existing.
- **q2 AK, disc priest, 1034.7 s:** Taldaram's Embrace of the Vampyr, 7 × 2.4k DOT, 24 yd from the group; the group did
  not do the 40k damage that breaks it. Known AK boss mechanic (memory taldaram-flame-sphere-cast-pos).
- **q2 HoL, rogue, 2313.5 s:** Ionar's sparks (Arcing Burn, 26.5k SPLASH over 5 s) while the whole group stacked on
  Ionar. Known HoL boss leftover; HoL has never met closure.

## Change counts across the 15 runs

- Pull end reasons (new log): reached 75, other-victim 49, not-coming 45, gone 13, cap 10. The one death
  inside a pull (HoL q1) ended `other-victim` 3.1 s after engage, after the grace.
- F12: Sap 2 casts (Nexus, DTK), Distract 2 (DTK, AK). Saps are rare outside UK because only packs with a sap
  assignment use it.
- F13: Purge cast in 12 of 15 runs, 0-43 per run (Nexus 43, HoS 19). None of the four deaths involved the shaman.

## Not checked

- Run times against the previous regression: its round logs are not in the evidence dir, so no per-dungeon duration
  comparison was made.
- One run per dungeon (two for AK, HoL): a change that adds a rare death would not show here.
