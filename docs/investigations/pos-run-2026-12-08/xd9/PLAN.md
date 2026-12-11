# xd9：共享层跨副本回归（2026-12-11，home-mbp）

- 门槛已满足：PoS 最终配置 pos_lowatk + pos_lowatk2 连续 16 场全击杀、零死亡、无中止。用户：「等本副本稳定通关后，再统一跑跨副本回归（每个副本一场）」。
- 二进制 ws-pos-lowatk（f8cf446f + pos_lowatk/playerbots.diff）。待回归共享改动：d9f028aa、d135fbdf、892ff95f（已提交）；工作区：PullEnd 站桩施法怪、治疗走近死区与近距离无视线走向目标、OpeningThreatMultiplier（本次进战斗头 4 s 内非坦克 AoE/DoT 只打已进战斗的怪）、低血且被打时盗贼斗篷/法师冰箱、圣骑 RD trace 扩到 658。
- 本轮：lanes {1: 'uk', 2: 'up', 3: 'nexus', 4: 'hos', 5: 'dtk', 6: 'an', 7: 'hol', 8: 'gd'}。
- 判据：通关、死亡、卡住；与各副本历史对照（xd1/xd2 为旧二进制的同口径一场）。一场只用来发现明显退化。
