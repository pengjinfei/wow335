# 映像大厅整本 · 2026-12-09

目标：入口整本，同一二进制连续两批 8/8 击杀、0 队员死亡。

## 阶段 A：隔离基线（不编译，ws-toc-1209b = 三库 main）

九月以来 react 100 ms、治疗共享层（HasFight、省蓝下限、按受伤倍率）、v2 阵容都变了，旧结论（General 5/5、Falric 3/18、逃亡 0/5，"装备是杠杆"）要重测。
三个现成场景各 8 场：general、falric、escape。指标：击杀、死亡、死在哪一波/哪面墙、Falric 死时血量与 Hopelessness 层、逃亡到第几面墙、是否打 LK、掉队 Zap。

## 阶段 B：整本路线

入口 → Jaina 对话（选项 0，任务 24710 已交）→ 大厅中心守 10 波 + Falric + Marwyn（70.5 码出区复位）→ 将军走廊 → 王座 AT 5605 → 领袖对话 → 逃亡。
路线条目参考 CoS（gossip until=、summoned repeat until=、wait）。场景 heroic-hor-run-h5g，判据 BossState 2 = DONE。

## 冒烟 run-smoke（ws-toc-1209b）结果与下一批

8 路：7 团灭 + 1 卡住中止，0 击杀。Falric 8/8 打死，之后第 6–8 波团灭。
直接原因：Falric 战死 1–2 人（法师/萨满），牧师复活全被核心拒绝（`resurrection - IMPOSSIBLE`）——整段波次事件都是"遭遇进行中"。
修复已在 fork：core 355e24fc6（VH 时推送，全队脱战即可复活），本机 core 没拉。
下一批 run-rez：core backlog/hor = mine/main 355e24fc6，二进制 ws-hor-1209a，只多这一个核心提交；路线、配置不变。
指标：Falric 后是否复活满员、波次推进到哪、Marwyn、将军、逃亡到第几面墙。

## run-heal（ws-hor-1209b = 1209a + playerbots 工作区两处）

用户 12-09 选"先修 bot 缺陷"，装备不动。
1. `AoeHealValue`：群体治疗触发只数治疗距离（HealDistance 38.5）内的低血队友，原来数到视野距离 100 码。Falric 恐惧后牧师对着空气开 8 s 赞美诗。
2. 诊断：`ReachCombatTo`/`MoveTo` 的 reach-heal trace 扩到地图 668，改走 playerbots DEBUG 日志（原 tribunaltaunt TRACE 日志器未配置）。只多打日志，**提交前撤回**。
指标（Falric 段，与 smoke/rez 16 场比）：赞美诗在 40 码内 <3 个低血队友时开出的次数；"有人 <50% 且在牧师 40 码外"秒数；Falric 战死亡；走回动作 FAILED 的环节分布。

## run-heal 结果与 run-losdiag（ws-hor-1209c）

run-heal 0/8。赞美诗空放 6/8→3/8；"低血且在 40 码外"中位数下降但仍有 42 s 的场；reach trace 里 10 码内 los=false 多场出现（最近 5 码）。
静态探针（realm 2，Falric 战 311 对牧师-队友坐标，≤20 码）：10 码内 104 对只有 2 对被挡（其一穿过中央祭坛）→ 运行时看不见不是静态地形。
祭坛动态碰撞盒约 5×5×2.8 码，挡不住西侧十几码外的人。trace 时间与事件时间对不准，坐标配对不可信。
1209c 只在 reach trace 里加双方坐标与 los_vmap / los_go（只查静态 / 只查动态物件），行为与 1209b 相同。

## run-losdiag 结果与 run-camp35（同 ws-hor-1209c，只改路线）

run-losdiag 0/8（Falric 全部过、6–9 波团灭 678–936 s，realm 4 到 Marwyn）。trace 带坐标后：运行时 los_vmap=false 37 次，其中 27 次连线离大厅中心 <3 码；另 10 次静态通、动态物件（祭坛）挡，连线同样过中心。
→ 中央台座+祭坛挡住站在两侧的队员。真人打法：全队站在门一侧，不围着中央打。
改动：营地 node 83 (5296,1992，离中心 19.8 码) → node 68 (5285.6,1980.8，离中心 35 码，在门→营地直线上)；Falric/Marwyn 条目坐标与 hold 同步。
指标：reach trace 里 los_vmap=false 次数与连线过中心的占比；Falric "低血且 >40 码"秒数；波次推进到第几波；死亡数。
风险：团灭后重开要求全员活着在中心 40 码内，营地 35 码余量 5 码；出圈 70.5 码复位，被恐惧最远约 55 码，有余量。

## run-camp35 结果与 run-stack（ws-hor-1209d）

run-camp35 0/8（Falric 8/8 过，666–867 s 团灭）。营地只管脱战站位：战斗中坦克离营地中位数 Falric 38–61 码、6–9 波 32–55 码；走回连线过中心 <3 码 205 次（losdiag 27 次），挪远反而更糟。
机制：波次幽魂激活时 `SelectTarget(MaxDistance)` 打最远的玩家并近战追（halls_of_reflection.cpp:877 等），站得散 → 怪跑向牧师 → 坦克满场追。
真人打法：全队抱团在门侧，让怪自己过来。
改动：HoR 策略新增 `hor wave stack`（ACTION_RAID+2，低于 avoid aoe）：Falric/Marwyn 还活着且在战斗中，离营地 (5285.6,1980.8) >8 码就回去；坦克站点上，其余 3 码环。路线不变（营地 35 码）。
指标：战斗中坦克/牧师离营地距离；走回 los_vmap=false 次数；Falric 低血且 >40 码秒数；波次推进；死亡。
风险：Marwyn 的腐蚀之井/幻影法师烈焰风暴与抱团拉扯（avoid aoe 优先，但回到 8 码内可能又踩进去）；近战够不着停在 8 码外的远程怪（波次怪都近战追，应不出现）。

## run-stack 结果与 219 档（用户决定 2026-12-09）

run-stack 0/8：Falric 期间死亡 9–12 → 0，团灭时间中位数 798 s（losdiag 764、camp35 794），全部在 6–9 波（牧师/法师/萨满蓝同时见底）。
`dungeon_access_template`：HoR 英雄 min_avg_item_level=219（其余 3.3 英雄 200）。用户选"HoR 单独按 219 档"，其他副本口径不变。
改动：新阵容 `mod-raidtest-roster-heroic5gear219-n5talents-v1.conf`（v2 原样，只把装备换成 213–219、MaxItemLevel=219）+ 场景 `heroic-hor-run-h219`（与 h5g 只差 RosterFile）；run.py 加 `--dungeon run219`，阵容文件纳入冻结输入。二进制仍为 ws-hor-1209d。
指标：能否撑过 6–9 波、到 Marwyn/将军/逃亡；各段死亡；6–9 波蓝曲线。
