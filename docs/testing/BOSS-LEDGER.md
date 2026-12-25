# Boss验证台账（当前索引）

[英雄五人本缺陷与风险清单](HEROIC-5P-BUGS.md)按编号跟踪证据和修复进度，每轮收批时更新。

更新：2026-11-14，仅整理HoS当前索引；其他campaign条目按其原日期/口径保留，本轮未重验。详情不再重复追加到总台账。[原逐轮台账完整归档](archive/BOSS-LEDGER-2026-11-14-before-handover.md)

## 当前工作面

| 工作面 | 当前结果 | 状态与动作 |
|---|---|---|
| [英雄统一回归](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round65.md) | [第 88 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round88full.md) 66 场全量验收达标，66 通关，65 场零死亡，二进制 ws-m88-1223。[第 81 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round81full.md) 66 场全量验收达标，66 通关，66 场零死亡，二进制 ws-m81-1223。[第 80 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round80full.md) 66 场全量验收达标，66 通关，64 场零死亡，二进制 ws-m80-1223。第 65 轮同分配 66 场全量验收通过，66 通关，65 场零死亡，二进制 ws-m64-1223。[第 66 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round66.md)专项 22/22 通关，1 人死亡，二进制 ws-m66-1223 未做全量验收。[第 67 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round67.md)映像大厅 14/14 零死亡，H5-64 减半。[第 68 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round68.md)映像大厅 16/16 零死亡，等待消除，H5-64 定稿。[第 70 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round70.md) 22/22、[第 71 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round71.md) 14/14、[第 72 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round72.md) 15/16（法庭团灭一场）、[第 73 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round73.md) 6/6 通关，都在收紧岩石大厅法庭；[第 74 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round74.md) 岩石大厅和映像大厅 16/16 零死亡；[第 75 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round75.md) 映像大厅 8/8 零死亡；[第 76 轮](../investigations/heroic-unified-2026-12-16/fix31/PLAN-round76.md)改寻路和闪电大厅路线，[验收](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round76.md) 64 通关、2 死，另 2 场因本机休眠中止。[第 77 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round77.md)专项 16/16 通关、1 死，[第 78 轮](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round78.md)专项 8/8 零死亡，[第 79 轮 66 场验收](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round79full.md)达标：66 通关、64 场零死亡。第 78 轮[66 场验收](../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round78full.md)不达标：65 通关、魔环 1 场中止、3 人死亡。 |
| [HoL整本](bosses/heroic-hol-run/README.md) | 2026-12-17 home-mbp，ws-hol-risk35，英雄 200 档、100 ms。r35+r36 同版 16/16 通关，1 死亡、1 跳过。1180 寻路修复后 32 场未再卡住。全图蒸汽非坦正伤从 76 次降至 15 次，仍有 1 次跨组连喷。下一步核对移动决策和坦克击退落点。 | [结果](../investigations/hol-risk-2026-12-15/RESULTS.md) |
| [HoS整本](bosses/heroic-hos-run/README.md) / [Tribunal](bosses/heroic-hos-tribunal/README.md) | 12-15 h40+h41 连续 16/16 零死亡（ws-hos-1215i） | **稳定通关**；playerbots `6776da09`，证据 [hos-run-2026-12-14](../investigations/hos-run-2026-12-14/FINDINGS.md) |

[11-14主交接](HANDOVER-2026-11-14-HOS.md) · [代码清单/补丁/四库状态](handover/2026-11-14-hos/CODE-STATE.md)。当前源码仍C1，留存旧exe不等于工作树回退；旧运行/构建授权已用完，后续恢复须按用户新指令。

以下矩阵默认Heroic / normal5-v1 / 5人 / BotCheats为空 / GearProfile=none；HoS当前为heroic5gear-n5talents-v2、cheat0原入口，不能混算档位。旧9月当前工作面和逐run叙事均已归档，非当前执行指令。

## 5 人 campaign 矩阵

**cohort 边界（2026-09-28）**：所有 `-h5g` 场景改用 `heroic5gear-n5talents-v2` 阵容（刺杀贼大雕纹 破甲 → 饥渴之血），同时 playerbots `410f8ffc` 起元素萨/刺杀贼循环和萨满大地图腾按搭配选择（见 [DPS-BENCHMARK](DPS-BENCHMARK.md)）。此前的 h5g 结果不与之后合算。

