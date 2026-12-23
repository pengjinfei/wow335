# 英雄乌特加德城堡 / 整本通关 / `heroic-uk-run-h5g`

[第 60 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round60.md) 监工六场零闪避，全部零死亡通关。追击根因尚未确认。

[第 59 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round59.md) 监工停在拐角，460 次法术闪避，零死亡中止。

[第 58 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round58.md) 七次解咒均成功，反伤合计 4460。四场盗贼均未先接 114，未见一万五以上重击。

[第 56 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round56.md) 四场一死。牧师在解咒前 98 毫秒死亡。

[第 54 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round54.md) 四场零死亡，七次诅咒中六次见解咒，另一次只有 775 毫秒观察时间。

[第 52 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round52.md) 四场零死亡，10 次诅咒都见解咒，未记录台边紧急绕背，不销项。

[第 51 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round51.md) 22 场全零死亡，未见同类台边重击。43 次诅咒命中有 42 次解咒响应。

[第 49 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round49.md) 22 场全击杀，解咒拒绝归零。盗贼一次贴边未离开正面，一次闷棍前被转身的武器匠发现。

[第 47 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round47.md) 四场击杀。hfull472/realm5 牧师被咆哮和反伤击杀，法师解咒遭拒。

[英格瓦悲哀打击复核](../../../investigations/heroic-unified-2026-12-16/fix30/PLAN-cure.md) 第 47 轮 hfull472/realm5 牧师死于咆哮与反伤，已单列驱散时机验证。

[第 46 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round46.md) 16 场全部零死亡，3 次 1084 显式拉怪均一次，尚无横移实测。[回查](../../../investigations/heroic-unified-2026-12-16/fix30/OFFLINE-round46.md) 725 有一次未接战到时限后恢复。

[第 45 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round45.md) 3/4，hn9/realm5 中止。近怪闷棍后坦克原地 17 次拉看不见的铁盔。[第 46 轮](../../../investigations/heroic-unified-2026-12-16/fix30/PLAN-round46.md) 验证侧移开怪。

[第 44 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round44.md) 3 场零死亡，4/4 重叠时先处理参战目标。

[第 43 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round43.md) 4 场零死亡，3 次闷棍与参战受控者重叠，均先转已参战者，后清闷棍。

[第 42 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round42.md) 4 场零死亡，hn6/realm4 出现先转脱战目标，未确认闷棍重叠。继续观察。

[第 41 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round41.md) 两场先放未参战的 #9，后杀已接战的 #47。与达克萨隆对照。

[第 40 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round40.md) 两场零死亡。[第 41 轮](../../../investigations/heroic-unified-2026-12-16/fix30/PLAN-round41.md) 验证战中转火和先接后控。

[第 39 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round39.md) 两场零死亡，[第 40 轮](../../../investigations/heroic-unified-2026-12-16/fix30/PLAN-round40.md) 复测恢复预控后的首接。

设计：[08-整本通关与AI带队](../../../08-整本通关与AI带队-设计.md)。阵容同因格瓦尔 h5g（ilvl 200 档）。

## 接手摘要

- **2026-09-29：整本通关 2/3**——run 1788（35.2 分钟、死 1 人）、1799（35.6 分钟、死 1 人）击杀；1798 在 22.5 分钟团灭：
  上层（1008 码处）两组相距约 14 码的精英（2 符文施法者、2 战略家、铁盔、狼）一起上来，坦克阵亡。
  下一步是把清怪控制链（[TRASH-CC-PULL-DESIGN](../../TRASH-CC-PULL-DESIGN.md)：开怪前先羊/妖术/闷棍）接进领队的开怪流程。
- 需要的共享层改动：同层守卫放行真实楼梯（`a1ba94e9`）、bot 像客户端一样上报副本区域触发（`2fb7d2b2`，配置
  `AiPlayerbot.EmulateAreaTriggers`，默认关）。合并前回归：阿努巴拉克 h5g 3/3 零死亡；迈克斯纳先 1/2（抬高判定对已陷进蛛网
  6 码以上的 bot 放弃，又有人走穿）→ 容差放宽到 10 码（`5ca3f2f7`）后 4/4 零死亡、下坠 0。已合入 playerbots `main` / raidtest `dev`。

## 机制

- raidtest `DungeonRun = 1`：入口开 attempt，坦克开 playerbots `dungeon run`，其余人以坦克为主人跟随；框架只观察
  （每 5 秒 `route_progress`，8 分钟无进度判卡住）。完成判据 `KillOnInstanceData = 2:3`：本副本实例脚本只用 SetData
  记遭遇进度，`KillOnBossState` 永远判不到。
- 路线 `mod-playerbots data/dungeon-routes/574-utgarde-keep.route`，由 `tools/route-gen` 生成 + `overrides/574-utgarde-keep.txt` 人工修正。
- 卡住排查：`Playerbots.log` 里 grep `dungeon-run bot=`（pull / waiting / skip / approach / route cleared）与 `floor-guard`。

## 逐次记录（2026-09-29）

