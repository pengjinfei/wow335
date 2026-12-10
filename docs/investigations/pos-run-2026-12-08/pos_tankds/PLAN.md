# pos_tankds：组队的圣骑士坦克不开圣盾术（2026-12-10，home-mbp）

- 依据：近 80 场第二波伏击的 4 次非坦克死亡全部在坦克 Divine Shield（642）后 15 s 内（icyesc r5 法师、brand r7 萨满、forced r3 牧师、tland2 r2 萨满）；开盾后 12 s 非坦克承伤 25–42k，开盾前 0–12k。生物跳过免疫伤害的目标，4 只 FW 同时转向仇恨第二的施法者。
- 改动（共享层，职业）：CastDivineShieldAction::isPossible——坦克且同地图有活着的队友时返回 false，走节点替代 Divine Protection。critical health 触发顺序不变（圣疗 EMERGENCY+1 在前）。
- 输入：ws-pos-tankds（sha 24471f69…）= d3744c6b + 本改动；路线不变。
- 指标：坦克 642 次数（应为 0）、498 次数；第二波伏击非坦克死亡；坦克死亡；整本击杀与零死亡。对比 pos_tland2 + pos_head2。
- 风险：坦克少一个保命技能（圣疗、圣佑术仍在）；共享层，需跨副本回归。
