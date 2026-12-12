---
name: dungeon-run
description: Push a full dungeon run (mod-raidtest full-run scenario, all-bot group) toward stable kills in the wow335 project. Use when starting or continuing work on a dungeon's full run, deciding what to fix next, investigating wipes or stalls, preparing or analysing a five-run batch, or when the user asks "进度怎么样" / "下一步做什么" for a dungeon run.
---

# 整本推进循环

目标：mod-playerbots 在正常规则下稳定通关整本；mod-raidtest 只编排和观察。先读 `docs/START-HERE.md` 和该副本的 boss 台账。
细节流程见 `docs/testing/WORKFLOW.md`，历史坑见 `docs/testing/LESSONS.md`；本文件只写整本循环和硬约束。
**定位问题的思路见 `docs/testing/PLAYBOOK.md`**：死亡分类 → 真人怎么打 → 回放页（看不出来先补可视化）→ 服务端源码换算成数字 → 数据核对 → 最小改动。

## 硬约束（每条都踩过）

- **编译要先征得同意**（增量 worldserver 目标）。不改装备、作弊、难度、补给；不预清 NPC；不同步上游；不应用归档补丁。
- **一次只改一个变量，每批至少 5 场**。整本击杀率每批在 2/5–4/5 间波动，单看整本成绩判断不了一个改动；用改动所在段的指标判断。
- **12:00 每日重置已关掉**（2026-12-08）：本机有标记文件 `azerothcore-wotlk/env/dist/etc/no-daily-instance-reset` 时，`scripts/restart_realm.sh` / `restart_world.sh` 启动前把 `instance_reset.resettime` 推后一年，跑批不用再避开中午。默认不关（正式部署安全），启动输出 `daily instance reset kept` 说明标记缺了，`touch` 一下再重启。前提是 realm 由这两个脚本重启过；只能停服时改（运行中改，内存里已排好的那次照样触发）。跑批脚本的重置余量预检读的就是这个值，会自动通过。中午整队被传出副本时，先查该 realm 的 `instance_reset` 是不是还在当天。自己起 worldserver、不经过这两个脚本的跑批 `run.py` 要自己做同样两步（UPDATE + `AC_RATE_INSTANCE_RESET_TIME=365`），紫罗兰监狱 `vh_keeperback2` 之后的 `run.py` 已带。
- **会睡眠的机器要防睡眠**：my-mac 合盖或用电池会进入睡眠，冻结服务器，跑批用 `caffeinate -ims`；home-mbp 不睡，不用。
- **查库只读**：用只读账号 `codex_ro`（defaults 文件放私有临时目录，批后删除）；没有它的机器只跑 SELECT。
- **提交只在本地**；推送、合并 main 只在用户明确要求时做（fork 走 SSH remote `mine`/`origin`）。合并时不切到 main 检出，用 `git push <remote> HEAD:main` + `git branch -f main HEAD`，避免改文件时间触发全量重编。提交说明末尾带 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`。
- **不整批提交混合工作区**：只提交自己的 hunk（见下文"提交"）；做不到就留补丁文件并如实说明。
- **路线文件和配置是批次的冻结输入**：批次运行中不能改；8 个 realm 的 `playerbots.conf` 都链接到 `env/dist/etc/modules/playerbots.conf`，改一处全生效，批后要还原。

## 循环

### 0. 先看全局，再挑问题（不要追"上一场怎么死的"）

```bash
R=azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/<map>-<name>.route
python3 tools/runlab/segments.py  --route $R <所有整本批次目录>      # 团灭落在哪一段、连带拉怪
python3 tools/runlab/anomalies.py --route $R <批次目录>...           # 治疗停在脱战引擎、坦克没人奶、卡住等
python3 tools/runlab/routecheck.py --route $R --map <id> --defaults <ro.cnf>  # 新副本开跑前必跑
```

- 按"团灭占比"排优先级，不按最近一场。HoS 曾经连修三天别处，最大问题（Tribunal 44% 的团灭）一直没碰；pack 202/204 连带拉怪存在了 11 天，直到跨批次统计才被发现。
- 体检标记是风险，不是结论：要和 `segments.py` 的团灭分布对上才值得修。

### 1. 查清机制

- 拉出事件时间线（`realmN/events.tsv.gz`：t、type、src、dst、spell、src_entry、amount、extra；state 行有 resource、pos、heal_actions、heal_strategies、tank_actions、team_stage、creature_engage、combat_holder、route_progress）。
- **任何"X 与死亡有关"的结论都要和基准比**：Tribunal 里牧师有 46% 的战斗时间停在脱战引擎，看起来像死因；但首次死亡前 10 s 的占比是 48%，队友挨打时的基准是 49%，二者没有关联。
- 先想真人怎么打（站位、拉法、击杀顺序、节奏、等什么信号），再看代码（PLAYBOOK 第 1 节）。想不清就查攻略（Wowhead、Warcraft Wiki、Icy Veins、NGA，见 PLAYBOOK 第 1 节"查攻略"），但数值和规则一律以服务端脚本、Spell.dbc、核心源码为准；攻略没有的写明"按机制推断"。
- **每次团灭先倒推首个死者，再做聚合**：`python3 tools/runlab/wipe_trace.py <realmN> --names <ro.cnf>`（`--at 秒` 指定某次死亡），回答三件事：谁走向了谁（间距被谁拉近）、伤害是 TARGETED 还是 SPLASH、坦克那几秒执行了什么动作；再按 1 秒步进看回放崩盘前 15 秒的移动。先查我们自己的站位/移动规则有没有把人送进伤害范围，再查仇恨和输出。非坦克承伤要分"怪在打他"和"溅射/AoE"两类统计，只按怪的目标统计会漏掉顺劈（HoR 2026-12-10：三个改动白做，用户看回放才发现是坦克 keep up 往回走，把憎恶带到牧师身上）。
- 拿不准原因、或连续两个改动都撤回时，起一个子 agent 做独立判读：只给 `wipe_trace.py` 输出和回放地址，不给自己的假设。
- **少见的团灭先扫全部批次找前兆**（PLAYBOOK 第 0 节）：同一现象多数时候不致命，列出全部出现次数和条件才看得出规律。boss 战中突然回血先看 `anomalies.py` 的 `creature_evade`（核心判"够不着"，映像大厅曾为此团灭）。
- 源码看不出走哪条分支，就在核心加按 entry 过滤的临时诊断日志跑一批取证，再撤掉（PLAYBOOK 第 3 节）。
- **每次死亡和团灭都自己开回放页看**（`tools/runlab/replay.py`，chrome-devtools 截图）；回放上看不出原因，先补采样或页面，记进 PLAYBOOK 末尾的待补清单。
- **读服务端源码把机制换算成数字**：副本脚本的刷怪调度、怪的 AI 和 `smart_scripts`、核心的仇恨半径/选目标/复活/反射规则、DBC 字段；换算后先用历史数据核对再写代码（PLAYBOOK 第 3 节）。
- 视线用 `.raidtest los` 两遍法（先取地面高度，再用实测地面高度量视线）；空闲 realm 用 `scripts/restart_realm.sh N`，测完 `server exit`。静态探针看不到游戏物件。

### 2. 选最小的改法

优先级：路线/配置（不编译）> 模块代码 > 核心。
- 同一修法已经有另一个 boss 专用的副本 → 该在共享层修（例：Tribunal 和 Krystallus 各有一份"治疗走向坦克"）。
- 服务端脚本缺陷在核心修，不在 bot 侧绕。
- 新的站位或等待规则，逐条对照领队和其他层的等待条件（GROUP_RANGE 35 码、集合点 +stay、follow、拉怪状态），并想清触发窗口的开始和结束；vh_spawnclear 就是两层互等撤回的。
- 改路线数值先用历史数据核对：`pull=` 是边缘距离（GetDistance），技能射程按中心算（圣骑士约 29.5 码）。差点把 pack 202 改成永远拉不到的 `pull=28`。

### 3. 编译（征得同意后）

```bash
cd azerothcore-wotlk && SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk CCACHE_DISABLE=1 MTHREADS=4 \
  nice -n 10 cmake --build var/build/obj --target worldserver -j4
