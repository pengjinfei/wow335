# R1：法师造水 + 头像脱战改到结束后 17 s（2026-11-16 00:50–01:27，电池供电但未睡眠）

| realm | run | 结果 |
|---|---|---|
| 1 | 2531 | kill 2182 s |
| 2 | 2509 | kill 2186 s |
| 3 | 2523 | wipe 1226 s（Krystallus：法师 +48 s 死于 Shatter，盗贼 +116、坦克 +138、萨满 +157 死于 Krystallus，牧师 +292 最后死） |
| 4 | 2525 | kill 2114 s |
| 5 | 2487 | kill 2182 s |

整本 **4/5**，Tribunal 4/4。

## 头像脱战
- 4 场 Tribunal 都在开打后 **265 s** 全队脱战，也就是结束后 17 s 的那一步（Q1 里是 307 / 326 / 528 s）。
- 最后一条 Kaddrak 挂战斗记录出现在开打后 161–240 s，那时还在打。**修法生效，没有再出现在途射线挂住的情况。**

## 法师造水
- 5/5 场在开局 11–15 s 施放 conjure water（实际选到的法术是 27090）各 1 次，成功。
- 这批喝茶 7–17 杯，都没喝完，所以造出来的水还没被喝过（drink 按背包顺序先用茶）。**"喝完茶后改喝造出来的水"这一步没有被验证到。**
- drink IMPOSSIBLE：每场 5–56 次；P1 每场是 16–314 次。

## 其他
- realm3/4 的 Krystallus 战，pack 504 的小怪 Shardling 126778 开打后 3–5 s 被拉进来（非精英）。说明清 pack 504 时它没被杀，原因未查。

## realm3 (run 2523) wipe: priest in the non-combat engine (2026-11-16)

Scripts: `kwipe.py` (5 s timeline), `kcmp.py` (per-realm compare), `kengpos.py` (engine vs. position).

- Tank pinned at (1017,783,z208) from +20 s; HP 87% → 46% (+35 s) → 19% (+70 s) → 2% (+110 s), died +138 s.
  Incoming damage was only 0.6–7.5k per 5 s. The priest was at 100% HP and ~95% mana the whole time.
- Priest heals on the tank: 7.5k at 0–10 s, 7.3k at 10–20 s, **zero from +20 s to the tank's death**. All later heals
  went to the priest itself and the shaman. The shaman never healed the tank.
- The priest stayed at 32–46 yd from the tank and 10–13 yd lower (z 193–199 vs 208).
- From +23.4 s to +122 s the priest's AI ran the **non-combat engine** (heal_strategies: nc/loot/follow/mount) while its
  resource row still said in_combat=true. Actions: shatter spread, follow FAILED, loot, check mount, renew on party
  USELESS. No combat heals exist in that engine.
- Cause in code: `PlayerbotAI::UpdateAIInternal` engine-sync moves an in-combat bot to the combat engine only when
  "attackers" is non-empty, and `AttackersValue::RemoveNonThreating` drops every unit not in the bot's LOS
  (`IsValidTarget` → `IsWithinLOSInMap`). A healer that cannot see Krystallus therefore stays in the non-combat engine.
- Position vs. engine, all 5 realms, Krystallus window, ticks while the tank lived (non-combat share):
  dz<5: 7–26%; dz 5–10: 7–24%; **dz≥10 yd below the tank: 39–61%**. The kill runs had the same pattern, only shorter:
  priest non-combat ticks 13/124, 18/81, 31/101, 37/96, vs 86/139 in realm3.
- Not proven yet: LOS itself is inferred from height, not probed. Confirm with `.raidtest los` from the priest's
  (987,807,195) to the tank's spot.

### LOS probe (2026-11-16, realm 1 started only for `.raidtest los`, binary ws-hos-water-1116)

Script `klos.py`: static LOS from the priest's recorded position to the tank's at every priest decision tick in the
Krystallus window while the tank lived (523 ticks, 289 unique pairs, all probed). Positions are bot positions, so z is
ground (the realm3 spot reported vmap_floor_from=194.92 for z 195.0).

| static LOS priest→tank | combat engine | non-combat engine | non-combat share |
|---|---:|---:|---:|
| true  | 250 | 35  | 12% |
| false | 110 | 128 | 53% |

- realm3: los=false at (987,807,195)→(1016.9,783.0,208.3); every priest tick from +20 s to +138 s was los=false.
- Confirms the chain: priest below the ledge → cannot see Krystallus or the tank → "attackers" empty → engine-sync never
  returns it to the combat engine, and even in the combat engine it cannot cast on a tank it cannot see.
- Probe limits: tank position stands in for Krystallus (melee range); static vmap only (no gameobjects).

### How the priest got below the ledge (realm3, `kpmove.py`, krystallus-spread log lines)

- 0–16 s: spread steps kept the priest on the upper ground, z 197–201, 25–40 yd from the tank.
- app_ms 939573 (~+16.4 s): spread from (990.0,793.3,z200.7), dest (985.7,790.8). Next spread line at app_ms 941484 has
  pos (982.8,805.4,z194.7) and **slammed=true**. That is 15 yd in 2 s and a 6 yd drop. The spread step allows at most a
  1 yd drop and a 5 yd step, so the move was Ground Slam's knockback, not the spread itself.
- From there the priest never got back. Spread candidates allow only +2 yd climb (`SPREAD_MAX_CLIMB`), their score is
  distance from other members only (no LOS or heal-range term), and spread keeps firing whenever anyone is within 20 yd.
  After the slam it oscillated between (988.7,798.5,z198.6) and (986.5,799.9,z197.8)/(987.7,803.2,z197.3), always
  los=false to the tank, with ground_rejected 13–14 of the candidates.
- Meanwhile Krystallus was dragged from (998.9,766.4,z206.2) to (1008.0,774.7,z207.2), and the tank stood at
  (1017,783,z208) (the same spot in realms 1/3/4/5). That moved him further up and away from the healer.
- Nothing returns a healer to LOS: "shatter spread" runs in both engines (wotlk-hos is in both), but the non-combat
  engine has no approach-to-heal action and the engine never switches because "attackers" is LOS-filtered.
