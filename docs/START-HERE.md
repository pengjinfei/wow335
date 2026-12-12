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
| 艾卓-尼鲁布 | **16/16 击杀、0 死亡**（an_narjil + an_narjil2，ws-an-1211o，12-12 home-mbp） | 拾取走不到的尸体时来回（偶发多等 4 分钟） | [AN](investigations/an-run-2026-12-11/FINDINGS.md) |
| 灵魂洪炉 | **16/16 击杀、0 死亡**（fos_k9 b1+b2，`ws-fos-1212t`，12-13 home-mbp；已合并推送） | 盗贼闷棍从不成功（路线 cc=0 绕开）；戒律牧师只刷盾 | [FoS](testing/bosses/heroic-fos-run/README.md)、[fos-run](investigations/fos-run-2026-12-12/FINDINGS.md) |
| 萨隆矿坑 | **16/16 击杀、0 死亡**（pos_lowatk + pos_lowatk2，12-11 home-mbp） | — | [PoS](testing/bosses/heroic-pos/README.md) |
| 乌特加德之巅 | **16/16 击杀、0 死亡**（b18+b19，`ws-up-1212g`，12-12 本机；已合并 main） | 核心已补 47574 左侧冰云目标条件（未跑批）；遗留：狼锁定+远程猎手偶发死人（32 场 3 次）、Gortok 法师没人奶（1 次） | [UP](testing/bosses/heroic-up-run/README.md)、[up-run](investigations/up-run-2026-12-11/FINDINGS.md) |
| 映像大厅（219 档） | **8/8+8/8 零死亡两次**（aj219/aj219b、al219/al219b）；最终二进制 6/6 零死亡（regress r7，12-11） | 逃亡两墙之间顺劈斩打到远程 3–7 次/批（遗留） | [hor-run](investigations/hor-run-2026-12-09/FINDINGS.md) |

证据目录：`docs/investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/<批次>/`（FINDINGS.md、run.py、realmN/events.tsv.gz；逐动作日志 `*.txt.gz` 只在本机）。五本回归与拉怪射程：[regress-1117](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/regress-1117-FINDINGS.md)。

## 2026-12-05 借鉴 mod-dungeon-clear

- 阶段 0 已完成：`tools/runlab/oracles.py`、`routecheck.py --estimate`。结论见 [stage0 FINDINGS](investigations/dungeon-clear-stage0-2026-12-05/FINDINGS.md)：P1"输出等坦克"否决；Tribunal 慢接手主因是坦克还在打上一波。
- 阶段 3：raidtest 无进展判据（300 s，内容信号）已提交 raidtest dev `770185a`（未推送）。魔枢 5 场 3/5，零误报，抓到 1 次 Keristrasza 卡住，比位移判据早约 4.5 分钟。见 [nexus-noprogress-1205](investigations/dungeon-clear-stage0-2026-12-05/nexus-noprogress-1205/FINDINGS.md)。
- 2026-12-06 第 9 节第 1 项（营地余量）：`routecheck.py` 新增 `CAMP` 检查（默认 30 码）。HoL 1160 改在南边走廊拉、hold 放进走廊（`hold=1072,-245 pull=26 from=1072,-226`），100 ms 8/8 击杀；1165 被连进来 0/8（原 6/7），1205 0/8。见 [camp-margin](investigations/camp-margin-2026-12-06/FINDINGS.md)。路线已提交 playerbots `f26850f2`（未推送）。
- Tribunal 换目标慢的根因：没有主人的 bot 战斗中 tick 为 500 ms（真人带 bot 为 100 ms），见 stage0 FINDINGS 第 6 节。`Playerbots.DynamicReactDelay = 0`（250 ms）在 HoS 试了 5 场，同时段对照 3 场：tick 640 → 390 ms，Tribunal 慢接手 35% → 25%，击杀 4/5 对 2/3。12-06 又补了 HoS、HoL、AK 各一批（同时段对照）。合计处理组 16/20、对照组 8/12，未见退化，团灭都在已知问题段。12-06 用户同意后，测试环境 `env/dist/etc/modules/playerbots.conf` 已改为 `DynamicReactDelay = 0`（8 个 realm 共用；该文件不在任何库里），之后的各副本基线都按 250 ms 计，见 stage0 FINDINGS 第 7 节。100 ms（新配置项 `Playerbots.CombatReactDelayWithoutMaster`，playerbots 本地提交 7f24a011）HoS 一批：tick 388 → 238 ms，处理组 5/5 对同时段 2/3；Tribunal ≥1 s 慢接手不变，≥3 s 7% → 2%，怪打非坦克 −22%（对合并的 250 ms 组）；HoL/AK 未回归，未改默认。见 `hos-react100-1206/FINDINGS.md`。
- 2026-12-06 上游同步（三库 `sync/2026-12`，未合并 main、未推送；二进制 `ws-sync-orm-1206`，含恢复的 Ormorok 尖刺触发器）后基线，每批 8 场：HoS 8/8、AK 7/8、HoL 4/8、魔枢 8/8；HoL 退化来自上游 a415f8d4d（怪物呼救半径改中心到中心，1165 不再被带来、改为走近拉到并连进 1205）。同二进制 100 ms：HoL 8/8、AK 8/8（合计 16/16 对 250 ms 11/16，p≈0.022），测试环境已改 `CombatReactDelayWithoutMaster = 100`，之后基线按 100 ms 计。见 `docs/investigations/sync-baseline-2026-12-06/FINDINGS.md`。

