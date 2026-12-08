# 英雄冠军的试炼整本（map 650），2026-12-08

分支：管理库 / playerbots / raidtest 均为 `backlog/toc`（playerbots 自 main `044f3192`、raidtest 自 dev `463455c`），core 不动。

## 改动

- 路线 `mod-playerbots/data/dungeon-routes/650-trial-of-the-champion.route`（新）：入口 → 播报员 Arelas（35005），三段各点一次 gossip（menu 10614：option 3 跳过开场 / 1 银色北伐军挑战 / 2 黑骑士）。
- 场景 `mod-raidtest/conf/mod-raidtest-scenario-heroic-toc5-run-h5g.conf.dist`（新）：从入口开始，`KillOnBossState = 2`（上游 963d6948c 起 ToC 用 boss state，黑骑士 DONE 即进度 9）。
- playerbots `DungeonRunAdvanceAction`（共享层，未提交）：路线 gossip 先查该选项的 DB 条件（`gossip_menu_option` + `conditions` type 15），玩家看不到的选项不点。播报员 option 3 要求光环 Ride Vehicle（67830）。CoS 的 Arthas 选项是脚本菜单、无 DB 条目，行为不变。
- 二进制 `var/bin/ws-toc-1208a`（sha256 `f264567c…`）= playerbots main `044f3192` + 上一条。

## toc-1208a（冒烟，realm 1–3；realm 4 未开）

| realm | run | 结果 | 时长 | 说明 |
|---|---|---|---|---|
| 1 | 2580 | 中止 | 658 s | 大勇士段过；士兵中+西两组同拉打赢；东组无人拉，领队守在播报员 (735.8,661.9)，无进展 300 s |
| 2 | 2565 | 中止 | 719 s | 同 realm 1 |
| 3 | 2576 | 团灭 | 479 s | 大勇士段过；士兵中组开打 3 s 后西组被带进来（坦克追到西组 15 码内），5 只同打全灭 |

- 领队到播报员身边时已经骑上马（`wotlk-toc` 的拿枪/上马优先于路线动作），option 3 第一次就点上，条件检查没拦过（`not offered` 0 次）。
- 大勇士段（骑乘三波 + 三冠军骑乘 + 地面）3/3 通过，地面三冠军约在 180–206 s 开打。
- 士兵（`npc_argent_soldier`）：gossip 后 4 s 从大门 (746.7,684) 召出、走到西 (716–720,647–651) / 中 (742–751,650) / 东 (772–778,646–652) 三组，12.5 s 后才可攻击；组间约 27 码。英雄牧师会精神控制，武僧 1 血时神圣之盾 + 最终冥想。
- 第二段 gossip 带 `until=4:8` 会把领队一直拴在播报员身边，播报员第二段开始后走到 (735.8,661.9)，离东组 40 码，东组永远不进战斗。

## toc-1208b（realm 1,2,3,5,6,7,8；同一二进制，只改路线）

- 第二段 gossip 去掉 `until`（团灭即结束本场，不需要重点）；
- `wait` 25 s 等士兵就位（`summoned` 条目在怪出现前会被判为已清）；
- 中、西、东三组各一个 `summoned` 条目（radius 8），各自从南半场 `from=`（离下一组 37+ 码）`pull=28` 拉。

结果：**7/7 击杀**（run 2581/2566/2577/2536/2504/2525/2505，718–812 s），共 6 人次死亡（按 realm 1/2/3/5/6/7/8：1/0/0/0/2/1/2）。

| 段 | 时间（各场） | 说明 |
|---|---|---|
| 大勇士（骑乘+地面） | 地面三冠军 182–210 s 开打 | 7/7 过 |
| 士兵 | 中组 302–363 s → 西组 361–427 s → 东组 423–490 s | 7/7 逐组拉，组间 50–65 s，没有再连带 |
| 银色挑战 boss | Eadric 4 场 / Paletress 3 场 | 7/7 过 |
| 黑骑士 | 结束于 718–812 s | 7/7 击杀；死亡多在此段（714–793 s 4 人次） |

- realm 6 306 s 牧师（guid 1179）在中组开打 3 s 后死在 (747.8,626.9)，同时 3 只怪出现在拉怪点 (747,632–635)；realm 8 568 s 一人死于 (770,624)（东组段）。都未细查。
- 死亡的击杀者 guid、各段承伤未逐一看回放。

## 框架问题（未修）

- raidtest `RosterManager::InsertMapping`：异步 `Execute` 后以 `QueueSize()==0` 判断落库再读校验，队列取空时语句可能尚未提交 → 误判失败、回滚角色，但映射行随后写入。realm 4 现留 `heroic-toc5-run-h5g` slot 3 → 已删除角色 1179 的悬空行（`acore_characters4.raidtest_accounts`）。修法：改用同步 `DirectExecute`；悬空行需有写权限的账号删除。
- 9 月的隔离场景（`heroic-toc5-*-h5g`）用旧的 SetData 编号（如 `11:0`），上游重构后编号已变（`DATA_GRAND_CHAMPION_DIED` 现为 10），这些场景的夹具大概率失效，未复核。