| 副本 / campaign README | encounter | 当前结果与范围 | 状态 |
|---|---|---|---|
| [乌特加德城堡](bosses/heroic-uk/MECHANICS-AUDIT.md) | [凯雷塞斯](bosses/heroic-uk-keleseth/README.md) | 完整遭遇战，run322 4 kill、0 wipe、零死亡；冰墓实际被全队转火。 | **完成** |
| 同上 | [斯卡瓦尔德&达隆](bosses/heroic-uk-skarvald-dalronn/README.md) | 完整遭遇战（10 前置 + 双 boss），run323 5/5、零死亡。 | **完成** |
| 同上 | [因格瓦尔](bosses/heroic-uk-ingvar/README.md) | 隔离 boss 战当前构建累计 22/30 kill（73%，CI 56–86%）；不能等同完整副本。 **ilvl 200 档：10/10 kill**（上游同步前 5/5、后 5/5）。 | **完成（ilvl 200 档口径，2026-09-25 用户确认）；normal5 73%** |
| 同上 | [整本通关](bosses/heroic-uk-run/README.md) | **2026-12-13 稳定通关**：ws-uk-1213j 入口整本 b12+b13 连续 16 场全击杀、零死亡、无中止（ilvl 200 档 h5g）；跨副本回归 15/16（HoR 中止为环境）。见 [uk-run-2026-12-13](../investigations/uk-run-2026-12-13/FINDINGS.md)。 | **完成** |
| 英雄魔枢 | [整本通关](bosses/heroic-nexus-run/README.md) | **2026-12-17 WSL [同版连续 18/18](../investigations/nexus-run-2026-12-17/FINDINGS.md)，零死亡、零中止**。指挥官与后方怪分开，南巡逻 18/18 坦克首接。 **2026-11-20 本机整本 4/5、0 团灭**（nexus644-1120；11-17 回归 0/5 后四处拉怪/路线修复，见记录）。历史：**整本通关**：2026-10-02 按真人打法稳定后 1935、1938、1941、1945–1947 击杀（46–53 分钟），v14 后 4 场 3 击杀；早期 4/6（1831、1832、1834、1855）：同一套领队逻辑换到第二个 5 人本；路线由生成器 + overrides（封印球体、裂隙组、去掉磨损者）。 | **英雄整本验收通过** |
| 英雄艾卓-尼鲁布 | [整本通关](bosses/heroic-an-run/README.md) | **稳定通关**（2026-12-16 本机）[i1 + i2](../investigations/an-regress-2026-12-16/FINDINGS.md) 入口同版 16/16，零死亡、零中止。无持续增援，18 次践踏读条非坦零命中。 | ilvl 200 档，留意散兵背刺与首王蜂群 |
| 英雄灵魂洪炉 | [整本通关](bosses/heroic-fos-run/README.md) | **稳定通关**（2026-12-13 home-mbp ws-fos-1212t）：入口整本连续 16 场全击杀、零死亡、无中止；见 [fos-run](../investigations/fos-run-2026-12-12/FINDINGS.md)。 | **稳定通关** |
| 英雄萨隆矿坑 | [整本通关](bosses/heroic-pos/README.md) | **稳定通关**（2026-12-16 本机）[k1 + k2](../investigations/pos-ambush-2026-12-15/FINDINGS.md) 同输入 16/16 击杀、零死亡、零中止，第二次伏击上下层 32 波零死。此前 [12-11 基线](../investigations/pos-run-2026-12-08/pos_lowatk2/FINDINGS.md)。 | 后续回归核对上层躲圈后的治疗距离、隧道 1352 重置。[AN 跨本 X1](../investigations/an-regress-2026-12-16/x1/DEATHS.md) 1376 盗贼先引两怪死亡一次 |
| 英雄古达克 | [整本通关](bosses/heroic-gd-run/README.md) | **整本通关**（2026-10-05，已合并）：从入口到迦尔达拉 7 次击杀（含合并前回归 2204）（2164、2173、2175、2178、2182、2183、2204），33–37 分钟，前 6 次 0 死亡；检查点 3/3。 | **进行中（阶段 2）** |
| 英雄安卡赫特 | [整本通关](bosses/heroic-ak-run/README.md) | **整本通关**（2026-10-05 第二次合并 `0004a68f`/`91291ac`）：从入口到沃拉兹 10 次击杀（2091–2134）；暮光信徒区多组已修。近段 20 场 14 杀 / 5 灭 / 1 超时，**5 灭全不在耶戈达**：塔达拉姆火焰球 3（三球叠烧 ~10.5k/s、满血 2.6 s 死，队伍被拉长躲不及）、暮光区 1、入口 trash 1；原「耶戈达志愿者」假设已证伪（2026-10-08）；塔达拉姆火焰球躲避（`exp/ak-taldaram-spheres`）**五路整本判定无收益**（燃烧中位 25,295 vs 改动前 27,503，改动前散布 1,482–55,600，死亡 2/5 vs 3/11）→ 封存不合并；而且"上一版径向候选点导致整本 3/3 卡死"的归因**是错的**（842/947 码卡死在 10-08 之前就有）。真正的主项是**卡死**：整本历史 **16 杀 / 23 灭 / 33 中止 / 1 超时（73 场，22%）**，中止是最大单一桶（45%，其中 15 个还没记原因）；形态已归三类（平台乘降后的空中节点、掉出地图 z≈-123、暮光区分层/拉怪后空转），共同根因是"路线层发一次动作、失败就等"，而真人靠 WASD + 每帧重规划；修法在 `exp/ak-route-stall`（`339b8447` + `f4b68214`：同层最近节点兜底、hold 路径兜底、无守卫直走，均带日志）。观察层缺口：卡死判据只看位移，抓不到"一直动但无进展"（realm2 空转 84 分钟靠手工 stop 收尾）。**2026-10-10**：①**暮光 hold 冻死根因坐实**——坦克下到下层 hold，2 名队员滞留在上层（节点 826/842，距 hold 43/44 码 > `GROUP_RANGE` 35）→ 到齐判据永不满足 → `DungeonRunActions.cpp:213` 静默 `return false`；而卡住看门狗在 **L510**，**顺序上够不到** → 历次"移动兜底"全白改。②**修法（ws-L）验证有效**：在 L213 前先问一次 `StuckWithoutProgress`，单变量 A/B（ws-M 纯 HEAD vs ws-L）中 M 精确冻死 @1138 `(497.3,-806.1,-24.2)`，L 则卡 ~130 s 后推进到 **1818**（Jedoga 区）→ **机制层坐实** ✓。③**比率层无结论**：A/K 批次跑满 30 场**打平（8/15 vs 8/15）**，中途的"45% vs 87%"是假信号；M/L 同理不下结论。④**减员大头更正**：全程承伤 top 是 **Deep Crawler 308k / Eye of Taldaram 233k / 火焰球**，暮光信徒只排 3/6/8，811 s+1228 s 两次早死都在**塔达拉姆区** → **下一轮该做塔达拉姆/火焰球**。 **2026-10-12（`heroic-ak-run-h5g-cc`）**：当日基线 **1 kill / 14 场**，均时 767–1300 s（比原版 `heroic-ak-run-h5g` 的 2474 s 短得多 = **更早崩，不是打得更久**）。本轮量的是「全员脱战站着」的两个来源，不是 boss 机制。①**换包循环修好（ws-V，单变量隔离：build-U 只重编观察器，build-V 只重编 `DungeonRunActions.cpp`，U→V 就这一处）** ✓：`NextItem` 的 `!nearest` 分支原来直接 `continue` 换包，怪一 evade 就换、回来再拉，循环往复 —— **U 批次 realm2 run2426 在 along=245 停 680 s、realm3 run2441 停 540 s**，双双 `route stalled` 中止；改成「守在集合点等它回来」后 **V 的 realm2 run2429 同处只停 135 s 即通过**，一路推到 along=826（1575 s）。**680/540 s → 135 s，本轮最大单笔收益** ✓。②**该补丁有洞（ws-X 补）**：把「没有可打的怪」一律当成「等它回来」是错的 —— **包清掉后 route item 不会自动退休**（只有 `_pullAttempts` 攒到 `MAX_PULL_ATTEMPTS` 才关）；且 `NextItem` 返回 `target=nullptr` 时 `Execute` 的 hold 分支守卫 `if (item && item->hold && target && ...)` **要求 target 非空** → 整段跳过、落进末尾 `!target && ...` 早返回 = **不走去集合点、不 hold、无看门狗、不换包，纯站着**。实测 **realm1 run2430 在 (466.4,-1027.0,30.3) 冻 455 s**（同批 realm2/3/4 同处只停 85–140 s）。修法：`AnySpawnAlive(item)` 区分「怪还在等它回来」与「已清往前走」，并让无 target 的等待也进 hold 分支复用 `StuckWithoutProgress`（90 s 上限）。③**团灭判定改按死亡时间窗（ws-W，回放已验证、实跑待验）**：原判据 `all_of(isDead())` 需连续 3 tick 成立，但 **playerbots 的 bot 死后约 2 秒就在墓地复活**，`route_progress` 的 `alive=N/5` **从不落到 0**（realm1 run2320：310–313 s 五人相继阵亡，**315 s 已 alive=1/5**）→ 真团灭被记成 `aborted: route stalled at 84 yd`，跑尸回来又磨 450 s。**累计口径「5 人都死过」也不对**：315 场里 76 场 kill 中有 2 场全员都死过（run2408 死亡摊在 29 分钟、run2423 摊在 18 分钟）→ 会误判 2 场胜仗。改用**窗口**：全员本次 attempt 内都死过、且首末死亡间隔 ≤ 60 s。阈值依据：wipe 场 97 次全员死亡**中位 31 s / p25 22 s**，kill 场仅 2 次全员死过**最小 735 / 1723 s**，误记成 aborted 的 3 场真团灭窗口 **3/11/17 s** → 60 s 落在 **[17, 735] 的空档**；回放 72 场 wipe 不变、3 场 aborted→wipe、**0 场 kill/timeout 受影响**。**下一步**：装 ws-X（V+X 补洞+W 三合一）跑同口径批次。 **（10-12 后半段）** ④**ws-V 批次终值**：中位最远 along **697 → 1818**，realm1 run2431 **通关**（3148 s，1 死，最远 2481＝沃拉兹门口）→ 卡死修掉后队伍第一次稳定走到 4 号 boss。⑤**新头号卡点＝耶戈达集合点**：realm2 run2429 / realm3 run2442 **独立复现同一坐标** `route stalled at 1818 yd (tank at 366.2,-729.8,-16.2)`，`var/realmN/Playerbots.log` 各 45 次 `waiting for boss item=49 to be attackable`（**trace 只在 Playerbots.log，不进 stdout**；item 索引按 **along 排序**不是文件行序）。机制：item 49=耶戈达、item 48=她的入会者，同一集合点，**集合点离入会者中心 24.8 码而入会者要 26 码内才起身** → 跪着的入会者不可攻击 → item 48 被 `_summonedDone` 永久标记 → boss 不可打 → `return false` 无限等。修法 ws-Y（45 s 超时后走上去）**这批未触发**（竞态没往坏处走）。⑥**第三种形态 → ws-Z**：4/5 阵亡后被 `teleport:to_map=571`（达拉然）复活、活着的 1 人留在副本内 → 领队已死进度冻结 → 8 分钟后记成 `aborted: route stalled`。被传出去的 bot **510 秒零位移**（坐标逐位不变）＝不会自己走回来，恢复不可能。**用户拍板「领队已死直接标识为团灭」**：卡住中止分支先判 `!tank->IsAlive() \|\| tank->GetMapId() != scenarioMap`，成立记 Wipe。**回放 93 场历史卡死：13 场翻成 wipe**（12 场领队已死 + 1 场领队活着但在达拉然——纯按「已死」会漏，必须带上「不在场景地图上」），对击杀场零风险。⑦**`-cc` 是否净负面**：十月整月 12.5%(6/48) vs 原版 31.5%(45/143)，z≈2.6/p≈0.01 但日期构建混杂；同日 10-11 23.1%(3/13) vs 34.5%(10/29) 方向一致但 n 太小。**定论靠 ws-Z 批次的同小时 A/B（4 lane 原版 + 4 lane `-cc`）**。 **（10-12 晚段，头号失败桶定位）** ⑧**A/B 第一轮 8/8 全灭**（原版中位 along 998、`-cc` 632），n=4 判不出——按此复算，要「证明」12.5% vs 31.5% 需 **71 场/臂（共 142 场，8 lane 连续跑约 11 小时）**；**改为按用户决定走原版**（两口径同向且原版更简单），A/B 问题挂起。⑨**第一大厅三组 Deep Crawler 一起开打 = 头号失败桶**（四场独立复现）：item1(1只,485.2,-995.7) 与 item3(4只,493.4,-972.8) **相距 24.3 码**，`pull=30` 让领队为够着 item1 从集合点往前走了 **18 码**，停在离 item3 最近那只 **24.8 码**处 → 1+4 只同时上场 → 5 人 40 秒被打光（当天 47%）。**逐秒时间线（realm6 run2437）**：55–75 s 走到 hold，80–135 s 停在 (475.5,-1010.5)，85 s 起 combat=true，5→4→3→2 递减。**判据（前 300 秒同时 Deep Crawler 峰值）**：**kill 场从未超过 3**（这条是整套诊断的基石，多次复核成立）；FIX 前 wipe/aborted 场 **≥4 的比例：原版 55%（6/11）、`-cc` 75%（9/12）**。
「3 只同时」是普遍现象（95–105 s 几乎每场都有，通关场也吃），**第 4 只加入才是分水岭**。
⚠️ **口径警告**：第一版工具带 `duration_ms > 0` 过滤，只统计已结束的场次，而**早灭的先结束** → 存活者偏差，曾算出「43% → 14%」的假改善；
去掉过滤后（含在飞场次的前 300 秒）**原版 55% → 43%（n=7）等于没测出**。另外三组 Deep Crawler 是 **1+3+4=8 只**，有些场次三组全拉，峰值能到 8——「1 只 + 4 只」只是其中一种形态。⑩**修法 ws-pullback（拉完回撤到集合点再打）**：只让领队回撤（`item->hold && target && !item->boss && GroupFighting() && !AtHold && dist<=15` → MoveTo(hold)），**不动队伍扣留逻辑**（run 2124 前科：战斗中扣住队伍 → 被扣在看不见裂隙处七分钟打不掉）。**分支确认在执行**——临时诊断 `PULLBACK CHECK` 打出 `hold=true boss=false target=Deep Crawler fighting=true atHold=false dist=11.4`，六项判定全真；同场景对照领队到集合点平均距离 **20.9 → 10.8 码**。**批次终值（20 场，ws-pullback 全原版，含在飞场次前 300 秒）**：
第一大厅 Deep Crawler 峰值 **≥4 的比例 6/19 = 32%**，对照 **FIX 前原版 6/11 = 55%**（`-cc` 75%）——**方向一致但 Fisher p≈0.22，n=20 仍未显著**；
最远 along 中位 577（FIX 前混合口径 349），0-499 占比 45%（前 52%）。批次 19:36 起跑，20 场后因机器休眠收尾（用户要求 20:30 前停）。
**结论：行为层已验证，结果层方向一致但未达显著，需要更多样本或更强的改动。** **⑬补的一刀（路线数据）：集合点本身的位置。** 回撤只把领队带回集合点，而**集合点本身就在仇恨边缘**——旧 `hold=466.4,-1027.0,30.3` 到三组只有 **36.5 / 35.2 / 52.5 码**。把三条共用该 hold 的条目（`pack 199`×2、`pack 221`）改成路线真实节点 **`node 139 (442.0,-1044.7,29.0)`**，到三组 **65.3 / 58.6 / 80.3 码**。**重载不用重启**：`playerbots routes reload`（`Console::Yes`，从 FIFO 发，8 个 realm 各一次；约束是「没有 bot 在跑路线时」）。实测生效：批次跑起来后 60–180 s，realm1/3/8 领队坐标**正好是 442.0,-1044.7** 且 `combat=true`。 **⑭本批（回撤 + 新集合点）终值（16 场）**：**kill 4/16 = 25%**（四场最远 along 2481/2481/2481/2497）……