- 2026-12-07 home-mbp 英雄紫罗兰监狱整本（heroic-vh-run-h5g）：基线 1 次击杀 → Cyanigosa 近战直接打、Xevozz 东侧打、门口优先、空场在开着的传送门旁等，vh_portal 8/8、确认批 vh_portal2 7/8、vh_ghost 7/8（同输入，合计 22/24；剩余：Keeper 小怪刷出秒杀、破门后不会重新对话）。playerbots `mymac/vh-wave` 已本地提交 `bf742070`（未推送）。12-08 在其上加治疗远程离门、GroupReady 看完所有队员且首领战中不等死人、Sinclari 重新对话、坦克先上、拉怪结束修正（目标打别人或拉回点超过 50 码且已进战斗）：vh_pullend2 8/8 + 确认批 vh_pullend2b 8/8（16/16，7 次死亡），已本地提交 `514440e3`（未推送）；12-08 离门等候点允许楼梯、坦克站门上时选离自己最近（vh_stairs 8/8 0 死 + vh_stairs2 7/8，本地提交 `dc29567f`）；GroupReady 与 PullTriggers 是共享层，合并前要跨副本回归。见 [vh-wave](investigations/vh-wave-2026-12-07/vh_portal2/FINDINGS.md)、[pullend2](investigations/vh-wave-2026-12-07/vh_pullend2/FINDINGS.md)。12-08 续：首领战中只要全队脱战就能复活（核心 Spell.cpp，[vh_rez](investigations/vh-wave-2026-12-07/vh_rez/FINDINGS.md) 8/8）；坦克回到仍站在门上的守门怪旁（VHTriggers，[vh_keeperback](investigations/vh-wave-2026-12-07/vh_keeperback/FINDINGS.md)+2 16/16、3 死）；领队等门时放开中场集合点（DungeonRunActions `7df652a6`，[vh_awaitfollow](investigations/vh-wave-2026-12-07/vh_awaitfollow/FINDINGS.md) 8/8）；不对开反射的目标施法、读条中目标开反射就打断（PlayerbotAI `5c81827b`，[vh_reflect2](investigations/vh-wave-2026-12-07/vh_reflect2/FINDINGS.md) 8/8 0 死，反射施法 76→5）；离门 25 码方案（[vh_spawnclear](investigations/vh-wave-2026-12-07/vh_spawnclear/FINDINGS.md) 7/8、13 死，坦克等人与队员等刷怪互相卡住）已撤回，补丁留在该目录。以上已合并 main 并推送；复活、反射、等门跟随是共享层，尚未跨副本回归。剩余：门口刚刷的怪秒人（仇恨半径 20 码，见 vh_spawnclear 的下一步）。
- 2026-12-08 净化斯坦索姆英雄整本（`backlog/cos`，2026-12-08 已合并 main 并推送：playerbots `044f3192`、raidtest `463455c`；共享层的兜底改动合并时只回归过 AK/魔枢/HoS，CoS/DTK/HoL/古达克/VH 待回归）：第一批 8 场 **8/8 击杀、0 队员死亡**（ws-cos-1207f，1591–1722 s）。火焰街 860 s → 320–455 s，Arthas 死亡 2 → 0（realm7 一次：等队伍回蓝时他独自走进下一组）。领队等待时不停下已开始的移动，2/8 场开打 Salramm 时有队员在 97–127 码外。见 [cos-run-2026-12-07](investigations/cos-run-2026-12-07/FINDINGS.md)。 第二批 ws-cos-1208b（等波次停步 + 护送行走不等回蓝）4/8：Salramm 散开已解（13–31 码），4 场中止是 Arthas 被 150 码外刷新的僵尸缠住、领队只在 80 码内找他；已改为记住护送 NPC 的 GUID（ws-cos-1208c，未跑）。见 [cos-run-2026-12-08](investigations/cos-run-2026-12-08/FINDINGS.md)。 第三批 ws-cos-1208c **8/8**，1 名队员死亡（realm4 萨满拿着被开打闸门拦住的脱战目标，卡在战斗引擎里没跟队）。见 [cos-run-2026-12-08c](investigations/cos-run-2026-12-08c/FINDINGS.md)。 第四批 ws-cos-1208d（`InvalidTargetValue`：非坦克脱战时，闸门拦住的目标判无效；共享层，已提交 playerbots `9c7bd342`）：CoS 8/8、HoS 7/8、AK 7/8，三本 24 场里卡住 0 次。HoS 那场：进度在 200 s 就错跳到 2121（每场 HoS 都这样，10-09 起），领队从此不走骨架节点，摸尸体后直线寻路掉进深渊（与修法无关）。AK 那场：队员进了坡道下的导航网格孤岛，停在 item 24 集合点正下方，出不来；队员没有领队的 `StepTowards` 兜底；1208d 3/8 场有人在岛上长时间停留，基线 0/16，和修法的关系未证实。见 [gated-target-2026-12-08](investigations/gated-target-2026-12-08/FINDINGS.md)。 进度错跳修法 ws-cos-1208e（窗口外重新锚定不越过当前条目 +100 码；共享层，已提交 playerbots `48970705`）：HoS、魔枢开局不再跳到 2121/2514，领队第一次沿骨架节点走；回归 HoS/魔枢/AK 各 2 场 6/6。见 [progress-anchor-2026-12-08](investigations/progress-anchor-2026-12-08/FINDINGS.md)。 队员孤岛兜底 ws-cos-1208h（`StepOntoDestinationPatch`：回网格要上爬时，直线迈到目标那片网格；限脱战、已在网格上不出手；共享层，已提交 playerbots `d5d4eb58`）：AK 12 场岛上停留 ≥20 采样 0 场（1208d 3/8），击杀 11/12；1208g 魔枢一场领队来回跳 200 s 中止，1208h 已修（只离线核对）；魔枢 1208f–h 合计 6/10，另 3 场团灭在战斗中、与改动无关但未排除其他已提交改动。见 [member-island-step-2026-12-08](investigations/member-island-step-2026-12-08/FINDINGS.md)。

