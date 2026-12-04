# P1：Krystallus 前清 pack 504（2026-11-15 22:28–23:08）

改动：route pack 504 `side=1` → `side=0`（未编译，二进制 ws-hos-summongate-1115 = M1）。

| realm | run | 结果 | 说明 |
|---|---|---|---|
| 1 | 2529 | wipe 1866 s | Tribunal 后段，护卫 27983 逐个打死 |
| 2 | 2507 | kill 2398 s | |
| 3 | 2521 | aborted 2231 s | route stalled at 2121：法师死后无法复活（全队被 Kaddrak 挂在战斗中） |
| 4 | 2523 | aborted 2208 s | 同上；复活后法师 `drink - IMPOSSIBLE`，只能慢慢回蓝 |
| 5 | 2485 | kill 2382 s | |

## Krystallus（本批目标）
- 5/5 **0 死亡**，Controller 126732 没有一次进入 Krystallus 战（之前 46/46 场都会进来）。
- Shatter 的队友伤害合计 10 万（前 46 场每场 0.7–13 万）。
- 清 pack 504 本身：Domination 命中 3 次，死 1 人（realm3 萨满被被控的盗贼打死，之后复活）。耗时 34–86 秒。

## 新暴露的问题：Tribunal 结束后卡住（realm3/4）
- 护卫波都刷满了（48 次 tribunal_add_spawn，与击杀场相同），Tribunal 实际已打过。
- `combat_holder:reason=stalled entry=30898 name=Kaddrak`：头像在空中 (928,331,219.7)、离坦克 63–65 码、无视线，一直把队伍挂在战斗中。
  头像由 Brann 以 TEMPSUMMON_TIMED_DESPAWN 580000 召唤，`EndTribunalFight` 只 `summons.DespawnAll()`，不移除头像（`brann_bronzebeard.cpp`）。
- 结果：牧师 `resurrection - IMPOSSIBLE`（还在战斗中），route 一直显示 `waiting: <mage> dead`。坦克从 Tribunal 开始就没动，`kRouteStallMs=480000` 先到，于是中止。
- 击杀场（realm2/5）因为没人死，`leave the Tribunal` 直接走掉，所以没碰到这个问题。
- realm4 法师复活后 `drink - IMPOSSIBLE`（原因未查），回蓝约 1k/20 s。

整本 2/5，但 Krystallus 0 团灭，Tribunal 实际通过 4/5。

## 法师 `drink - IMPOSSIBLE`（2026-11-16 补查）
- 不是战斗中：法师背包里的 Honeymint Tea（33445，喝水法术 43183）用完了。raidtest 每样补给最多一组 20 个（`RosterBuilder.cpp`，`std::min<uint32>(20, maxStack)`），playerbots 法师没有任何触发会施放 "conjure water"（只有 "no mana gem"）。
- P1 realm4 法师在 1026 s 就喝完 20 杯（之后 1100+ 秒没有水）；643–697 s 之间开喝 10 次、间隔 1.5–6 s：边走边喝，跟随移动让它站起来，茶已扣掉。
- 11-15 全部批次：法师共开喝 677 次，其中 146/623（23%）在 8 秒内又重新开喝（被打断浪费）；55 场里 5 场喝满 20 杯（F1 r2 1509 s、P1 r4 1026 s、G1 r5、F1 r3、N1 r5）。
