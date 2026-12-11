# pos_reach 结果（2026-12-10，ws-pos-reach）

- 7/8 击杀，7 场 0 死亡；r7 在第二波伏击上半段（summoned 1040，along≈1187）团灭。
- 改动段指标：牧师「reach party member to heal」连续 FAILED ≥3 tick 的段 pos_fw 22 → pos_reach 12（按时间戳合并 heal_actions 分行后统计）。没降到 0，剩下的未逐个查。
- pos_pull+pos_fw+pos_reach 24 场：22 击杀、20 场 0 死亡。四次失败各在不同位置。

## r7 团灭
- 2092.6 坦克在 hold 用复仇者之盾点 590；2094.1 法师对 591 放活体炸弹（living bomb on attackers，DebuffOnAttacker 不看坦克仇恨），并开燃烧、冰冷血脉 → 591 转打法师（5.3k+7.7k）。
- 2097.2 牧师把痛苦镇压给了法师；同一秒坦克吃 2 发 Coldwraith 70277（7.8k、6.7k）加 FW 近战，0.6 秒掉 19.5k，满血到 7.3k。之后 16 秒牧师奶了 9 次共 35k，坦克 2113 死，全队 2138 前阵亡。
- 与 pos_fw r4（法师开怪 3.6 秒烈焰风暴）同属一类：输出职业在坦克拿到仇恨前，打了坦克没碰过的怪。
- 候选（共享层、需决定）：DPS 的 AoE 和「给攻击者上 DoT」在开怪头几秒只打坦克已有仇恨、或正在打坦克的怪。