- 2026-12-08 冠军的试炼英雄整本（`backlog/toc`，2026-12-09 已合并 main/dev 并推送 fork）：新路线 `650-trial-of-the-champion.route` + 场景 `heroic-toc5-run-h5g`（`KillOnBossState = 2`）+ playerbots 路线 gossip 先查 DB 条件（共享层）；二进制 `ws-toc-1208a`。第二批 toc-1208b **7/7 击杀**（718–812 s，6 人次死亡）：士兵三组改为等 25 s 后逐组从南半场拉。见 [toc-run-2026-12-08](investigations/toc-run-2026-12-08/FINDINGS.md)。raidtest 建 roster 竞态已修（raidtest `d954ae2`，realm 4 验证）。toc-1208d **8/8 击杀**（716–801 s，3 人次死亡）：黑骑士 P3 被死亡标记者死亡 4/15→1/22（共享层治疗按“血量÷受伤倍率”取目标，playerbots `0ef6e8c1`，待跨副本回归）；领队被精神控制时路线不推进（修 1208c 士兵段卡死，`b2a9b11b`）。均本地提交未推送。 toc-1208e **8/8**（698–818 s，5 人次死亡）：1208d realm 6 治疗不出手的根因是竞技场北沿 y≈667 的视线墙（播报员南 5 码），牧师被变羊+冲击波击退到墙北、看不见怪就掉进脱战引擎；共享层 `PlayerbotAI::HasFight`（治疗在队友挨打时保持战斗引擎，未提交）后治疗停在脱战引擎 0 次（1208b+d 15 场里 7 场出现过、共 8 次）；剩余死亡主要是骑乘段丢马后被冠军冲锋/践踏/突刺（3 次，与改动无关）。 toc-1208f **8/8、0 死亡**（698–769 s）：P3 两死根因是治疗省蓝乘数（蓝<60% 时非坦克任何血量都禁快速治疗、且不看标记），改为按有效血量并加低血量下限（共享层，未提交）后“低血量却被省蓝挡掉”的 tick 0 次、P3 被标记 0/20 死；骑乘段丢马的原因是防御层数被打光后不补（冲锋就绪时骑乘动作只循环冲锋/逃开），补丁 `joust-defend.patch` 待验证。 2026-12-09 夜间连跑 1208h–1209e：`ws-toc-1209b` 四批 **32/32 击杀、仅 1 人次死亡**，1209d/1209e 连续两批 8/8 零死亡（停止标准达成）。改动（均未提交，仅 ToC 策略）：回忆阶段留英勇、盗贼在旧伤流血时开斗篷、治疗离 Paletress 32 码外（含贴墙空转修复）、骑乘段防御补满 3 层与丢马后换任意空马、远程离冠军中心 28 码且离战士冠军 31 码（避拦截）、躲剑刃风暴、黑骑士死亡标记的牺牲之手/神圣牺牲取目标修正。已提交 playerbots `33eee60f`（HasFight，共享层）、`d705e37b`（省蓝下限，共享层）、`f6d89371`（ToC 策略），提交内容与实测 diff 一致（`playerbots-1209b.diff`）。共享层改动（HasFight、省蓝下限、`0ef6e8c1` 治疗按受伤倍率）仍待跨副本回归。
- 2026-12-09 映像大厅英雄整本（`backlog/hor`，未提交）：新路线 `668-halls-of-reflection.route` + 场景 `heroic-hor-run-h5g`。本机 core 补上 fork 复活修复 355e24fc6 后，五批（rez/heal/losdiag/camp35/stack）都是 0/8，全部在 Falric 之后的第 6–9 波团灭。已做：赞美诗只数 40 码内低血队友（共享层 AoeHealValues）；战斗中抱团 `hor wave stack`（幽魂打最远的玩家，站散时被中央台座挡住治疗视线），Falric 期间死亡 9–12→0。剩余：第 6–9 波每波 5 只、间隔 5 s，牧师、法师、萨满的蓝同时见底；`dungeon_access_template` 里映像大厅英雄的装等门槛是 219（其余 3.3 本 200），装备档待用户决定。MovementActions.cpp 里的视线 trace 是诊断用的，提交前撤回。见 [hor-run](investigations/hor-run-2026-12-09/FINDINGS.md)。
- 2026-12-09 晚 映像大厅 219 档（用户定；场景 `heroic-hor-run-h219`，新角色补交 24710/24712）：首次整本通关。f219 1/8 → g219c 1/8 → h219 2/8 → i219 1/8（已撤回）。当前候选 ws-hor-1209h：逃亡开始判据改为巫妖王 boss 状态、路线 gossip 按核心 5.5 码判距离、raidtest 击杀清零卡住时钟、逃亡离吉安娜 >25 码战斗中也跟上、打断巫医暗影箭雨。剩余：刷波第 6–9 波（每批 2–4/8，首死多为被两只幽灵步兵秒的法师）与逃亡第 4 墙（3 憎恶 + 4 巫医 + 2 批食尸鬼），都是总量问题；DPS 遵守仇恨会拖慢波次，无效已撤。j219（刷波时法师/萨满/牧师站营地后方走廊 12 码）2/8、刷波团灭 2/8→1/8、realm 5 首次零死亡通关，保留；k219（逃亡输出先打巫医）0/8 已撤。当前候选 ws-hor-1209j，剩余卡点是逃亡第 3/4 墙。全部未提交。
- 2026-12-11 映像大厅 219 档**打通**：aj219+aj219b、al219+al219b 两次连续 16/16 零死亡。Falric/Marwyn 战斗中每 2 秒回 1/3 血的根因在核心 `PathGenerator::BuildPointPath`（跨多边形的极短路径塌成一点被判 NOPATH → 判够不着、躲闪全部攻击并回血），见 [hor-run](investigations/hor-run-2026-12-09/FINDINGS.md)。跨副本回归（13 本各 2 场，200 档）：其余副本都在各自历史范围内，唯独核心修法第一版把 AK 领队卡死在节点 1122（4/4；去掉修法的对照 2/2 通过）——bot 的高度候选搜索把往上层的残缺路径当成了最短路径；收紧为“完整路径且 0.3 码内”后（最终二进制 ws-regress-1211c）HoR 6/6 零死亡、AK 2/2。用户定：不再重跑其余副本、HoR 不再补第二批 8 路。见 [regress-2026-12-11](investigations/regress-2026-12-11/FINDINGS.md)。遗留：逃亡段顺劈斩打到远程（每批 3–7 次，用户定为遗留项）。三库均未提交。

