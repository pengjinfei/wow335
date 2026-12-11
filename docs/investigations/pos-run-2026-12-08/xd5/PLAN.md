# xd5：共享层跨副本回归（2026-12-11，home-mbp）

- PoS 稳定后统一回归（用户：「等本副本稳定了，再统一跑跨副本回归」「每个副本应该只用跑一次」）。PoS 依据：pos_reach2/icyfw/forge/forge2 32 场，跑完的 31 场全击杀（1 场中止为路线触发器问题已修），27 场 0 死亡。
- 二进制 ws-pos-icyfw（f8cf446f + pos_icyfw/playerbots.diff）。待回归的共享改动：d9f028aa、d135fbdf、892ff95f（已提交），以及工作区：PullEnd 站桩施法怪、治疗走近死区与近距离无视线直接走向目标、OpeningThreatMultiplier（非坦克开怪 4 s 内 AoE/DoT 只打已进战斗的怪）、圣骑 RD trace 扩到 658。
- 本轮：lanes {1: 'uk', 2: 'up', 3: 'nexus', 4: 'hos', 5: 'dtk', 6: 'an', 7: 'hol', 8: 'gd'}。
- 判据：通关、死亡、卡住；与各副本历史对照。一场只用来发现明显退化。
