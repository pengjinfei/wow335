# 英雄五人本交接 · 第 61 轮已收批 · 2026-12-23

**停在分析完成、下一轮未开。** 三机北京时间 11:16 核对空闲。没有待续跑的链，没有待合入的修复补丁。用户准备开新会话，等用户继续后再改代码、编译或开批。先查 **H5-60 岩石大厅法庭漏接冲锋**，再查 H5-58 替补治疗与 H5-57 魔环牧师走进近战。第 61 轮有一次团灭，当前版本还没有通过全量验收。

## 开工位置

本机默认打开的 wow335 是旧工作树，分支 hos-2026-12-14，里面有其他未提交改动。**管理工作进入 .heroic-1216**，其中 azerothcore-wotlk 和 data 是指向原目录的链接。以下命令只读，在本机 zsh 中使用。本文链接相对于管理工作树根目录。

```bash
R=/Users/nowcoder/IdeaProjects/github/wow335
M="$R/.heroic-1216"
C="$R/azerothcore-wotlk"
P="$C/modules/mod-playerbots"
T="$C/modules/mod-raidtest"
E="$M/docs/investigations/heroic-unified-2026-12-16"
D="$R-data/investigations/heroic-unified-2026-12-16"
cd "$M" || exit 1
head -n 12 docs/START-HERE.md
for repo in "$M" "$C" "$P" "$T"; do
  git -C "$repo" status -sb | head -n 8
  git -C "$repo" log -1 --oneline
done
```

接着看 [AGENTS.md](AGENTS.md)、[台账](docs/testing/BOSS-LEDGER.md)、[缺陷清单](docs/testing/HEROIC-5P-BUGS.md)、[法庭记录](docs/testing/bosses/heroic-hos-tribunal/README.md)、[排查方法](docs/testing/PLAYBOOK.md)和[整本流程](.claude/skills/dungeon-run/SKILL.md)。缺陷编号 H5-01 至 H5-60 包括历史项和观察项，不能按 60 个未修问题理解。

| 仓库 | 已核对的基线 | 工作区边界 |
|---|---|---|
| 管理库 M | a9ce9cb1 为第 61 轮结论，其后为本次交接文档 | 分支 heroic-regress-2026-12-16。保留旧批次镜像和未跟踪目录，只暂存本次文件 |
| 核心 C | 88887664e | 两台 Mac 同上分支。WSL 在 main，保持不动。本机 pmon_total.json、sync.sh、sync.since 原样保留 |
| playerbots P | fa831435 | 三机同一开发分支 heroic-regress-2026-12-16，工作区干净。临时 heroic-ring-57 工作树同一提交，不依赖临时目录 |
| raidtest T | 9e1bd8d | Mac 同开发分支，WSL 为 dev。只负责测试编排和观测 |

无上游同步、推送或合并 main。三机当前使用各自的 `var/bin/ws-m60-1223`，编译时 playerbots 为 435eed7d。之后 b31e0493 和 fa831435 只分别改 599、604 路线各一行 hold，沿用同一二进制。魔环单撤对照已恢复，578 是新落点。检查用 `git -C "$P" diff --stat 435eed7d..fa831435`。后续 C++ 改动需重新增量编译，不能沿用这次的二进制哈希。

## 已经验证到哪一步

| 轮次 | 结果 | 代码与边界 |
|---|---|---|
| [58 全量](docs/investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round58.md) | 16 本 66/66，63 场零死亡，3 人次死亡 | 0e27a295，最后一次通过全量。验收要求全通、无中止团灭、至少 63 场零死亡 |
| [59 专项](docs/investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round59.md) | 20/22，17 场零死亡通关，3 人次死亡、2 次中止 | f1832e90 拉怪与巡逻、4528a895 魔环恢复、4b537d75 法庭和碎裂、bd73e0d7 红龙技能返回值 |
| [60 专项及单撤](docs/investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round60.md) | 22/22，21 场零死亡，魔环一场四死。另 8 场旧落点对照零死亡 | ec6cc7b2 艾卓落水 30 人无回升，435eed7d 城堡六场零闪避。43281fe5 魔环新落点奥爆受伤 0/45，对照 9/40。保留新点，战后冰伤未达标 |
| [61 专项](docs/investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round61.md) | 7/8，七场零死亡，法庭一场五人团灭 | 古达克 1030 四场坦克先接，岩石大厅 504 与首领 549 四场未连拉。只验证接怪位置，未解决共享跟随、碎裂引导和治疗补位 |

[八轮同分配对照](docs/investigations/heroic-unified-2026-12-16/fix31/TREND.md)回答用户为什么死亡变多。前后各 264 场，死亡场次 8 到 14，死亡人次 13 到 19，通关 258 到 263。净增六人次中岩石大厅占五人次。前后各有一次古达克团灭。第 59 轮起是定向专项，分母不同。第 60、61 轮九次死亡集中于两场，都是牧师先倒，首死原因不同。尚无证据说明所有副本都在退化。

## 新会话第一件事

