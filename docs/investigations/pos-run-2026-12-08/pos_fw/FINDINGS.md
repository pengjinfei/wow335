# pos_fw 结果（2026-12-10，ws-pos-fw）

- 8/8 击杀，6 场 0 死亡。Tyrannus 段 0 死亡（改动目标段）；pos_pull+pos_fw 16 场：15 击杀、13 场 0 死亡。
- 两次死亡都在 pack 1586（Tyrannus 前，与本批改动无关：TyrannusAction 需要 Tyrannus 在威胁表里）。此前 40 场该 pack 0 死亡。
  - r4：法师开怪 3.6 秒烈焰风暴+暴风雪，两只 Fallen Warrior 转身一秒内打掉 16k（69579 6.6k）。48 场里法师在开怪 3–4 秒放 AoE 约 20 场，多数无伤。
  - r8：盗贼追队时冲过坦克到离 pack 16.5 码，先引怪；牧师 10.9 码无视线，「reach party member to heal」因 10–11 码死区 15 秒每 tick FAILED → 坦克 30 秒只受 3.5 万却死。→ pos_reach 修死区。
- 拉怪锁段：每场 1–2 段（pos_pull 同水平）。
- TribunalTaunt.log 已归档（正义防御追踪），尚未分析。

## 正义防御追踪（realm 1/2/4/5 有内容；3/6/7/8 为空，原因未查）

- 队友挨打时的候选拒绝原因：outside_melee 1901、current_target 1024、eligible 398、teammate_los 52、teammate_range 3。施放判定 possible=true 205 次。
- 主因 outside_melee：打队友的是远程怪（Deathbringer 暗影箭、Skycaller），bot 侧只认近战贴身的攻击者。服务端 31789 对目标的全部攻击者随机挑 3 个、不限距离，嘲讽到施法怪会让它改打坦克。候选改动（圣骑士共享层，需跨副本回归），未做。
