# HoR 整本路线设计（2026-12-09，只读调研，坐标全部待实测）

缩写：DRA=`mod-playerbots/src/Ai/Base/Actions/DungeonRunActions.cpp`，DRM=`src/Mgr/Dungeon/DungeonRouteMgr.cpp`，inst/hor=核心 HoR 脚本。

## 已核对的执行器事实

- `until=<d>:<v>` 读 `instance->GetData(d) >= v`（DRA:1748–1753）。HoR `GetData` 只答 8（波次号）和 6（inst:659–672）；**波次号在 Marwyn 死后归零**（inst:422），不能当单调进度。
- gossip 走 `sScriptMgr->OnGossipSelect(bot, npc, menu, option)`，返回 false 才调 AI（DRA:611）。HoR 两个领袖是 NullCreatureAI + CreatureScript，等价于客户端。
- 带 until 的 gossip = 护送模式，会打 NPC 的战斗对象（DRA:557–582）；逃亡领袖剧情里 `Attack(lichKing)` → **逃亡 gossip 不能带 until**。
- `summoned repeat=1` 永不完成；不带 until 时没怪就跳到后面；带 hold 会在其它条目完成后被当作闲置点。
- boss 条目：活着但不可打时在 hold 等，45 s 后走向条目坐标或前方同层节点（DRA:459–490）→ 大厅营地前 60 码不放节点，防带出 70.5 码复位圈。
- `Playerbots.EmulateAreaTriggers = 1`（运行配置 1636 行）：bot 进 AT 盒时像客户端一样发一次 CMSG_AREATRIGGER，核心校验。
- 场景 `KillOnBossState = 2` 可表达"逃亡完成"（Scenario.cpp:684–690，AttemptObserver.cpp:1129–1155）。

## 流程与完成信号

| 步骤 | 信号 |
|---|---|
| 进本 → Jaina 37221 第 19 s 挂 gossip | NPC 标志 |
| gossip 菜单 11031 action 1001（需任务 24710）→ 联盟剧情约 224 s → 第 1 波 | GetData(8)=1 |
| 1–4 波 → Falric → 60 s → 6–9 波 → Marwyn；150 s 硬计时；出圈 70.5 码 / 全灭复位；全员活着在 40 码内 15 s 自动重开 | BossState 0/1 = DONE |
| Marwyn 死 → 开门 197341、将军现身 | — |
| 将军 1972019（30 码 evade） | 将军死亡 |
| 进 AT 5605（盒心 5539.65,2247.05,733.01）→ 约 21 s 后领袖 36955 挂 gossip | NPC 标志 |
| gossip 36955 → 逃亡（BossState 2 = 1）→ 4 面冰墙 | BossState 2 = DONE |

## 草稿

```
node 0   5239.0 1932.6 707.7     # entrance
node 23  5258.0 1946.0 707.7     # short of Jaina's SpawnPos
node 38  5264.6 1959.4 707.7     # front door 201976
node 83  5296.0 1992.0 709.3     # hall camp, 19.8 yd from CenterPos
node 175 5358.96 2058.75 707.72  # door 197341, 91.8 yd from camp
node 207 5381.7 2081.3 708.3
node 226 5395.0 2095.0 707.7
node 255 5413.9 2116.5 707.7     # General home
node 290 5438.7 2141.8 708.3
node 322 5460.5 2165.2 708.3
node 338 5471.4 2176.9 708.5
node 372 5493.2 2200.3 720.9
node 406 5515.1 2223.7 733.6
node 413 5520.0 2229.0 733.0
node 440 5539.65 2247.05 733.01  # AT 5605
node 479 5576.8 2235.55 733.01   # LeaderEscapePos
gossip 30 5263.22 1950.96 707.70 entry=37221 menu=1 option=1001
summoned 83 5309.46 2006.48 709.3 radius=70 repeat=1 entry=38172,38173,38175,38176,38177,38567
boss 84 5296.0 1992.0 709.3 entry=38112 spawns=1971983 hold=5296.0,1992.0,709.3
boss 85 5296.0 1992.0 709.3 entry=38113 spawns=1971984 hold=5296.0,1992.0,709.3
boss 255 5413.92 2116.50 707.70 entry=36723 spawns=1972019
wait 440 5539.65 2247.05 733.01 ms=25000
gossip 479 5576.81 2235.55 733.01 entry=36955 menu=1 option=0
```

逃亡阶段靠现有 `hor escape keep up`；巫妖王已从 attackers 排除（AttackersValue.cpp:170）。

## 缺口（按出现可能排序）

1. 路线卡死看门狗：480 s 无路线进度且坦克位移 <20 码 → 中止（raidtest AttemptRunner.cpp:1558、1593–1607）。剧情 224 s + 大厅约 12 分钟在同一片地方，可能误判。修法：把 BossState / GetData(8) 变化算进度。
2. boss 等待 45 s 超时前走，可能带出复位圈（见上）。
3. 阵营写死联盟 entry。
4. gossip 不调 OnGossipHello，不核对脚本菜单；bot 已交 24710，暂不影响。
5. 逃亡失败不可重来（整本一次 attempt，接受）。
6. 逃亡前 GroupReady 只要求法力 ≥40%。
