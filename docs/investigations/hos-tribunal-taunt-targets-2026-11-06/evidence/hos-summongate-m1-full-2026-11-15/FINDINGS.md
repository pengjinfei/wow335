# M1 Krystallus 100 码内不放召唤：原入口五槽结果（2026-11-15）

二进制 `ws-hos-summongate-1115` = G1 源码（K1 已撤回）+ `KrystallusMultiplier` 召唤拦截加 `FindNearestCreature(NPC_KRYSTALLUS, 100)`。
收尾：五场关闭、配置恢复、73 输入未漂移；全程接电源。

| realm / run | 结果 | 时长 s | 说明 |
|---|---|---:|---|
| 1 / 2527 | kill | 2254 | |
| 2 / 2505 | wipe | 990 | **Krystallus**：一次 Shatter 同时打死盗贼（被牧师炸）和牧师（被坦克炸），随后 Krystallus 杀其余三人 |
| 3 / 2519 | kill | 2272 | 零死亡 |
| 4 / 2521 | kill | 2359 | |
| 5 / 2483 | kill | 2154 | |

**整本 4/5；Tribunal 4/4。**

- 新拦截生效：每场 103–243 行 `krystallus-summon-gate ... nearby=true ... multiplier=0`。
- 大火元素等非玩家 Shatter 伤害：5 场全为 0（之前 75 场 3 次）。
- 其它段火元素照常：每场 `fire elemental totem - OK` 1–3 次。
- Krystallus 段仍有队友互炸：r2 一次 Shatter 双杀导致团灭，r1/r4/r5 各死 1 人。
