# 项目接手

更新：2026-12-04。目标：英雄五人本整本稳定通关（ilvl 200 档，全 bot）。mod-playerbots 按正常规则决策，mod-raidtest 只编排/观察。

## 代码基线（四库均已提交并合入主干，未推送）

| 库 | 主干 | HEAD | 说明 |
|---|---|---|---|
| 管理库 | `main` | 见 `git log` | 文档、证据、`tools/runlab/`（segments / routecheck / anomalies / replay） |
| core | `main` | `3be23f8db` | MovePoint 可带预计算路径 |
| mod-playerbots | `main` | `6881781e` | HoS 累计改动 `49df5c76`、拉怪射程余量 `18d5bc22`、魔枢/HoL 路线 |
| mod-raidtest | `dev` | `6d24d21` | Tribunal/Krystallus 观测 trace |

二进制 `azerothcore-wotlk/var/bin/ws-pullmargin-1117` = 上表 C++（路线是数据文件，运行时读取）。编译需 `SDKROOT=MacOSX26.sdk CCACHE_DISABLE=1`，须先征得同意。分支状态见 [testing/WORKFLOW.md](testing/WORKFLOW.md)。

## 各本当前结果（原入口五槽整本；HoS 为 11-16 的 T1 构建，其余为 ws-pullmargin-1117）

| 副本 | 最近一批 | 主要剩余 | 记录 |
|---|---|---|---|
| 岩石大厅 | T1 4/5（11-16；11-14–16 共 17 批 2/5–5/5） | Tribunal 护卫先杀法师 | [HoS](testing/bosses/heroic-hos-run/README.md) |
| 魔枢 | **4/5、0 团灭**（nexus644-1120） | 入口 Azure Magus 缠住牧师卡死 1/20；pack 407 远程怪来回（无害） | [魔枢](testing/bosses/heroic-nexus-run/README.md) |
| 闪电大厅 | 2/5（hol1230-1204；之前三批各 3/5） | pack 627 拉怪点无视线等满 120 s 后连带 655；1230 先锋 Charge 击退坦克进 1249 | [HoL](testing/bosses/heroic-hol-run/README.md) |
| 艾卓-尼鲁布 | 5/5（pullmargin-an-1118） | — | [AN](testing/bosses/heroic-an-run/README.md) |
| 灵魂洪炉 | 5/5（pullmargin-fos-1118） | — | [FoS](testing/bosses/heroic-fos-run/README.md) |
| 乌特加德之巅 | 4/5（pullmargin-up-1118） | — | [UP](testing/bosses/heroic-up-run/README.md) |

证据目录：`docs/investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/<批次>/`（FINDINGS.md、run.py、realmN/events.tsv.gz；逐动作日志 `*.txt.gz` 只在本机）。五本回归与拉怪射程：[regress-1117](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/regress-1117-FINDINGS.md)。

## 2026-12-05 借鉴 mod-dungeon-clear

