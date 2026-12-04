# V1：嘲讽只在能加仇恨时放

依据（evidence/hos-tribunal-mage-deaths-2026-11-16/FINDINGS.md，25 批 93 场 Tribunal）：
- 护卫一波出现时全员 0 仇恨，先打地图首位玩家（萨满 2979/3021）。坦克 1127 波里 913 波在 6 s 内放正义防御、790 波放清算之手，复仇者之盾只 217 波。
- 嘲讽 = 把坦克仇恨抬到最高者（MatchUnitThreatToHighestThreat）；开波最高≈0，嘲讽只换 3–6 s 强制攻击。护卫转打法师的时点中位 7.2 s。
- 法师死时护卫已在打他，34/46 次正义防御在冷却。

改动（共享层，所有副本的防骑）：`TauntGainsThreat(bot, attacker, victim)` = 怪对受害者的仇恨 > 对坦克的仇恨。
"righteous defense on party" 候选加 `no_threat_gain` 门；`CastHandOfReckoningAction::isUseful`（含 Tribunal pickup）同样加门。二进制 ws-hos-tauntgate-1116 = T1 工作区 + 此改动。

指标（只看 Tribunal）：开波 6 s 内首个技能与复仇者之盾/奉献比例；转打法师时正义防御/清算之手是否就绪；每场转打法师次数；法师死亡率、团灭率；萨满开波承伤（风险项）。整本 segments/anomalies。
风险：开波不嘲讽时护卫先打萨满几秒（run 2514 曾两下 16k）；其他副本的防骑行为同样改变，需回归。