1. **H5-60。** 先打开 `$D/hcamp61/replay/hcamp61-realm3.html#t=1836` 和同批 DEATHS.md。run 100657。不要只看团灭面板，牧师 1839.344 秒先死，盗贼 1887.493 秒才倒。事件表毫秒与探针 app_ms 分开对时。TribunalTaunt.txt.gz 的 app_ms=1846750，#325、326、327 均追牧师，距骑士 4.17 码、距牧师中心 27.983 码，牧师可见。正义防御检查 strict_result=255 为可施法，冷却为零，候选恰三只，均被 outside_melee 过滤。#325 约 296 毫秒后冲锋，骑士稍后把正义防御交给盗贼。TribunalCleave.txt.gz 证实 #326 对骑士顺劈跳到牧师 7280，734 毫秒后 #325 对牧师顺劈 7273。
2. **先用历史反例筛方案。** 看 `$P/src/Ai/Class/Paladin/Actions/PaladinActions.cpp` 的 CanTauntApproachingProtector、TraceRighteousDefensePrehit 和 outside_melee，再看 `src/Ai/Dungeon/HoS/HoSTriggers.cpp` 中的接怪与顺劈判断。真人会趁怪经过身边时接住追治疗的漏怪，避免回追把顺劈带入后排。42 场中 214 只满足多怪候选，只有 38 只同时有冲向牧师的记录，这个交集尚未核对先后。先对齐选人、奉献首伤、冲锋和后续嘲讽需求，区分能自行接稳与即将越过坦克的情况。保留另一坦克、射程、视线、三目标及冷却约束。不要只看“锁远怪”归零，本轮 0/43 仍团灭。尚未改此处。
3. **H5-58。** 查看 `src/Ai/Base/Trigger/HealthTriggers.cpp` 的 PartyNeedsOffhealTrigger 和 UKStrategy。该通用触发器只在城堡注册，艾卓另有逻辑。魔环牧师死后骑士又撑 21.343 秒无外部治疗，法庭则在 50.036 秒里只收到萨满一次治疗链 3734。核对可施法时间、多人抢读、救坦与自保、主治疗复生后让位。不要直接给所有输出挂常驻治疗。
4. **H5-57。** `$D/hdrop60/replay/hdrop60-realm4.html#t=120`，run 100652。第 381 组牧师走到坦克位置，175 毫秒内承伤 12209。发生在新飞行落点之前。查 `src/Ai/Base/Actions/ReachTargetActions.cpp` 与 MovementActions.cpp。先补实际移动目标、终点、恢复视线和停止时刻的证据。静态地形能看通不等于发令时真能施法。保留矿坑近距被遮挡时的救援能力。
5. **其余风险继续沿原编号跟踪。** 魔环 H5-10 战后留冰，H5-59 入口桥盗贼未见施法仍坠落。古达克 H5-01 蛇坑缺近距巡逻，H5-04、22、26 过桥仍见下层位置。H5-05 达克萨隆旧骷髅未转移根因未定。H5-52 碎裂尚缺免疫与引导样本。不要以四场无死亡销项。

## 只读复核与下轮启动边界

完整数据存本机 D 和 home-mbp 对应的 wow335-data 目录，含死亡表、回放、日志和压缩事件。第 59 至 61 轮共八批，见 `$E/fix31/*.plans`。交接时逐批比对实际 plan、控制脚本哈希、冻结输入数、死亡表、终局和死亡事件，共 60 场。以下只读命令无需连接数据库、启动服务或编译。

```bash
cd "$M" || exit 1
python3 tools/runlab/deathtable.py --check "$D/hcamp61/DEATHS.md"
python3 tools/runlab/deathtable.py --check "$D/hdrop60/DEATHS.md"
cd "$E/fix31" || exit 1
python3 protector.py "$D" hos-history.tsv round59.tsv round61.tsv | cmp - protector61.tsv
python3 pullback.py "$D" hcamp61 | cmp - pullback61.tsv
python3 relief.py "$D" hcamp61 | cmp - relief61.tsv
```

- 本机、home-mbp 各八路 45000–45007，Windows 经 SSH 进入 Ubuntu-24.04 WSL 六路 45000–45005，数据库端口 3316。远端仓库均在 `~/IdeaProjects/github/wow335`。home-mbp 不排映像大厅，WSL 不排魔环。本机跑批保持供电并防睡眠。每次重新查端口、控制进程、四库 HEAD 与工作区，不能凭交接时状态启动。
- 本轮控制脚本和分析代码都在管理库。新轮用新批次名、新计划和对应脚本，沿用 `chain_remote.sh` 先预检再运行的流程。先读 `run_m61.py` 中限定两行路线差异的断言，按下一轮实际改动重设。**第 59 至 61 轮的 inputs.json 中 plan_sha256 沿用 fix30/PLAN-round51.md**，不能当本轮计划摘要。实际分配以 inputs.json 的 plan 和 fix31 中对应 .plans 为准。下一轮指向新计划，不改历史脚本或原始数据。
- 三机的 ws-m60-1223 哈希分别见 ldrop60、hdrop60、wdrop60 的 preflight.json 中 binary_sha256。interrupted_a1 也按各机记录检查，不放宽对新未完成场次的拦截。确认 WOW335_DATA、HEROIC_BINARY_SHA、HEROIC_PRIVATE、HEROIC_INTERRUPTED，以及 WSL 的 HEROIC_REALMS、HEROIC_MYSQL_PORT。临时只读文件可能已清理，只检查可读性，凭据不写进文档、仓库和包。不要依赖旧草稿目录。
- 用户此前允许三机测试和必要的四线程增量 worldserver 编译。执行以最新用户指令为准。冻住运行中的输入，不改装备、作弊、难度、补给或上游。H5-60 涉及共享职业代码，按项目技能先做只读独立审查并记录，再编译。每项改动先写真人做法、机制数字、历史分母、独立计数与反例。优先专项，变差时单撤对照，稳定后再做同分配 66 场。
- 每次死亡或团灭都要自己看回放，补齐死亡表并通过检查。收批更新缺陷清单、各本记录、结论、台账和接手入口，核对退出、配置恢复、数据归档。仅提交可复核阶段结果，默认只在本地开发分支，无明确要求不推送、不合并 main。