> ⚠️⚠️ **2026-10-13 02:45 重大更正 —— 上面 ⑨ 的「判据」与 ⑩⑭ 的「改善」都不成立** ⚠️⚠️
>
> 我自己的分析脚本用 **`r.id` 单独做 key、没带 realm**，而**不同 realm 的 run id 会重复** → 不同 realm 的同号 run 被合并、峰值被抬高。
> 用正确口径（realm+run 唯一 key）重算 **10-09 起 206 场原版**：
>
> | 结果 | 第一大厅 Deep Crawler 峰值 |
> |---|---|
> | **kill（38 场）** | 2只:2、3只:34、**4只:1、5只:1 → 最大 5** |
> | wipe（97 场） | 2只:4、3只:68、**4只:23、5只:2** |
> | aborted（71 场） | 2只:4、3只:58、**4只:7、5只:2** |
>
> **①「通关场次峰值从不超过 3」是错的**（38 场 kill 里 2 场到 4–5）。关联方向仍成立（≥4 占 wipe 的 26%、kill 的 5%，5 倍），**但不是干净分界**。
> **②基线是 22%，不是 55%。** 同日内：**22:19 之前 15/69 = 22% → 新集合点批次 3/16 = 19% → 加量批次 6/32 = 19%** —— **改动对判据的影响等于零。**
> **③因此 ⑩（回撤）与 ⑬（新集合点）的「有效性」在本数据上不成立。** 唯一还站得住的是 ⑩ 的行为层证据
> （领队到集合点距离 20.9 → 10.8 码，同场景对照）和 ⑬ 的「改动确实生效了」（领队坐标落在新集合点）。
> **④通关率**：同一天内 22:19 之前 **0/55 = 0%** → 新集合点批次 **4/16 = 25%** → 加量 **2/24 = 8.3%**，合计 **6/95 = 6.3%**。
> 而**按天看原版通关率是 10 倍级波动**（10-10 **53.6%** / 10-11 34.5% / 10-12 **5.6%** / 10-13 9.4%），今天整天都低，
> 所以拿今天的数据判任何改动的通关率收益都不成立。
> **重新做这条线的正确姿势**：先固定一个「同一天、同二进制、交替 A/B」的对照，再做单变量改动 —— 不要跨天比、不要用带 bug 的聚合脚本。⑪**两个观察层坑**：**`TraceDue()` 的 10 秒窗口是全 action 共享的，会把分支的 trace 完全饿死**（该分支跑了数十秒一行没打出来，差点被我判成「没执行」）→ 判「是否执行」必须用独立计时器或打印判定项取值；**重启 worldserver 必然留下 `finished_at IS NULL` 的孤儿行，而批次轮询靠这一列判忙闲，一行就能卡死整批（当天三次）** → 已把「闭合孤儿行」加进 `restart_realm.sh` / `restart_world.sh`。⑫**验证进展**：**团灭时间窗（ws-W）已验证** ✓ —— realm4 run2444 五人死在 **382/392/410/417/418 s（36 秒窗口）**，老 `allDead` 没抓到、新窗口抓到；ws-Z 与 ws-Y 仍未被触发（93 场回放支持 ws-Z）。 | **进行中（阶段 2）** |
| [魔枢](bosses/heroic-nexus/FIXTURE-SURVEY.md) | [泰蕾斯特拉](bosses/heroic-nexus-telestra/README.md) | 完整链路已有击杀；run409 控制链 3 kill、2 作废。 **ilvl 200 档：5/5 kill、0 死**。 | **当前配置击杀** |
| 同上 | [阿诺姆鲁斯](bosses/heroic-nexus-anomalus/README.md) | 正常规则；300s 档 9/10，420s 档 4/5（不同预算 cohort）。 | **完成** |
| 同上 | [奥莫洛克](bosses/heroic-nexus-ormorok/README.md) | 完整链路 6/8，0 boss-stage wipe；2 场清怪减员。 **ilvl 200 档：5/5 kill、1 死**。 | **当前配置击杀** |
| 同上 | [凯利丝塔萨](bosses/heroic-nexus-keristrasza/README.md) | 隔离形态（三球体 DONE fixture）run422 5/5、零死亡；端到端链式未验。 | **稳定击杀（隔离）** |
| [艾卓-尼鲁布](bosses/heroic-an-run/README.md) | [阿努巴拉克](bosses/heroic-an-anubarak/README.md) | 12-16 入口整本18 次践踏读条无非坦命中。历史单王样本如下。 完整遭遇战有 kill；历史优化与共享层证据见 README。 **ilvl 200 档：53 kill / 61 启动（87%）**；失败为 7 次潜地期间全员脱战致 boss 复位（`SelectVictim` 无目标 evade，战斗引用断开原因未找到，最近 20 场未复现）+ 1 次超时；躲 AoE 无收益。 | **调查中** |
| 同上 | [哈多诺克斯](bosses/heroic-an-hadronox/README.md) | 12-16 入口整本16 场无复位和增援长尾。历史单王样本如下。 完整遭遇（召唤物开怪 + 实例状态确认），ilvl 200 档 + MasterlessAvoidAoe + 坦克离云 + 克里克希尔节点作用域修正：**5/5、0 死，144–189 秒**（run915–919）。此前各 cohort 在 DPS 被克里克希尔节点劫持下测得，已作废。 | **稳定击杀（ilvl 200 档）** |
| 同上 | [克里克希尔](bosses/heroic-an-krikthir/README.md) | 12-16 入口整本10 次落网均有五人保护。历史单王样本如下。 完整遭遇（含 9 只前置守望者）。ilvl 200 档 + 开怪门禁 `PrerequisiteRepullDelaySeconds=20`（raidtest `4790175`）：**17/20 启动 kill**（run950–982，原 15/30）；进入 boss 战后全部击杀。剩余中止为全员脱战时 boss 自身 evade。 | **基本稳定（ilvl 200 档）** |
| [达克萨隆要塞](bosses/heroic-dtk-trollgore/README.md) | Trollgore / [Novos](bosses/heroic-dtk-novos/README.md) / [Tharon'ja](bosses/heroic-dtk-tharonja/README.md) / [King Dred](bosses/heroic-dtk-dred/README.md) | 四 boss 均已有正常规则隔离 boss 战通过；Dred 经共享 LOS 修复后 15/16。 | **完成（boss 机制口径）** |
| 同上 | [整本通关](bosses/heroic-dtk-run/README.md) | **2026-12-14 home-mbp 稳定通关**：`ws-dtk-1213m` 入口整本 b20+b21 连续 16 场全击杀、零死亡、无中止。第一大厅拆两簇、第一簇在拉怪点打（fight=）、北侧呕吐者 pull=22；萨隆亚骷髅嘲讽；正义防御 100 码触发（核心）；德雷德房战栗图腾。跨副本回归 16/16 击杀、2 死（与改动无关）。见 [dtk-run-2026-12-13](../investigations/dtk-run-2026-12-13/FINDINGS.md)。 | **稳定通关（ilvl 200 档）** |
| [古达克](bosses/heroic-gd/README.md) | [斯拉德兰](bosses/heroic-gd-sladran/README.md) | 隔离 boss 战合并后 3/5；平台阵位 0/5 已回退。 **ilvl 200 档：10/10 kill、0 死**（上游同步前 5/5、后 5/5）。 | **完成（ilvl 200 档口径，2026-09-25 用户确认）；normal5 不稳定** |
| 同上 | [莫拉比](bosses/heroic-gd-moorabi/README.md) | 完整遭遇；旧 cohort 16/20，当前局部修复 run685 5/5、零死；不可与旧样本合并称稳定。 **ilvl 200 档：5/5 kill、0 死**。 | **当前配置击杀** |
| 同上 | [德拉克瑞巨像](bosses/heroic-gd-colossus/README.md) | 隔离 boss 战 5/5、零死亡；移除了非机制常驻单位，原生 Mojo 链保留。 | **稳定击杀（隔离）** |
| 同上 | [迦尔达拉](bosses/heroic-gd-galdarah/README.md) | 隔离 boss 战累计 10/10、零死亡；载具移除后骑手仍可能参战，范围已如实记录。 | **稳定击杀（隔离）** |
| 同上 | [凶残的艾克](bosses/heroic-gd-eck/README.md) | 正常规则原生召唤链累计有效 10/10 kill、零死；无 DB spawn 的框架问题已另行记录。 | **完成（boss 机制口径）** |
| [安卡赫特：古代王国](bosses/heroic-ak/README.md)（my-mac） | 纳多克斯 / 塔达拉姆 / 耶戈达 / 阿曼尼塔 / 沃拉兹 | **仅 ilvl 200 档**（用户指定）：纳多克斯 **10/10、0 死**；沃拉兹 **10/10、0 死**；阿曼尼塔 boss 阶段 6/6 kill（含坦克修复前 4 场），但清怪不稳，已定位并修复坦克被被动蘑菇勾走（共享层，待回归）；塔达拉姆场景未打通（清怪路线/连通性）；耶戈达未建（开场信徒是召唤物，需框架支持）。 | **my-mac 逐 boss 线收尾（2026-10-02）**；整本通关由本机 `heroic-ak-run-h5g` 推进 |
| [闪电大厅](bosses/heroic-hol/README.md) | Bjarngrim / Volkhan / Ionar / Loken | **仅 ilvl 200 档**：Bjarngrim **5/5**（0 死，核心脚本副官重召死循环已修 `4048589b3`）、Volkhan **5/5**（0 死）、Ionar **5/5**（0 死）、Loken **5/5**（1 死），均隔离 boss 战、机制已核对触发。 | **完成（ilvl 200 档）** |
| 同上（my-mac） | [整本通关](bosses/heroic-hol-run/README.md) | **2026-11/12 本机四批 3/5、3/5、3/5、2/5**（hol1230-1204）：579 已修，剩 627 拉怪点无视线、1230 先锋击退。历史：**整本通关 4/5**（2026-10-08，100264–100268，已合并；此前约六成，2026-10-06）：加穿行段后 30 场 18 击杀（31–45 分钟）。熔渣坑穿行（`pass`）、守望者大厅逐条触发线等待（`wait`）、比亚格里姆等巡逻走远（`clear=`）、走廊两对先锋只在离固定组最远处拉、沃尔坎前先清西环、艾欧纳 28 码开打。已合并（playerbots `main` = `9e3f00c0`、raidtest `dev` = `e22c46a`）。 | **进行中（阶段 2）** |
| [乌特加德之巅](bosses/heroic-up/README.md) | Svala / Gortok / Skadi / Ymiron | **仅 ilvl 200 档**：Svala **5/5**（1 死，AT 开战+走到开怪点；2026-09-27 核心 Ritual Strike 按 TC 对齐后 run1447–1451 5/5 2 死）、Gortok **5/5**（0 死，宝珠开战）、Ymiron **4/5**（Bane 修复后，隔离）；Skadi **3/6**（鱼叉链已实现 `21fcad00`，完整遭遇；2026-09-27 坦克逐只拉怪 `e925b1b3` + 躲冰霜吐息 `6c69e81e` 后 2/5，一场 1%，BACKLOG 14）。**2026-12-12 入口整本 16/16 击杀 0 死亡**（`ws-up-1212g`，见 [heroic-up-run](bosses/heroic-up-run/README.md)）。 | **整本稳定**（12-12 已合并 main；遗留狼锁定、Gortok 各见 README） |
| 同上（my-mac） | [整本通关](bosses/heroic-up-run/README.md) | **整本通关 5/5**（2026-10-07，100246–100250，26–30 分钟，1–2 死；已合并 playerbots `main` = `f4c90970`）：斯卡迪落地坦克远程嘲讽接住、坦克不躲旋风斩；伊米隆灾祸期间一切打到他的伤害停手；领队去处理暗处缠住队员的怪（共享层）。斯卡迪站位留在触发点：挪到发射器在整本里更差（3/5、推进 0/3），检查点因开局英勇可用而偏乐观。 | **进行中（阶段 2）** |
| [灵魂洪炉](bosses/heroic-fos/README.md) | Bronjahm / Devourer of Souls | **仅 ilvl 200 档**：Bronjahm **4/5**（Corrupt Soul 目标离 boss 25 码 + DPS 直接打碎片）、Devourer **3/5**（哀嚎之魂期间非坦克站 boss 背后），playerbots `fdd4ff99`。 | **基本稳定（ilvl 200 档）** |
| [萨隆矿坑](bosses/heroic-pos/README.md) | Garfrost / Ick / Tyrannus | **仅 ilvl 200 档**：Garfrost **4/5**（2026-09-27：核心永冻按视线对齐 `9c3e797ea` + 坦克 8 层带怪绕岩石 `3aa34c1d`；改前 0/5）；Ick **5/5**（开怪点移近，真因是治疗锚点拴绳而非载具）；近战躲岩石 0/5 已撤回；Tyrannus **5/6**（隔离跳过隧道，script 模式 + AT 开战，bot 未改）。 | **3/3（ilvl 200 档）** |
| [紫罗兰监狱](bosses/heroic-vh/README.md) | Moragg / Erekem / Ichoron / Lavanthor / Xevozz / Zuramat / Cyanigosa | **仅 ilvl 200 档，隔离（夹具放出牢房 boss）**：Ichoron / Lavanthor / Moragg / Erekem / Zuramat 各 **5/5**（0 死），Xevozz **4/5**；Cyanigosa **6/6**（房间中央召出）。 | **7/7 完成（ilvl 200 档，隔离）** |
| 同上（WSL） | [整本通关](bosses/heroic-vh-run/README.md) | 12-15 playerbots `8e7e5287`，b9–11 同版入口 18/18，零死亡、无中止、无事件重开。[VH 调查](../investigations/vh-run-2026-12-15/FINDINGS.md) | 达标，仍需观察增援首击、集合超时和 Xevozz 低血 |
| [净化斯坦索姆](bosses/heroic-cos/README.md) | Meathook / Salramm / Epoch / Mal'Ganis / Infinite Corruptor | **仅 ilvl 200 档，隔离（夹具召出，跳过护送与波次）**：五个 boss 各 **5/5**（0 死）；Mal'Ganis 用投降判据。 | **完成（ilvl 200 档，隔离）** |
| [魔环](bosses/heroic-oculus/README.md) | Drakos / Varos / Urom / Eregos | **仅 ilvl 200 档**：Drakos **5/5**（完整）；Varos **5/5**（地面隔离，非龙战）；Urom **5/5**（内环本体战隔离）；Eregos **2/5**（龙战完整遭遇；骑龙躲 Planar Anomaly `d1181635`，改前 0/14，剩余团灭在 20–30%）。 | **4/4 有击杀（ilvl 200 档；Eregos 不稳定）** |
| 同上（WSL） | [整本通关](bosses/heroic-oculus-run/README.md) | 12-16 [o8–10](../investigations/oc-run-2026-12-16/FINDINGS.md) 连续 18/18，零死亡、无中止，尾王战中零脱骑。 |
| 同上（home-mbp） | [整本通关](bosses/heroic-oculus-run/README.md) | **稳定通关**（2026-12-12 home-mbp）：ws-oc-1212p 入口整本连续 16 场全击杀、零死亡、无中止；提交版本 ws-oc-1212q 确认批 7/8（组长 Eregos 战中丢龙，未查明，约 3/100）；跨副本回归 25/26。证据 [oc-run-2026-12-12](../investigations/oc-run-2026-12-12/FINDINGS.md)。 | **稳定通关（ilvl 200 档）** |
| [冠军的试炼](bosses/heroic-toc5/README.md) | Grand Champions / Eadric / Paletress / Black Knight | **整本（入口起，正常规则）`ws-toc-1209b` 四批 32/32 击杀、仅 1 人次死亡，1209d/1209e 连续两批 8/8 零死亡**（2026-12-09，[FINDINGS](../investigations/toc-run-2026-12-08/FINDINGS.md)；首批 toc-1208b 7/7）；以下为 9 月隔离结果：**仅 ilvl 200 档，隔离**：Eadric **5/5**；Paletress **5/5**（反射护盾修复 `647c9c66` 后，修前 0/3）；Black Knight **5/5**（副本事件开战，正常规则）；Grand Champions 地面阶段 **6/6**（隔离，跳过骑乘，`KillOnInstanceData`）；**完整遭遇（骑乘 + 地面，正常规则）2/5**（2026-09-27：bot 自拿枪上马、拼枪破盾、践踏，`heroic-toc5-champions-h5g`）。 | **整本稳定零死亡（ilvl 200 档，2026-12-09）** |
| [映像大厅](bosses/heroic-hor/README.md) | Falric / Marwyn / Frostsworn General / 巫妖王逃亡 | **整本通关（219 档，英雄入口装等要求）**：2026-12-11 aj219+aj219b、al219+al219b 两次连续 8/8 零死亡；Falric/Marwyn 回血是核心寻路判够不着（核心已修）；见 [hor-run](../investigations/hor-run-2026-12-09/FINDINGS.md)、[regress-2026-12-11](../investigations/regress-2026-12-11/FINDINGS.md)。200 档整本 0/8（装等不够，不再推进）。遗留：逃亡顺劈斩打到远程。 | **4/4（219 档整本）** |
| [岩石大厅](bosses/heroic-hos/README.md) | Krystallus / [Maiden](bosses/heroic-hos-maiden/README.md) / [Tribunal](bosses/heroic-hos-tribunal/README.md) / [Sjonnir](bosses/heroic-hos-sjonnir/README.md) | 历史机制样本：Krystallus 5/5（总2 death，证据边界）；Maiden 隔离 5/5（1 death）；Tribunal r32 1/5 DONE、未完成；Sjonnir **隔离 boss 战 5/5**（fixture 预置 Tribunal DONE+开门；正常规则续链仍框架阻断）；Tribunal ilvl 200 档 5/10。 | **历史隔离/装备口径，不外推当前整本；当前候选未验收** |
| 同上（本机） | [整本通关](bosses/heroic-hos-run/README.md) | 11-14–16 共 17 批 2/5–5/5（D5 4/5、F1 5/5、S1 2/5、T1 4/5，分母独立）；当前代码=T1，已提交 playerbots `49df5c76`。剩余 Tribunal 护卫先杀法师。 | **进行中（阶段 2）** |

## 团队副本 / 非当前队列

| campaign | 当前结论 | 状态 |
|---|---|---|
| [纳克萨玛斯 10 人：帕奇维克](bosses/naxx10-patchwerk/README.md) | **ilvl 200 档，raid10 阵容**：**5/5**（2026-09-28，183–188 秒；副坦不嘲讽主坦 + 近战等副坦 `254e2e67`；大厅小怪按「已清」移除）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：格罗布鲁斯](bosses/naxx10-grobbulus/README.md) | **ilvl 200 档，raid10 阵容**：**5/5**（2026-09-28，231–293 秒，bot 未改；场景移除缝合巨人）。注射爆炸站位可优化。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：格拉斯](bosses/naxx10-gluth/README.md) | **4/5**（2026-09-28 第二轮，330–355 秒，狂暴 360；两坦轮换拉僵尸 `633f2949`）。余量小。 2026-09-29 共享层正义防御改动后回归 **3/6**（1769–1771、1774–1776）：击杀 246–270 秒更快；失败两次撞狂暴（9%、46%）、一次开怪时治疗走位主坦 8 秒阵亡，与改动无关。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：塔迪乌斯](bosses/naxx10-thaddius/README.md) | **5/5**（2026-09-29，227–408 秒；坦克只对落地那只宠物嘲讽、空中不嘲讽 + 平台阶段输出与同步 `24f94443`）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：阿努布雷坎](bosses/naxx10-anubrekhan/README.md) | **4/5**（2026-09-28，161–219 秒，bot 未改；准备点必须在治疗距离内）。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：黑女巫法琳娜](bosses/naxx10-faerlina/README.md) | **4/5**（2026-09-28，121–130 秒，bot 未改；房间小怪按「已清」移除）。寡妇之拥未利用。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：迈克斯纳](bosses/naxx10-maexxna/README.md) | **5/5**（1715–1720）：bot 走穿蛛网的真因是目标 z 陷在地面下、核心纠 z 漏掉表面，共享层 `LiftSunkenDestination`（`1c2bf120`）修；驱毒 + 打茧并守住茧目标（`ffdd3da3`）。 | **通过** |
| [纳克萨玛斯 10 人：瘟疫者诺斯](bosses/naxx10-noth/README.md) | **5/5**（2026-09-28，250–363 秒，0 死，bot 未改，无夹具）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：肮脏的希尔盖](bosses/naxx10-heigan/README.md) | **5/5**（2026-09-28，181–436 秒，bot 未改，无夹具）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：洛欧塞布](bosses/naxx10-loatheb/README.md) | **4/5**（2026-09-28，248–276 秒，bot 未改，无夹具）。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：教官拉苏维奥斯](bosses/naxx10-razuvious/README.md) | **5/5**（2026-09-28，160–237 秒；坦克开怪追敌上限豁免 + 拿仇恨窗口）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：天启四骑士](bosses/naxx10-horsemen/README.md) | **5/5**（1764–1768，232–272 秒）：阵容换恢复德（`raid10-ilvl200-v1-resto`，仅本 boss）；前排两坦按印记层数换、吸引者与副坦治疗开怪前就位（playerbots `6d095444`、共享层正义防御不救坦克 `17815355`）。 | **通过** |
| [纳克萨玛斯 10 人：萨菲隆](bosses/naxx10-sapphiron/README.md) | **5/5**（2026-09-29，243–259 秒；空中散开 + 冰块后方站位修正 + 开场背后站位）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：克尔苏加德](bosses/naxx10-kelthuzad/README.md) | **4/5**（2026-09-28，519–701 秒，bot 未改）。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：哥特克](bosses/naxx10-gothik/README.md) | **5/5**（1801–1805，约 340 秒、全部零死亡）：全员生者一侧不分组，2 分钟时脚本自动开门；猎人远程开怪（raidtest `PullerSlot`）。 | **通过** |

## 口径规则

- “完成”只指本表写明的 campaign 验收范围；当前五人线一般是独立 boss 机制验证，**不是整本自主全清**。
- 隔离、fixture、不同 roster、预算、装备或 binary 的样本单独分 cohort；不得合并成击杀率。
- `kill` 必须由 encounter 的真实完成条件确认；运行中 `aborted/0` 只是占位，不能计结果。
- 新 boss/团队 campaign 依 [`CAMPAIGN-TEMPLATE.md`](CAMPAIGN-TEMPLATE.md) 建副本矩阵，依 [`BOSS-TEMPLATE.md`](BOSS-TEMPLATE.md) 建 encounter 证据记录。
