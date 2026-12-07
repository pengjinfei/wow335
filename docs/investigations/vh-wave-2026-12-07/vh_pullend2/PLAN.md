# vh_pullend2（2026-12-08 01:25）

vh_pullend 中止 3 场：Zuramat 出笼后从未进战斗。Zuramat 体型大，坦克离他约 12 码时，按 GetDistance 算已在 ATTACK_DISTANCE 内，于是走到拉回点判断。拉回点超过 50 码，拉怪开始 1 s 后就结束，复仇者之盾还没扔出去（realm4 273.996 pull start OK → 274.996 pull end OK）。以前的批次中，Zuramat 出笼后 8–19 s 进战斗。
改动：拉回点超过 50 码这个结束条件，只在目标已进入战斗后生效，与 ReturnToPullPositionTrigger 的前提一致。其余同 vh_pullend。
指标：Zuramat 出笼到进战斗的时间；拉怪卡住片段（tankfirst2 20 段、pullend 5 段）；击杀数、死亡数、刷出秒杀数。
二进制 ws-vh-pullend2 b9177c1a…