- 2026-12-08 home-mbp 英雄萨隆矿坑整本（heroic-pos-run-h5g）：基线 0/8（第二波伏击坦克 9–27 s 先死）→ **pos_kill 8/8**（死亡 0–2）。三处改动：输出职业先杀 Wrathbone Coldwraith（触发 + ColdwraithMultiplier 压 dps assist/群攻，单有触发会逐 tick 互抢目标），路线 `wait 1662` 站进 Tyrannus 开场触发器 5633，场景改 `KillOnInstanceData = 2:3`（PoS 副本不设 boss state）。playerbots `mymac/pos` 72d34a7e/2fcee0ec、raidtest `mymac/pos` 5bab135（未合并、未推送）。见 [pos-run-2026-12-08](investigations/pos-run-2026-12-08/pos_kill/FINDINGS.md)。
- 2026-12-09 home-mbp 萨隆矿坑夜间推进：pos_kill 8/8（死亡 0–2）→ **pos_hold + pos_cand 15/16 击杀、8/16 零死亡、其余击杀各死 1 人**。第二波伏击（路线两半前各等冷却、防骑不开复仇之怒、戒律给坦克痛苦压制）、Garfrost（全员躲岩石、深度冻结保命）、Ick 新星 22 码、Tyrannus（只打 boss、远程避开将军的 Fallen Warrior 通道）、第一波伏击掉队怪条目、隧道 pack 1330 集合点。自写 Icy Blast 出圈两版都比默认 avoid aoe 差，已撤。剩余死亡：Rimefang（Hoarfrost+冰面）、深度冻结（萨满）、Tyrannus 段偶发 FW。playerbots `mymac/pos` d9642dcb..42f850ca（含 4 个共享层提交，待跨副本回归；未合并、未推送）。见 [pos_cand](investigations/pos-run-2026-12-08/pos_cand/FINDINGS.md)。
- 2026-12-10 home-mbp 萨隆矿坑第二夜：合并主分支后 15 批 120 场；当前提交（864d3368）最近三批 22/24 击杀、16/24 零死亡（pos_cand 时 15/16、8/16）。修掉的机制：Glacial Strike 要奶满才掉（日志里来源为空的“环境伤害”）、深度冻结治疗先走进视线、副本动作与职业动作重名（法师 deep freeze 从不开冰箱）、Tyrannus 远程冰面最少穿越与 10 码逃离（实测半径 9 码）、Garfrost 坦克去任意岩石（爆发按层数放大到 80k）、路线 wait 被战斗打断重新计时（共享层：Krick 剧情前进伏击区→两波伏击都不来）、隧道冰柱躲避、打断 Necrolyte、Tyrannus 坦克远离 FW 路线。撤回：Toxic Waste 逃离（跳数反增）。剩余：第二波伏击上层波偶发团灭、Ick 段零散、前段与伏击里近战打远程、Boss 复位后路线 90 s 跳过 boss（共享层，未改）。playerbots `mymac/pos` 至 864d3368（含共享层提交 d9f028aa 等，待跨副本回归；未推送）。见 [pos_head1](investigations/pos-run-2026-12-08/pos_head1/FINDINGS.md)。
- 2026-12-10 白天 home-mbp 萨隆矿坑续推：毒池逃离（命中离池心 4–7 码，阈值 7.5）、Overlord's Brand 被烙印输出停手、三个躲避改 MOVEMENT_FORCED（MoveTo 拒绝同级移动直到上次预计时长走完）、Tyrannus 坦克离 FW 路线 44 码、组队圣骑坦克不开圣盾（共享层：生物跳过免疫目标，伏击 4 次死亡都在开盾后 15 s 内）、路线：巡逻龙单独拉、Necrolyte 巡逻组+Ghoul 组定点拉。最近四批 32 场 29 击杀、22 零死亡（最好一批 pos_ghoul 8/8、7 零死亡）。剩余：第二波伏击下层坦克偶发被秒（防御技能放晚）、隧道尽头两 FW 坦克只接一只、1240 码偶发卡住（早于今天）。playerbots `mymac/pos` 至 a56971f4（共享层 d9f028aa、d135fbdf 待跨副本回归；未推送）。见 [pos_head3](investigations/pos-run-2026-12-08/pos_head3/FINDINGS.md)。
- 2026-12-10 傍晚 home-mbp 萨隆矿坑：1240 卡住=领队隧道口反复召唤战马（坐骑读完即丢，速度变化包以 100 优先级重触发，共享层 892ff95f 10 s 重试间隔）；伏击圣骑坦克 ≥3 怪 <60% 开圣佑术（d342b1a8）；Poison Nova 外圈不走动+FORCED 逃离（d9a1e269）；路线 pack 1473 cc=0+集合点、第二只巡逻龙定点拉（e92a124e、f8cf446f）。pos_amb/nova/nova2/drk2 32 场 32 击杀、22 场零死亡；剩余死亡分散在第一波伏击、第二波伏击、Rimefang、Garfrost、Krick 爆炸球，各约 1/40。playerbots `mymac/pos` 至 f8cf446f（未推送；共享层 d9f028aa、d135fbdf、892ff95f 待跨副本回归）。见 [pos_drk2](investigations/pos-run-2026-12-08/pos_drk2/FINDINGS.md)。
- 2026-12-11 home-mbp 萨隆矿坑**稳定通关**：最终配置 pos_lowatk + pos_lowatk2 **连续 16 场全击杀、零死亡、无中止**（ilvl 200 档 h5g）。本轮改动：路线 pack 1441/1352/1586 定点打、第一波伏击集合点进触发圈 5578 且避开 Forge 圆柱物件（静态 LOS 探针看不到）；Rimefang Icy Blast 出圈不往 Fallen Warrior 走；共享层：PullEnd 遇站桩施法怪、治疗走近死区与近距离无视线直接走向目标、开场 4 s 内非坦克 AoE/DoT 只打已进战斗的怪、低血（<45%）且被打时盗贼斗篷/法师冰箱、圣骑 RD trace 扩到 658。跨副本回归 xd9/xd10 13 本 12 击杀，AN 补 8 场新旧二进制都是 6/8（老问题，见 [xd_anb](investigations/pos-run-2026-12-08/xd_anb/FINDINGS.md)）。playerbots `eb8c2ce0`（共享层）、`ce0eeea2`（PoS）、`cb3c4e21`（撤掉 658 的正义防御 trace），raidtest `5bab135`，12-11 已合并 main/dev 并推送 fork。见 [pos_lowatk2](investigations/pos-run-2026-12-08/pos_lowatk2/FINDINGS.md)。
- 2026-12-12 home-mbp 艾卓-尼鲁布**稳定通关**：ws-an-1211o 连续 16 场全击杀、零死亡、无中止（前一版再 8 场零死亡）。改动：哈多诺克斯走到第三点前不打、盗贼消失规则、阿努巴拉克保距扫满圈、散兵锁定先打散兵、守望者先打纳尔伊（路线/AN 层）；共享层：队员自己跳洞、领队接回掉队者并先走向够不着的在战斗队员、坦克提前嘲讽盯住仇恨被反超的怪、法师闪现只在被打时朝坦克、吃喝前走到坦克身边并喊话（领队等）、伤害区不吃喝；AN 层另有：自己和坦克都中致盲蛛网时不放人人为己（核心跳过被控目标，单独解控=唯一目标）。提交版本 ws-an-1212a 再 8 场 8/8、1 死（唯一没中网的牧师被集火）。跨副本回归（1211m）26/26 击杀，HoR 因 home-mbp 新角色缺任务中止 2 场。见 [an-run-2026-12-11](investigations/an-run-2026-12-11/FINDINGS.md)。
- 2026-12-12 home-mbp 魔环**稳定通关**：ws-oc-1212p 入口整本连续 16 场全击杀、零死亡、无中止（oc_full8g + oc_full8h）。龙技能只能打 Ring Captain/Guardian、Ley-Whelp、Eregos，构造体/Ring-Lord/Varos/Urom 都下龙步行打；共享层新增路线 `fly` 条目（上龙、直飞、下龙）和 `fight=` 字段（坦克在集合点前方接怪），Pull() 对已在战斗的目标直接开打，副本里拾取目标太远放弃。提交版本 ws-oc-1212q 确认批 7/8；遗留：Eregos 战中组长偶发丢龙（约 3/100，采样里没有龙单位，翡翠龙低血保护试过无效已撤）。跨副本回归 25/26（DTK 尸鬼区团灭判既有，复查 4/4）。见 [oc-run-2026-12-12](investigations/oc-run-2026-12-12/FINDINGS.md)、[regress-oc-2026-12-12](investigations/regress-oc-2026-12-12/FINDINGS.md)。
- 2026-12-12 本机古达克共享层改动的跨副本回归（ws-gd-1212e，14 本各 2 场）：26/28 击杀。FoS 团灭 1 场：牧师自己走进噬魂者的溅射。PoS 中止 2 场：本机部署的场景配置还是旧的 `KillOnBossState`，两场泰兰努斯其实都已死亡，0 死；配置已按 raidtest HEAD 重新部署。死亡共 11 人次（基线 15）；有死亡的场次里，水下上浮、水面停留、出水放行一次都没触发，判定都和这次改动无关。见 [regress-gd-2026-12-12](investigations/regress-gd-2026-12-12/FINDINGS.md)。
- 2026-12-12/13 本机古达克**稳定通关**：g11、g13、g14、g15 连续 31 场全击杀、零死亡、无中止（ilvl 200 档 h5g）。
  - **共享层**：
    - 水下停留与上浮（重力模拟）；
    - 楼层保护在水里放行近处上岸；
    - 游泳时跟随不再下沉到 z 0（`MoveAheadFormation`，只对游泳中的 bot，经独立审查）。
  - **路线**：
    - 过桥条目按真人走法直线走过石像平台；
    - 入口池眼镜蛇从干岸拉（pack 419 from=），旁边那只主动拉（pack 377）；
    - 878 组的鱼跳过；
    - Frenzy 1130 在水面打，巡逻 418 排在 419 前。
  - **最终二进制 ws-gd-1212f 跨副本回归**：16 场 15 击杀；AK 卡在 697 码导航孤岛边，中止 1 场，与改动无关；死亡 3 人次（UK 1、FoS 2），所在场次护栏和水下兜底都没触发。
  - 见 [gd-run-2026-12-12](investigations/gd-run-2026-12-12/FINDINGS.md)、[regress-gd-2026-12-12b](investigations/regress-gd-2026-12-12b/FINDINGS.md)。
- 2026-12-13 home-mbp 灵魂洪炉**稳定通关**：ws-fos-1212t 入口整本连续 16 场全击杀、零死亡、无中止（fos_k9 b1+b2）。改动只在 FoS 层与 632 路线：Wailing Souls 实为 CONE_LINE 带子（每侧≈7.9 码、转向随机）——被点名者读条时走近、线上先等第一跳再反向、出带先打断读条，全员避 Well of Souls 等候；Bronjahm 风暴阶段全员进圈叠人、不 flee、萨满战栗图腾、牧师自己 Fear Ward；Mirrored Soul 期间照样打断 Phantom Blast；治疗/远程离 Reaper 18 码（落点按地面高度判坦克视线）；pack 180/732 cc=0、840 巡逻路径上等。核心 H 撤回，核心无改动；不涉共享层，未做跨副本回归。遗留：闷棍从不成功、戒律牧师只刷盾。playerbots `8e54799f`（main `24acf90e`），12-13 已合并推送 fork。见 [fos-run-2026-12-12](investigations/fos-run-2026-12-12/FINDINGS.md)。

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