cp var/build/obj/src/server/apps/worldserver var/bin/<ws-名字>; shasum -a 256 var/bin/<ws-名字>
```

看日志里的 `error:`，不要只看退出码。

### 4. 跑一批

- 复制上一批的 `run.py` 到新证据目录，只改：首行说明、`BINARY` 与其 sha 断言、私有目录前缀；有意改动的冻结输入要显式放行并断言只改了预期的行。未提交的核心改动（修复或诊断）列进 `CORE_DIFF_FILES`/`CORE_DIFF_SHA`，否则预检拒跑。`Server.log`（核心诊断写在这里）随批归档为 `realmN/Server.txt.gz`，下次启动会覆盖原文件。最新模板：`docs/investigations/regress-2026-12-11/run.py`（`--plan "1:vh,2:uk"` 每个 realm 跑一本）。
- `mktemp -d /private/tmp/<前缀>-XXXXXXXX` 放 `mysql-ro.cnf`；写 `before-state.json`（授权、私有目录、基线）和 `PLAN.md`（依据、改动、指标、风险）。
- `python3 run.py` 预检 → `( nohup caffeinate -ims python3 -u run.py --run > run.log 2>&1 & )`（不睡眠的机器去掉 caffeinate）→ 后台等全部 lane 的 `CLOSED` 或 `Traceback`（lane 数以 run.py 为准，现在多为 8 个）。

### 5. 收尾

- 对新批次和上一批各跑一次 `segments.py`、`anomalies.py`，比较改动所在段的指标；写 `FINDINGS.md`（含没验证到的部分）；在 `START-HERE.md` 加一行；删除私有目录；还原临时改过的配置。
- 指标除了中位数还要看尾部和时长（落后多远、持续多久）；改动变差就撤回，补丁和失败原因留在证据目录。
- 汇报时说清：整本成绩、改动段指标、每次死亡的回放结论、和改动无关的团灭在哪、哪些没验证。

### 6. 提交（征得同意后）

- 只提交自己的改动：从混合工作区抽出自己的 hunk，`git apply --cached` 到暂存区再提交。抽法：以上一批归档的 `playerbots-full.diff` 重建"改动前"版本，对比得到增量。
- 增量依赖未提交代码、套不上 HEAD 时，不要连带提交：把补丁存进证据目录，告诉用户。
