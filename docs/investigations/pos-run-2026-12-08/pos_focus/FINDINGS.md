# pos_focus 结果（2026-12-08，home-mbp）——已撤回

**4/8 击杀；集火同一只 Coldwraith 没有可测收益，改动撤回（diff 留在 playerbots.diff），保留 pos_kill 版本（playerbots 2fcee0ec）。**

| realm | 结果 |
|---|---|
| 3、5、7、8 | kill |
| 1、2、6 | 团灭在第二波伏击上层（坦克开打后 28 / 12 / 21 s 死，多数死于 Fallen Warrior 近战；realm 1 两只 Coldwraith 都已杀死） |
| 4 | aborted at 1662：**第二波伏击根本没刷出来**（见下） |

## 核心指标（cwkill.py / cwintr.py）

| | 第一只 Coldwraith 死（中位） | 第二只 | 上层失败 |
|---|---|---|---|
| pos_cwmult | 21 s | 38 s | 2/7 |
| pos_tyrwait | 22 s | 35 s | 1/5 |
| pos_kill | 21 s | 37 s | 0/8 |
| pos_focus | 21 s | 35 s | 3/8 |

- "最近"的旧选法下全队其实已基本打同一只（第一只 21 s 死、第二只再过 15 s），集火没提速。
- 曾怀疑集火让打断全落在一只上、另一只放开读条：否。旧选法每段也是一只 0 次打断、另一只 2–3 次；前 20 s 打坦克的寒冰箭 4.3 发 vs pos_kill 5.3 发。
- 上层 3/8 失败 vs 同行为前几批 3/20：8 场不足以说是集火造成，但无收益即撤回。上层坦克 12–28 s 倒下的机制未查（待回放）。

## realm 4：第二波伏击没刷出来（新问题，与本改动无关）

- 无一行 Coldwraith 战斗；领队在下层集合点 (947,44) 等约 4 分钟、上层集合点 (930.5,-18) 等约 3 分钟，被卡住兜底带着往前走。
- 伏击 2 由 `AREATRIGGER_AMBUSH_2` 触发，要求第一波 `_killsLeft == 0`（第一波计数没清零就不会来）；没打第二波 → `AFTER_TUNNEL_WARN` 不设 →
  Tyrannus 触发器 5633 不开场，aborted。40 场里第一次，原因待查（看第一波伏击是否有怪没杀死/跑掉）。
