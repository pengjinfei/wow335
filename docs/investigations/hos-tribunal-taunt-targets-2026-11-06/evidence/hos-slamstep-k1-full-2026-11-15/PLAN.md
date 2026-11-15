# 已授权：K1 Shatter 散开第一步走远，原入口五槽（2026-11-15）

离线（`../krystallus-shatter-2026-11-15/FINDINGS.md`）：Shatter 30 码线性；坏的 11/74 次散开结束最近 18.4 码（其余 24.6）；
Ground Slam 减速 4 s 内 7.56→1.51，而散开每 tick 只走 5 码。

改动：`ShatterSpreadAction` 石化中候选步长 = 窗口未知时 15 码，否则 clamp(预算, 5, 15)；第二轮回退 5 码。其余同 G1。二进制 `ws-hos-slamstep-1115`。

判读：每次 Shatter 散开结束最近距离、单次 >12k 的比例（G1 前 25 场 11/74）、Krystallus 段死亡与团灭；坠落（掉平台）是否增加。
