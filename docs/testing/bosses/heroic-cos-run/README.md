# 英雄净化斯坦索姆整本通关（map 595，2026-12-07 起）

[第 52 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round52.md) 四场零死亡，三次重复波次超时，四场均见 26529、26530 接战。

[第 47 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round47.md) 四场均接战两位波次首领，三场 60 有超时日志。

> 分支：管理库、playerbots、raidtest 均为 `backlog/cos`（基于 12-06 同步后的 main / dev）。ilvl 200 档，100 ms 测试配置。
> 前置：五个 boss 隔离战各 5/5（[heroic-cos](../heroic-cos/README.md)、[SURVEY](../heroic-cos/SURVEY.md)）。
> 参考：mod-dungeon-clear `Data/Events/CullingOfStratholmeEvents.cpp`、`Overrides/CullingOfStratholmeDriver.cpp`、`Util/DcCosWaveDecision.h`。

## 副本形状（按队伍遇到的顺序）

| 段 | 进度 `GetData(0)` | 内容 | 现有路线能力 |
|---|---|---|---|
| 开场 | 0→1→2→3 | Chromie 对话 → 5 个粮箱用奥术干扰器 → 第二个 Chromie 对话 → 跟 Arthas 走 3 分钟剧情到城门 | 缺：对物品用道具、多级菜单 gossip（Chromie 的脚本读玩家当前菜单 id） |
| 城门 | 3→4 | Arthas wp8 对话（action 1001）→ 85 秒城门剧情 → 20 秒后第 1 波 | `gossip entry=26499 menu=1 option=1001`（Arthas 的 OnGossipSelect 只看 action） |
| 十波 | 4→5→6 | 8 组×4 只 + Meathook（第 5）+ Salramm（第 10），刷在 A(2170,1255) B(2256,1160) C(2350,1200) D(2139,1357)，原地不动、无间隔；Arthas 不动 | 缺：条目按副本进度完成（`until=`）；扫描排除静态刷新（Fire Street 约 100 只静态僵尸、被感染的市民都有 spawnId） |
| 市政厅 | 6→7→8 | Arthas 10 秒后自走到 wp20，对话（action 1003）→ 3 个市民变身 + wp26/29/31 五组时空裂隙（全区战斗）→ Epoch | 缺：跟随护送 NPC 直到进度 |
| 密道 | 8→9 | 对话（1004）→ 书架门开，跟到 wp45 | 同上 |
| 火焰街 | 9→10 | 对话（1005）→ Arthas 一路打静态怪到 wp54 | 同上（或按普通 pack 清） |
| 腐蚀者（英雄奖励） | — | 波次开始起 26 分钟计时，距 wp54 143 码；超时自动消失 | 可选，不计入通关 |
| Mal'Ganis | 10→11 | 对话（1006）→ 战斗，投降即胜（`KillOnBossSurrender`） | 已有判据 |

## 计划

1. **路线骨架**：节点取 Arthas 的 `script_waypoint 26499`（57 点）和波次四个区域；先 `routecheck.py` 体检。
2. **playerbots 新能力（要编译）**，一次一项、每项冒烟：
   - `until=<data>:<value>`：任意条目在副本数据 ≥ value 后算完成（波次条目靠它结束）。
   - 波次扫描只算脚本召唤物（spawnId 为 0）。
   - `follow entry=<id> until=…`：领队脱战时贴着护送 NPC 走，战斗交给引擎，进度到了算完成。
3. **raidtest 场景** `heroic-cos-run-h5g`：BossEntry 31217（英雄 Mal'Ganis），`KillOnBossSurrender=1`，`BossSpawnMode=script`，`DungeonRun=1`。
4. 冒烟 1 场 → 量最长单场 → 5 场一批。

## 结果

| 日期 | run | 二进制 | 结果 |
|---|---|---|---|
| 12-07 | 2549 | ws-cos-1207a | 中止：波次条目带 `hold=`，走成了“集合后领队单拉”，6 分钟没开打 → 去掉 hold，repeat+until 无 hold 时在条目点等 |
| 12-07 | 2550 | ws-cos-1207b（sha256 656d3448…） | **击杀**，2119 s（35.3 分钟），0 死亡；首次整本通关 |
| 12-07 | 2551 | ws-cos-1207c（+护送防御，sha256 49304003…） | 团灭，951 s，打 Salramm（第 10 波）时；还没走到火焰街，护送防御一次没触发 |
| 12-07 | 2552 | ws-cos-1207d（再删掉 Salramm 的 explode ghoul spread，sha256 91d2d3a7…） | 中止，1133 s：波次打完（Salramm 53 s 内被打死、没有漂移），但市政厅对话条目的坐标写错了，领队离 Arthas 超过 80 码，原地空等 |
| 12-07 | 2553 | ws-cos-1207d + 路线修正（1003 改到 wp20 (2365.6, 1194.8)） | 中止，1148 s：去市政厅路上 Arthas 被 3 只静态 Risen Zombie 挂在战斗里（僵尸在 200 码外、满血、不打人），护送 AI 战斗中不走路点；当时的护送防御只看 `getAttackers()`，没发现它们 |
| 12-07 | 2554 | ws-cos-1207f（+`wavewait=120`、护送防御算上战斗关系、打不到先走过去，sha256 43fae53e…） | **击杀**，1701 s，0 死亡；火焰街 455 s（2550 是 860 s），Arthas 没死；市政厅前领队去清了挂住他的 Infinite Hunter |

