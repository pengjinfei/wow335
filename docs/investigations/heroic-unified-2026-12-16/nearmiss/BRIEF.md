# 近危倒推 · 给只读调查者的说明

背景：全 bot 五人队（防骑坦克、戒律牧、刺杀贼、火法、元素萨）在 3.3.5 AzerothCore 上跑英雄五人本整本，mod-playerbots 决策。
这是一轮**冻结版本的基线筛查**，你的任务是只读地查清指定的低血量或跳怪事件：到底发生了什么，真人会怎么做，bot 差在哪。
不要提出或实施修复，不要猜；每个结论都要带证据（事件行的时刻、日志行、源码位置）。查不清就写"未查清"和卡在哪。

## 硬约束

- **只读。** 不改任何源码、路线、配置；不启动或停止任何 worldserver；不编译；数据库只跑 SELECT。机器上可能正有批次在跑，别占满 CPU。
- 只在 `docs/investigations/heroic-unified-2026-12-16/nearmiss/` 下写你自己的结果文件，别动其它文件。
- 用中文写。坐标、时刻、法术号、entry 写具体数字。

## 数据在哪

- 批次数据：`/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/<批次>/realm<N>/`
  - `events.tsv.gz`：8 列制表符分隔 `t_ms  type  src  dst  spell  entry  amount  extra`
    - `damage`：成员打怪时 src=成员 guid、entry=0；怪打成员时 src=怪 guid、entry=怪 entry、spell=0 表示近战
    - `spell`：施法（`cast:cast_ms=...`）；`death`：src=死者
    - `state` 行看 extra 前缀：`pos:x,y,z`（成员每秒位置）、`resource:hp=a/b power=...`（amount 列是地图号）、
      `unit:pos=... hp=... combat=... casting=...`（怪每秒采样，dst=它当前目标）、`tank_state:... victim= select=`（坦克，dst=选中目标）、
      `heal:receiver_hp=...`（amount=治疗量）、`aura:on/off`、`creature_engage:victim=... victim_dist=...`、
      `team_stage:fighting|out_of_combat alive=n/5`、`route_progress:along=N pos=...`、`cast_cancel:`、`creature_evade:`、`heal_actions:`/`tank_actions:`
    - 坦克 guid = 第一条 `tank_state` 的 src；成员 guid = 有 `resource:` 行的 src；`rosters/` 下有阵容
  - `Playerbots.txt.gz`：bot 引擎日志（无时间戳）。领队的路线日志以 `dungeon-run bot=` 开头；每个 bot 每 tick 有 `T:`触发、`A:动作 - OK/FAILED/USELESS`
  - `terminal.json`：场景名和结局
- 已有的低血量清单：`nearmiss/dips-r1-r5.txt`（批次 realm 成员guid 起止秒 最低血量% 前 5 秒伤害来源 `entry/spell`）
- 路线文件：`azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/<地图号>-*.route`（`pack/boss/summoned/node` 行，`along` 是路程码数，`hold=`集合点、`from=`拉怪点、`fight=`坦克打怪点、`pull=`、`stay=`）
- bot 副本策略源码：`azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/<副本>/`；共享层 `src/Ai/Base/`、`src/Ai/Class/`
- 服务端机制（数值以它为准）：副本脚本 `azerothcore-wotlk/src/server/scripts/Northrend/...`；法术 `data/world/dbc/Spell.dbc`（WDBC，3.3.5 列号：Effect 71–73、ImplicitTargetA 86–88、RadiusIndex 92–94、CastingTimeIndex 28、名称 136）
- 只读数据库（怪名、`smart_scripts`、`creature_template`）：
  `/opt/homebrew/opt/mysql@8.4/bin/mysql --defaults-extra-file=/private/tmp/heroic-ro-gBiLXaL7/mysql-ro.cnf --protocol=TCP --host=127.0.0.1 --port=3306 acore_world -e "SELECT ..."`
- 回放页（要看站位时用）：在仓库根 `/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216` 下
  `python3 tools/runlab/replay.py <realm 目录> --names /private/tmp/heroic-ro-gBiLXaL7/mysql-ro.cnf -o <你的输出>.html`，
  再用无头 Chrome 截图：`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir=<临时目录> --enable-unsafe-swiftshader --use-angle=swiftshader --window-size=1700,1000 --virtual-time-budget=20000 --screenshot=<out>.png "file://<html>#t=<秒>"`，然后读 png。html 和 png 放 `/private/tmp/claude-501/s/691436277519/scratchpad/` 下你自己的子目录，不要放进仓库。
- 参考脚本（可照着写自己的 awk/python）：同目录上一级的 `tauntgap.py`、`firstcontact.py`、`ak245.py`

## 每个事件要交的东西

写进你的结果文件，每个事件一节：

1. **发生了什么**：按时间列出关键几行（谁在哪、谁打谁、坦克选中谁、治疗给了谁、谁在读什么条），10–20 行以内。
2. **三行对照**：真人在这里怎么做（注明是按服务端机制推断还是有攻略出处）／bot 实际怎么做／差在哪。
3. **因果链**：`症状 ← 直接原因 ← … ← 第一个和真人做法不同的环节`，每一环带证据。
4. **是不是每场都这样**：在同一副本的其它场次里数同一现象出现几次（给出你数的命令或方法和结果）。只在一场出现也要写明。
5. **没查清的**。

最后回复我一段不超过 400 字的摘要：每个事件一句话的第一偏离，加上出现次数。不要在回复里重复文件内容。
