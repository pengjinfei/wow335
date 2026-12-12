# 跨副本回归（home-mbp，2026-12-11）：AN 共享层改动 + 合并 fork 主干（HoR）

- 二进制 ws-an-1211m（b6b0cd56…）：playerbots ea12a1dd（AN 6c3cd3a0 合 main e17b62bd）、核心 304a33d8f、raidtest 858bbe8，四库工作区干净。
- AN 本身由 an-run-2026-12-11/an_merge 覆盖（同一二进制 8 场）；这里 14 个副本各 2 场，四轮（8/8/8/4 个 realm），chain.sh 串联。
- 受影响的共享层：盗贼消失、脱战躲地面效果、领队接回原地不动的掉队者、队员自己跳洞（只有 AN 路线有 drop）、坦克提前嘲讽/盯反超（IsThreatSlipping：坦克选目标、失去仇恨触发、圣骑士清算之手）、领队优先找够不着的挨打队员、吃喝前回坦克身边+喊话+领队等、法师闪退只在被打时并朝坦克。
- 判据：各副本击杀与每场死亡数落在它最近批次的范围内（参考本机 regress-2026-12-11/FINDINGS.md 表）；新出现的卡住/中止逐个查是否与上述改动有关。
- 配置：home-mbp 补装 HoR 场景与 219 档阵容（与模块 .dist 一致），AK 整本场景 TimeoutSeconds 3600→5400 同步到 .dist。
