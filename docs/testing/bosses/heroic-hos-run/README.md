# 英雄岩石大厅整本通关（本机，2026-10-07/08）

## 2026-11-05 共享停滞修复（本轮五场已闭合）

core162f697b6 / raidtest ab1ce4e固定；Heroic、heroic5gear-n5talents-v2、cheat=0、原入口整本，无人工聊天/走位干预。聊天已修而饮食未修的B1（ws-chatfixdiagb-1105）**1/5**：3 wipe、1 aborted；饮食修正B2（ws-foodfixdiag-1105、尚无导航修改）五场已于13:40:04全部自然闭合，结果同为 **1/5、3 wipe、1 aborted**，不与旧0/4或B1混算。

playerbots `60756398` 两处饮食判据加入NOT_SEATED，排除坐姿下的被动恢复；现场常驻42115/47821等interrupt=0，真实饮水43183包含该位。B2已记录满资源被动 `seat_interrupt=false` 与真实饮水 `true`；源码条件断言通过。此项机制闭合不代表HoS已稳定。B1团灭可归到Krystallus/Tribunal；B2 realm3/run2488为0死的独立战斗停滞，Dark Rune Shaper距坦克5.5码、LOS=false、path=0x04（INCOMPLETE），不能归为假饮食。

固定清单、逐场终态/死亡窗口、版本及下一步见[共享停滞记录](../../../investigations/post-merge-stalls-2026-11-05/README.md)；运行中最新位置有落库延迟，缺失/未到点判断须等终态flush复核。

## 2026-11-05 上游同步后补回归

固定 ws-sync1104b / core162f697b6 / playerbots e0f7c0e0 / raidtest ab1ce4e，Heroic、heroic5gear-n5talents-v2、cheat=0、入口整本；新四场 **0/4 通关**：realm6/run2474、realm8/run2475 在 Krystallus 段团灭，realm5/run2447 在 Tribunal 段崩盘（末次怪物伤害为27983；领队离场后延后记 wipe），realm7/run2470 在 along128 满资源仍等待萨满吃喝，644.511秒、0死卡死中止。11-04 的单场 0/1 来自更早的 ws-sync1104，尚无 DTK 共享层修复，因此只作历史对照，**不能合并成 0/5**。当前新基线未验收，不得继续标为“正常、无退化”。没有由这些结果证明具体上游提交造成回归。

开场快照全部 valid/cheat=0；满资源卡死与已定位的交易中自身附魔缺陷是两种形态，待读取具体坐姿/恢复光环（BACKLOG #26）。首个启动器中断批次永久排除。逐场结果、事件和日志见 [11-05 实施记录](../../../investigations/upstream-sync-2026-11/IMPLEMENTATION-2026-11-05.md)。下方“未合并 backlog/vh”为10月历史分支状态，相关代码现已进入主干。

> 场景 `heroic-hos-run-h5g`（ilvl 200 档），检查点 `heroic-hos-run-from-brann-h5g`；路线 `599-halls-of-stone.route` 由 `tools/route-gen/overrides/599-halls-of-stone.{txt,skeleton}` 生成（骨架手拼：旅行节点路径 + Maiden 直线 + Brann 护送路径 280701）。playerbots `backlog/vh`（未合并），raidtest `backlog/vh`。

## 结果

整本通关 **7 次**：2339、2345、2363、2364、2365、2369、2370（2276–2750 秒）。最近两批（2360–2370，改完 Krystallus 后）11 次有效 5 次通关；进入 Tribunal 的 5 次全部打过。失败：Krystallus 偶发多人 Shatter（2360、2368）、开局走廊/大厅多拉（2361、2362、2367）、北侧 (1001,862) 掉出地图（2366）。

## 打法与修正

- **Brann 四次对话**用路线条目 `gossip`（对话不可用时在他身边等）：护送 → 开 Tribunal → 离开 → Sjonnir 门口开门。Tribunal 的波次用 `summoned repeat=1`。
- **护送前先清护送路线上的 Construct**：Brann 护送中进战斗后脱战，脚本清掉他的路点移动（`brann_bronzebeard.cpp` EnterEvadeMode），他停在原地，护送永远走不完（2331、2332）。
- **入口第一组**在门口远拉（等巡逻 Theurgist 走开），否则巡逻与两只 Construct 一起来（2336）。
- **走廊两组**（Giant 组、Warrior 组）去程就清（2344）。
- **中央大厅三组巡逻**：先 Construct/Shardling，再东走廊拉东西走的一对，再从 (1048,668) 拉南组、(1038,668) 拉北组（2330、2342、2361）。
- **Krystallus**（`HoS` 策略）：
  - 散开限定在他 35 码内、不往低处也不往高处走、主坦克不散（无界散开把人推下平台、坦克爬上岩坡掉出地图：2333、2334、2343、2350、2341）；
  - 禁用召唤帮手（火元素/镜像等会被石化并对全队 Shatter 8–25k：2347、2351、2352）。
  - 带房间隔离 `heroic-hos-krystallus-evidenced-room-h5g` 5/5（每场 1–3 死）。

## 遗留

- Tribunal 仍是装等压线点（整本里约一半能过）。
- Krystallus 偶发 2 人同时被 Shatter（2360）。
- 中央大厅北/南组偶发一起来；2361 后改为先南后北（待验证）。