- 阶段 0 已完成：`tools/runlab/oracles.py`、`routecheck.py --estimate`。结论见 [stage0 FINDINGS](investigations/dungeon-clear-stage0-2026-12-05/FINDINGS.md)：P1"输出等坦克"否决；Tribunal 慢接手主因是坦克还在打上一波。
- 阶段 3：raidtest 无进展判据（300 s，内容信号）已提交 raidtest dev `770185a`（未推送）。魔枢 5 场 3/5，零误报，抓到 1 次 Keristrasza 卡住，比位移判据早约 4.5 分钟。见 [nexus-noprogress-1205](investigations/dungeon-clear-stage0-2026-12-05/nexus-noprogress-1205/FINDINGS.md)。
- 2026-12-06 第 9 节第 1 项（营地余量）：`routecheck.py` 新增 `CAMP` 检查（默认 30 码）。HoL 1160 改在南边走廊拉、hold 放进走廊（`hold=1072,-245 pull=26 from=1072,-226`），100 ms 8/8 击杀；1165 被连进来 0/8（原 6/7），1205 0/8。见 [camp-margin](investigations/camp-margin-2026-12-06/FINDINGS.md)。路线已提交 playerbots `f26850f2`（未推送）。
- Tribunal 换目标慢的根因：没有主人的 bot 战斗中 tick 为 500 ms（真人带 bot 为 100 ms），见 stage0 FINDINGS 第 6 节。`Playerbots.DynamicReactDelay = 0`（250 ms）在 HoS 试了 5 场，同时段对照 3 场：tick 640 → 390 ms，Tribunal 慢接手 35% → 25%，击杀 4/5 对 2/3。12-06 又补了 HoS、HoL、AK 各一批（同时段对照）。合计处理组 16/20、对照组 8/12，未见退化，团灭都在已知问题段。12-06 用户同意后，测试环境 `env/dist/etc/modules/playerbots.conf` 已改为 `DynamicReactDelay = 0`（8 个 realm 共用；该文件不在任何库里），之后的各副本基线都按 250 ms 计，见 stage0 FINDINGS 第 7 节。100 ms（新配置项 `Playerbots.CombatReactDelayWithoutMaster`，playerbots 本地提交 7f24a011）HoS 一批：tick 388 → 238 ms，处理组 5/5 对同时段 2/3；Tribunal ≥1 s 慢接手不变，≥3 s 7% → 2%，怪打非坦克 −22%（对合并的 250 ms 组）；HoL/AK 未回归，未改默认。见 `hos-react100-1206/FINDINGS.md`。
- 2026-12-06 上游同步（三库 `sync/2026-12`，未合并 main、未推送；二进制 `ws-sync-orm-1206`，含恢复的 Ormorok 尖刺触发器）后基线，每批 8 场：HoS 8/8、AK 7/8、HoL 4/8、魔枢 8/8；HoL 退化来自上游 a415f8d4d（怪物呼救半径改中心到中心，1165 不再被带来、改为走近拉到并连进 1205）。同二进制 100 ms：HoL 8/8、AK 8/8（合计 16/16 对 250 ms 11/16，p≈0.022），测试环境已改 `CombatReactDelayWithoutMaster = 100`，之后基线按 100 ms 计。见 `docs/investigations/sync-baseline-2026-12-06/FINDINGS.md`。

- 2026-12-07 home-mbp 英雄紫罗兰监狱整本（heroic-vh-run-h5g）：基线 1 次击杀 → Cyanigosa 近战直接打、Xevozz 东侧打、门口优先、空场在开着的传送门旁等，vh_portal 8/8、确认批 vh_portal2 7/8、vh_ghost 7/8（同输入，合计 22/24；剩余：Keeper 小怪刷出秒杀、破门后不会重新对话）。playerbots `mymac/vh-wave` 已本地提交 `bf742070`（未推送）。12-08 在其上加治疗远程离门、GroupReady 看完所有队员且首领战中不等死人、Sinclari 重新对话、坦克先上、拉怪结束修正（目标打别人或拉回点超过 50 码且已进战斗）：vh_pullend2 8/8 + 确认批 vh_pullend2b 8/8（16/16，7 次死亡），已本地提交 `514440e3`（未推送）；12-08 离门等候点允许楼梯、坦克站门上时选离自己最近（vh_stairs 8/8 0 死 + vh_stairs2 7/8，本地提交 `dc29567f`）；GroupReady 与 PullTriggers 是共享层，合并前要跨副本回归。见 [vh-wave](investigations/vh-wave-2026-12-07/vh_portal2/FINDINGS.md)、[pullend2](investigations/vh-wave-2026-12-07/vh_pullend2/FINDINGS.md)。12-08 续：首领战中只要全队脱战就能复活（核心 Spell.cpp，[vh_rez](investigations/vh-wave-2026-12-07/vh_rez/FINDINGS.md) 8/8）；坦克回到仍站在门上的守门怪旁（VHTriggers，[vh_keeperback](investigations/vh-wave-2026-12-07/vh_keeperback/FINDINGS.md)+2 16/16、3 死）；领队等门时放开中场集合点（DungeonRunActions `7df652a6`，[vh_awaitfollow](investigations/vh-wave-2026-12-07/vh_awaitfollow/FINDINGS.md) 8/8）；不对开反射的目标施法、读条中目标开反射就打断（PlayerbotAI `5c81827b`，[vh_reflect2](investigations/vh-wave-2026-12-07/vh_reflect2/FINDINGS.md) 8/8 0 死，反射施法 76→5）；离门 25 码方案（[vh_spawnclear](investigations/vh-wave-2026-12-07/vh_spawnclear/FINDINGS.md) 7/8、13 死，坦克等人与队员等刷怪互相卡住）已撤回，补丁留在该目录。以上已合并 main 并推送；复活、反射、等门跟随是共享层，尚未跨副本回归。剩余：门口刚刷的怪秒人（仇恨半径 20 码，见 vh_spawnclear 的下一步）。

