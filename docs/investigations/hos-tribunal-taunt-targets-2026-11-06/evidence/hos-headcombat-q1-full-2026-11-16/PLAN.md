# Q1：Tribunal 结束时头像退出战斗（核心）

依据：../hos-clear504-p1-full-2026-11-15/FINDINGS.md（realm3/4：Kaddrak 30898 NullCreatureAI 不脱战，挂住队伍到 580 s 消失，牧师无法复活 → route stalled at 2121）。
改动：`brann_bronzebeard.cpp` `EndTribunalFight` 取消技能后对三个头像 `CombatStop(true)`；头像保留给战后剧情对话。其余同 P1（路线 pack 504 已提交 0bc2ea01）。二进制 `ws-hos-headcombat-1116`。
判据：Tribunal 结束后全队多久脱战（EndTribunalFight 后应 ~立即）；有人死时是否被复活并继续；无 `combat_holder ... Kaddrak`；整本结果。
