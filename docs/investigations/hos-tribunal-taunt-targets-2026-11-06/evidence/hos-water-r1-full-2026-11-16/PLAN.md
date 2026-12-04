# R1：法师造水 + 头像脱战改到结束后 17 秒

依据：
- Q1（../hos-headcombat-q1-full-2026-11-16/FINDINGS.md）：realm3/4 结束后 7–26 s 脱战；realm1 结束后一道在途的 Kaddrak 射线（施放 2012.2、命中 2013.2）又挂住坦克，到 2293 s 才脱战。
- P1 FINDINGS 补查：法师 20 杯茶喝完后无水（playerbots 法师无造水触发）。

改动：
1. 核心 `brann_bronzebeard.cpp`：头像 `CombatStop(true)` 从 `EndTribunalFight` 开头挪到 17 s 的 `summons.DespawnAll()` 处。
2. `GenericMageNonCombatStrategy`：`no drink` → `conjure water`（16）。上游曾注释掉。

两者指标互不重叠：头像看 Tribunal 结束后脱战时间与 Kaddrak combat_holder；造水看法师 `conjure water` 是否成功、43183/造水饮料次数、是否再出现 `drink - IMPOSSIBLE` 长段。
二进制 `ws-hos-water-1116`。