- 2026-12-08 home-mbp 英雄萨隆矿坑整本（heroic-pos-run-h5g）：基线 0/8（第二波伏击坦克 9–27 s 先死）→ **pos_kill 8/8**（死亡 0–2）。三处改动：输出职业先杀 Wrathbone Coldwraith（触发 + ColdwraithMultiplier 压 dps assist/群攻，单有触发会逐 tick 互抢目标），路线 `wait 1662` 站进 Tyrannus 开场触发器 5633，场景改 `KillOnInstanceData = 2:3`（PoS 副本不设 boss state）。playerbots `mymac/pos` 72d34a7e/2fcee0ec、raidtest `mymac/pos` 5bab135（未合并、未推送）。见 [pos-run-2026-12-08](investigations/pos-run-2026-12-08/pos_kill/FINDINGS.md)。
- 2026-12-09 home-mbp 萨隆矿坑夜间推进：pos_kill 8/8（死亡 0–2）→ **pos_hold + pos_cand 15/16 击杀、8/16 零死亡、其余击杀各死 1 人**。第二波伏击（路线两半前各等冷却、防骑不开复仇之怒、戒律给坦克痛苦压制）、Garfrost（全员躲岩石、深度冻结保命）、Ick 新星 22 码、Tyrannus（只打 boss、远程避开将军的 Fallen Warrior 通道）、第一波伏击掉队怪条目、隧道 pack 1330 集合点。自写 Icy Blast 出圈两版都比默认 avoid aoe 差，已撤。剩余死亡：Rimefang（Hoarfrost+冰面）、深度冻结（萨满）、Tyrannus 段偶发 FW。playerbots `mymac/pos` d9642dcb..42f850ca（含 4 个共享层提交，待跨副本回归；未合并、未推送）。见 [pos_cand](investigations/pos-run-2026-12-08/pos_cand/FINDINGS.md)。

## 下一步（待用户定）

1. HoL pack 627：拉怪点 (1349.2,-210) 在坡下看不见怪，需开服用 `.raidtest los` 在坡上找有视线、离 627 >20 码的点。
2. HoL pack 1230：查 Charge 58619 的击退方向/距离再定路线（只读）。
3. 魔枢 Magus 入口卡死：需在 DungeonRunActions.cpp fighting/holder 分支加 trace（要编译）。

## 规则

- 一次一个变量，每批至少 5 场；12:00 每日重置在测试机上由重启脚本关掉（需要本机有标记文件 `azerothcore-wotlk/env/dist/etc/no-daily-instance-reset`，脚本启动前把 `instance_reset` 推后一年；没有标记就照常重置，启动输出会提示；重置钟点 2026-12-08 起改为北京时间 04:00，`Instance.ResetTimeHour = 20`，按 UTC 计）；Mac 插电开盖（电池上 caffeinate 无效），跑时监控电源。
- 不改装备/作弊/难度/补给，不预清 NPC，不同步上游；编译、推送须征得同意。
- 查库只用只读账号 codex_ro，cnf 放 /private/tmp 私有目录，用完删除。
- 批次分析：`python3 tools/runlab/segments.py --route <route> <批次目录>`；单场回放 `tools/runlab/replay.py`。

[11-14 HoS 交接](testing/HANDOVER-2026-11-14-HOS.md) · [上一版入口（HoS D1–V1 批次表）](testing/archive/START-HERE-2026-11-14-hos-batches.md) · [Boss 台账](testing/BOSS-LEDGER.md) · [测试文档规则](testing/README.md)