| 版本 | run | 到达 | 结果 | 原因 → 修复 |
|---|---|---|---|---|
| v1 | — | 0 码 | 站着不动 | playerbots 自行重置策略，`dungeon run` 丢失 → 框架每 tick 补回 |
| v2 | — | 214 码 | 卡住 | 熔炉大师须按 1→2→3 击杀（否则 evade），草稿把 1、2 标成侧边组 → overrides 改顺序；看门狗只在进度前进时清零 |
| v3 | — | 194 码 | 卡住 | `MoveNear` 只挑有视线的点，拐角后的熔炉 2 走不过去 → 直接按导航走向目标 |
| v4 | — | 1486 码 | 卡住 | 同层守卫拒绝上坡跟随（136 次）→ 有完整导航路径且长度 ≥1.2×落差时放行 |
| v5 | 1781 | 897 码 | 卡住中止 | 上层巡逻怪被按编队并进下层怪组，够不到 → 编队只同层合并 + 45 秒接近超时跳过 |
| v6 | 1782 | 90 码 | 90 秒团灭 | 「带巡逻者的组算侧边组」把熔炉房工人跳过，走进房间一次拉满 → 撤掉该规则 |
| v7 | — | 1898 码（31 分钟） | 在因格瓦尔门口停住 | 前两个 boss 已过、零死亡；（事后判断同 v10：打完仍未判击杀） |
| v8 | 1784 | 897 码 | 卡住中止 | 楼梯平台节点在坦克正上方，寻路投影回本层原地不动；接近超时还误跳过了斯卡瓦尔德 → 跳过头顶/脚下节点；接近超时只对直接走向的小怪生效、不跳 boss |
| v9 | 1785 | 1729 码 | 卡住中止 | 奴役原龙停在栖木上：要玩家踩区域触发 4838 才降落，bot 从不上报区域触发 → bot 像客户端一样上报副本区域触发 |
| v10 | 1786 | 1898 码 | 判为卡住 | 因格瓦尔两阶段已打完，但实例脚本不走 SetBossState → 完成判据改 `KillOnInstanceData` |
| v11 | 1787 | 90 码 | 71 秒团灭 | 熔炉房近战开怪带出 6 只精英 → 用 pull 策略远程拉怪、退回身后 20 码节点 |
| **v12** | **1788** | **全程** | **击杀，35.2 分钟、死 1 人** | — |
| 复跑 | 1798 / 1799 | 1008 码 / 全程 | 团灭 / 击杀（35.6 分钟、死 1 人） | 两组精英同时上来；需要控制链 |
| 控制链 v1 | 1806 / 1807 | 897 码 / 全程 | 卡住 / 击杀（34.8 分钟、死 3 人） | 控制门从未启用（见下）；1806 一名队员战斗标记残留、无攻击者，领队等了 5 分钟 → 只在真有攻击者时等 |
| 控制链 v2 | 1808 / 1809 / 1810 | 全程 / 全程 / 1503 码 | 击杀（32 分钟、死 1）/ 击杀（34 分钟、死 2）/ 卡住 | 1810 盗贼死在斜坡上方平台，治疗复活判为无用，领队等了 6 分钟 → 领队带队走到尸体 10 码内 |
| 复活修正 | 1811 / 1812 / 1813 | 全程 ×3 | 击杀（32.2 分钟、死 0）/ 击杀（31.5 分钟、死 1）/ 击杀（33.0 分钟、死 2） | — |

**控制链在本副本基本用不上**：领队开怪前把离组中心最近的一只钉给共享层控制链（`TrashCcPullStrategy`，本副本策略已改为继承它，
治疗类小怪普通/英雄编号都登记了），但共享判据只把 15 码内、3 只以上算一组，本副本怪组多为 2 只精英，1808–1810 三场
33 次全部「不足 3 只」跳过。门槛是魔枢等副本按 3 验证过的，没有改。

累计（v12 起的正式版本）：11 场 8 击杀（1788、1799、1807、1808、1809、1811、1812、1813），1 团灭，2 卡住（均已修）；复活修正后 3/3。

**2026-09-30 回归（魔枢共享层改动后）**：1845 在 203 秒整队 5 人同一时刻被传出副本（到 1103,-4977），紧接在同一阵容的因格瓦尔单 boss 场景（击杀后永久绑定）之后；
不是区域触发传送、领队无异常。1846 在新副本里正常推进——判为连续场景的副本绑定问题，待查（先别在单 boss 场景后直接接整本通关）。

**2026-10-01 普通难度回归**（`normal-uk-run-h5g`，同路线同阵容）：2/2（1907 35.4 分钟、1908 39.1 分钟，均零死亡）。途中修掉两个共享层问题：
露天段 bot 自动上坐骑，开怪技能报“不能骑乘时施放”20 次后把因格瓦尔当拉不动跳过（1898）→ 开怪同一 tick 先下马（1900 证明分两 tick 会被“检查坐骑”立刻重骑）；
被羊的龙喉战略家把法师/牧师留在战斗 8 分钟、9 次重羊无人去杀（1902/1905，诊断 `combat_holder` 抓到）→ 控制链按“队伍是否在战斗”推进击杀顺序，而不是坦克自己。

**2026-12-13 home-mbp 稳定通关**（playerbots `e4031b7d`，已合并推送 fork main）：ws-uk-1213j 入口整本 b12+b13 连续 16 场全击杀、零死亡、无中止，首次达到结项标准。
b1–b13 的改动、计数和遗留项见 [uk-run-2026-12-13](../../../investigations/uk-run-2026-12-13/FINDINGS.md)；
最终二进制跨副本回归 15/16（HoR 中止为 realm 6 缺准入任务），4 次死亡都不在改动路径上，见 [regress-uk-2026-12-13](../../../investigations/regress-uk-2026-12-13/FINDINGS.md)。
