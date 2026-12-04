# 拉怪射程余量 — 魔枢 5 场（2026-11-17，ws-pullmargin-1117）

结果：1 击杀 + 4 卡住中止，**0 团灭**（回归批 regress-nexus-1117：0/5，4 团灭 + 1 卡住，全在 644+726）。

- 改动段：pack 644 5/5 单独拉、未连带（回归批 4/5 连带 726）；726 也单独打，0 死亡。Telestra 5/5 都打了。
- 新卡点（4/5）：pack 1190（along 1190，集合点 675.5,-186.3）打完后，Chaotic Rift 126435（634.9,-207.8,-15.2，下一层）还活着，
  但坦克 NearestLivingMember 认为它不可攻击 → NextItem 返回 item 30 且 target 为空 → 全队已集合，HoldGroupAt 成立 →
  落到「route cleared」早返回；StuckWithoutProgress 看门狗只在「没集合」分支里，所以永久等，8 分钟后 route stalled。
  realm3 那场集合不齐，看门狗把 item 30 跳过，后面正常通关。
- 这个卡点早就有：10 月 run 2124、2196 同样 "route stalled at 1181 yd (tank at 674,-187)"。回归批没人活到这里，所以没看到。
- 未验证：裂隙为什么对坦克 IsValidAttackTarget 为假（距离/视线/可见性？）；realm1 里它曾在 27.9 码处与坦克进入战斗然后脱离。
