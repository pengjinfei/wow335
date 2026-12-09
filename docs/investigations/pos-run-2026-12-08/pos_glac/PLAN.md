# pos_glac：Glacial Strike 受害者奶满（2026-12-09，home-mbp）

- 依据：Glacial Strike（70292/71316/71317）每 3 s 15% 最大生命，只在某一跳时满血才移除；64 场里 26 场坦克长时间挂着（最多 126k），pos_dflos2 r8 坦克因此死在 Garfrost 并团灭。
- 改动（唯一变量）：PoS 触发 "glacial strike"（治疗；队员带该光环且未满血），动作对血量最低的受害者放快速治疗（或各职业的快速单体治疗），优先级 ACTION_MEDIUM_HEAL + 5（危急治疗 30 之下）；战斗与脱战引擎都有。
- 输入：ws-pos-glac（sha daacbe14…）= e428a00a + 本改动；路线 1f19fe44…。
- 指标：来源为空的伤害跳数/总量（envdmg.sh，对比 8 批 26/64 场）；治疗 `A:glacial strike - OK`；整本击杀与零死亡；治疗蓝量。
- 风险：治疗为奶满挂 DoT 的坦克多花蓝；与其他治疗抢 GCD。
