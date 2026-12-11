# pos_rock 结果（2026-12-09，home-mbp，ws-pos-rock，已提交 a0f96d80）

**整本 7/8 击杀，5 场 0 死亡，1 场中止。Garfrost 段 0 死亡。**

- 跳熔炉后 boss 约 8 s 内回到岩石旁（8/8），非坦克 Permafrost 峰值 10–12（一次 15、一次 17），之前 32 场里 4 场到 18–29；深度冻结爆发全部 ≤ 11.6k。
- 死亡：r1 萨满 Rimefang 冰面 + Hoarfrost；r7 萨满 along 193 Necrolyte，along 1425 隧道 Skeleton + FW。
- **r4 中止（1082 码）= 第一波伏击从没出现**：Ick 打了 240 s（1292–1536），等 Krick 剧情的 100 s wait（item 36，along 950）在开打前就开始计时、战斗中计时不停，Ick 一死已经"到期"；领队 9 s 后进伏击触发区，Krick 1604 才死，Tyrannus 还没到 WaitPos1 → AREATRIGGER_AMBUSH_1 被忽略，之后一直站在区域里不再触发。第二波要求第一波 10 杀（_killsLeft==0）→ 永远等。→ pos_wgap：wait 中断超过 5 s 重新计时（共享层）。