run 2550 的路线轨迹：点了 1001，然后打十波（Meathook、Salramm 都死了，中间几次“90 s 无进展跳过”不影响结果，因为 repeat 条目不会被放弃），再依次点 1003 → 1004 → 1005（共 3 次）→ 1006。

## 已查清

- **火焰街点了 3 次 1005 = Arthas 死了两次**（证据和机制见 [PLAN](../../../investigations/cos-run-2026-12-07/PLAN.md)）。打 Arthas 的怪不算队伍的 attackers，所以 bot 不去打；1180–1470 s 队伍零输出，整条街走了三遍，火焰街用了 14.3 分钟。
  - 修法：护送条目（带 `until=` 的 gossip）里，领队主动打正在打护送 NPC 的怪。已编成 ws-cos-1207c，**未冒烟**。
- Epoch 那条 `combat_holder:reason=stalled`（boss 23%）只是诊断日志，场次没有中止。
- 去 200 码外的波次目标时偶尔出现 `moved=false`，最后都走到了，没有影响。
- `anomalies.py` 标不出"护送 NPC 独自战斗、队伍空闲"这种情况；`routecheck.py` 对没有 pack 的路线原来会崩，已修（空列表直接返回）。

- **run 2551 团灭在 Salramm**：
  - 开打时队伍散在路上。领队 734 s 已经开打，这时一名队员还在 150 码外，前 70 s 队伍输出 3510 dps，run 2550 同一阶段是 7914。
  - 战斗因此拖到 217 s（run 2550 是 55 s）。CoS 策略的 `explode ghoul spread` 让队员远离 12 码内的食尸鬼**尸体**，坦克带着 Salramm 一路往北挪了 150 码，进入 Infinite Corruptor（2329, 1277）和火焰街静态精英的范围，最后团灭。
  - 核心里 Explode Ghoul（52480）是**瞬发**，直接杀死一只活着的食尸鬼并炸周围 10 码（DBC：读条 0 ms，效果 dummy / instakill / 10 码伤害）。等尸体出现时伤害已经打完，躲尸体保护不了任何人。真人打法是原地坦住 Salramm。
  - 修法：删掉这个触发器和动作（ws-cos-1207d）。
  - 开打时队伍散在路上：波次条目等队伍原来只等 `WAVE_WAIT_MS` = 20 s（为紫罗兰监狱设的：那里的怪会去打封印）。CoS 的波次是上一波打完才刷下一波，刷出来的怪站着不动，所以新增 `wavewait=<s>`，CoS 设成 120 s（ws-cos-1207e 起）。开打 Salramm 时离坦克最远的队员：2550 34 码，2551 152 码，2552 36 码，2553 57 码，2554 51 码（行进中跟随，没有人在吃喝时被丢下）。

- **路线错误（已修）**：对话条目 1003 原来在 (2210.4, 1207.5)，不是 Arthas 停下等对话的 wp20 = `LeaderIntroPos3` (2365.6, 1194.8)。领队走到错误坐标后 80 码内找不到 Arthas，就原地空等（run 2552）。run 2550 能过，是因为 Salramm 死时领队碰巧在东边的 C 区。

## 定案

- 开场用夹具跳过（用户 12-07 确认，`FixtureInstanceData=0:3,6:2`）。
- 腐蚀者不计入通关。

## 批次（每批 8 个 realm）

| 批次 | 二进制 | 结果 | 要点 | 记录 |
|---|---|---|---|---|
| cos-1207f | 护送防御、去掉 Salramm 躲尸体、`wavewait=120`、市政厅 wp20 | 8/8，0 死亡 | 2 场开打 Salramm 时有队员在 97–127 码外（等待不停已在走的路）；realm7 Arthas 等回蓝时独自走进下一组，死 1 次 | [FINDINGS](../../../investigations/cos-run-2026-12-07/FINDINGS.md) |
| cos-1208b | + 等波次停步、护送行走不等回蓝 | 4/8 | 散开已解（13–31 码）；4 场 Arthas 在 150 码外被刷新的僵尸（spawntimesecs 300）缠住，领队只在 80 码内找他 | [FINDINGS](../../../investigations/cos-run-2026-12-08/FINDINGS.md) |
| cos-1208c | + 记住护送 NPC 的 GUID | **8/8**，1 死亡 | 远距救援生效；realm4 萨满 `in_combat=false` 但战斗引擎卡住不跟队，被 Salramm 打死 | [FINDINGS](../../../investigations/cos-run-2026-12-08c/FINDINGS.md) |
| cos-1208d | + 非坦克脱战时闸门目标判无效（`InvalidTargetValue`） | **8/8**，3 死亡 | 卡住 0 次，Salramm 开打最远 19–37 码；HoS 7/8、AK 7/8 回归失败均另有原因 | [FINDINGS](../../../investigations/gated-target-2026-12-08/FINDINGS.md) |

代码已本地提交（未推送）：playerbots `21b191fa`、`0a6958d3`，raidtest `463455c`。

## 下一步

- 查 realm4 萨满卡在战斗引擎的原因（bot 层）。
- "等波次停步"也作用于紫罗兰监狱（默认等 20 s），合并前要回归。
