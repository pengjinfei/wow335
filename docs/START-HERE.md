# 项目接手

[第 61 轮交接](../HANDOFF.md)含三机基线、只读复核命令和下一步。当前已收批，先查法庭正义防御的选人条件。

[英雄五人本缺陷与风险清单](testing/HEROIC-5P-BUGS.md)按编号跟踪证据和修复进度，每轮收批时更新。

2026-12-29 [代码清理与上游同步](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-sync-2026-12-29.md) **是当前基线**：合并上游后两轮各 66/66 通关，64 和 66 场零死亡。core 7e72c8c8f、playerbots 646412d8、raidtest 4d7bcde，二进制 ws-sync-1229b，已推送 fork 并快进合并到主分支（raidtest 为 dev）。两台机器的数据库已升级，旧二进制不能再连。

2026-12-29 **英雄五人本完成。** 同一个二进制连续两轮 66 场全量达标：[第 118 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round118full.md) 66 通关、66 零死亡，[第 119 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round119full.md) 66 通关、65 零死亡，无中止和团灭，没有逻辑缺陷致死。代码冻结：core 02ac5c750、playerbots 7b5fd3fd、raidtest 9e1bd8d，ws-m118-1223。12-29 已推送 fork 并快进合并到主分支（playerbots、管理库 main；core、raidtest 自第 106 轮推送后无新提交）。

2026-12-28 [第 118 轮全量](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round118full.md) **达标：66/66 通关、66 场零死亡**，无中止和团灭，没有逻辑缺陷致死，是最终验收第一轮。代码冻结，[第 119 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round119.md)用同一个二进制 ws-m118-1223 复跑，已达标。core 02ac5c750、playerbots 7b5fd3fd、raidtest 9e1bd8d，已随第 119 轮推送。

2026-12-28 [第 117 轮全量](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round117full.md) 66/66 通关、64 场零死亡，无中止和团灭。矿坑被冰面隔开的三处缺陷（H5-120、H5-121）复验通过。但闪电大厅盗贼死于跟随规则（坦克往回走，盗贼反而迎上去撞巡逻，H5-73），属逻辑缺陷，这轮不计入最终验收。[第 118 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round118.md)已改，全量进行中；达标后同一个二进制再跑一轮，两轮都达标就完成。core 02ac5c750、playerbots 7b5fd3fd、raidtest 9e1bd8d，已随第 119 轮推送。

2026-12-28 [第 114 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round114full.md) **达标：66/66 通关、65 场零死亡**，无中止和团灭。唯一死人的一场是萨隆矿坑：牧师被冰面隔开，两条规则互相推翻，45 秒没治疗（H5-120），属逻辑缺陷，[第 115 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round115.md)改。core 02ac5c750、playerbots d5d29fd1（第 115 轮 4bae80b4）、raidtest 9e1bd8d，已随第 119 轮推送。

2026-12-28 [第 111 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round111full.md) **压线达标：66/66 通关、63 场零死亡**，无中止和团灭。队友挨打时只有坦克和治疗提前加速，开打 10 秒内被抢 40 → 19 次，但牧师首个治疗 2.0 秒，没保住第 109 轮的 1.8。矿坑永冻 15 层以上 0 段（H5-114 销项）。三次死亡机制各不相同：巅峰伊米隆灾祸（H5-115）、冠军的试炼黑骑士标记（H5-116，不改）、盗贼武器技能仇恨（H5-117），[第 113 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round113.md)改前后两项。[第 112 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round112.md)矿坑专项 16/16 零死亡，但坦克 3 次卡在石缝里（H5-118，[结果](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round112pass.md)），并入第 113 轮全量。第 113 轮不达标：岩石大厅法庭战团灭 1 次（H5-119，[结果](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round113full.md)）；修正后专项 8/8 零死亡，[第 114 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round114.md)全量进行中（playerbots d5d29fd1，ws-m114-1223）。**收尾标准（用户 12-28 同意）**：必须修团灭、卡死和明显的逻辑缺陷（致死一次也修），人类也会翻车的机制死亡只记账；全量达标后冻结代码，同一版再跑一轮，两轮都达标即完成。最近达标的是第 111 轮：core 02ac5c750、playerbots 5b829272、raidtest 9e1bd8d，二进制 ws-m111-1223，已随第 119 轮推送。

2026-12-28 [第 109 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round109full.md) **达标：66/66 通关、65 场零死亡**，无中止和团灭。队友挨打时没进战斗的人也快速思考（H5-113），牧师首个治疗 2.1 → 1.8 秒，没到 1.6 的目标；副作用是输出抢先出手，被抢 0.92 → 1.29 次/场，[第 111 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round111.md)改为只给坦克和治疗。唯一一次死亡是萨隆矿坑牧师叠永冻（H5-114），[第 110 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round110.md)改，专项进行中。core 02ac5c750、playerbots 6a05efe8、raidtest 9e1bd8d，二进制 ws-m109-1223，已随第 119 轮推送。

2026-12-27 [第 108 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round108full.md) **达标：66/66 通关、65 场零死亡**，无中止和团灭。近战不再穿过矿坑冰面（H5-112）。唯一一次死亡是斯坦索姆盗贼：没进战斗的队友 1 秒才思考一次，来不及救（H5-113），[第 109 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round109.md)改，全量进行中。core 02ac5c750、playerbots eedf2adc、raidtest 9e1bd8d，二进制 ws-m108-1223，未推送。

2026-12-27 [第 107 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round107full.md) **达标：66/66 通关、66 场零死亡**。跟随时不再站到坦克前面惊醒怪（H5-101，0.59 → 0.24 次/场），矿坑首领拖离冰面。playerbots efec6edc，二进制 ws-m107-1223，未推送。

2026-12-27 [第 106 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round106full.md) **达标：66/66 通关、65 场零死亡**，无中止和团灭。坦克改为先打快被队友超过的怪（H5-110），被抢 1.24 → 0.91/场（第 107、108 轮 1.11、0.92）。当时写的“盗贼多怪顺劈降到 0.65”后两轮没有重现，已更正。唯一一次死亡是萨隆矿坑牧师踩冰面后被点名（H5-112），和改动无关。core 02ac5c750、playerbots c389e5c8、raidtest 9e1bd8d，二进制 ws-m106-1223，12-27 已推送 fork 并快进合并到主分支。

2026-12-27 [第 105 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round105full.md) **达标：66/66 通关、66 场零死亡**，无中止和团灭。魔环躲球（H5-111）基本解决；输出控仇恨（H5-110）法师、萨满见效，盗贼没有，被抢次数只降 17%。core 02ac5c750、playerbots d06f7310、raidtest 9e1bd8d，二进制 ws-m105b-1223，12-27 已推送 fork 并快进合并到主分支。

2026-12-26 [第 104 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round104full.md) **达标：66/66 通关、64 场零死亡**，无中止和团灭。选择性打断（H5-109）销项：每场读完的控制、治疗从 1.61 次降到 0.45，大伤害读条从 3.18 降到 1.80，用时不变。core 02ac5c750、playerbots ff9f2187、raidtest 9e1bd8d，二进制 ws-m104b-1223。

2026-12-26 [第 103 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round103full.md) **达标：66/66 通关、65 场零死亡**，无中止和团灭。core 02ac5c750、playerbots 7d093d87、raidtest 9e1bd8d，二进制 ws-m103-1223，与主分支同一版。唯一的死亡是 H5-109（只打断自己的目标），第 104 轮已改。

2026-12-26 [第 98 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round98full.md) **达标：66/66 通关、66 场零死亡**，无中止和团灭。core 02ac5c750、playerbots 7492a165、raidtest 9e1bd8d，二进制 ws-m98-1223。四个仓库 12-26 已推送 fork 并快进合并到主分支（raidtest 为 dev）。 之后 [第 99 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round99.md) 只改城堡凯雷塞斯的坦克目标，playerbots d0c409e3、二进制 ws-m99-1223，城堡专项 8/8 零死亡；[第 100 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round100.md) 只改英格瓦尔倒地时的跟随，playerbots 8a569ee0、二进制 ws-m100-1223，城堡专项 8/8 零死亡。[第 102 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round102.md) 英格瓦尔倒地时治疗把全队奶满，playerbots 7d093d87、二进制 ws-m102-1223，城堡专项 8/8 零死亡（第 101 轮的大治疗版耗蓝过多，已替换）。第 99–102 轮只跑了城堡专项，12-26 已推送 fork 并快进合并到主分支。

2026-12-25 [第 93 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round93full.md) **达标，没有余量**：66/66 通关、63 场零死亡，无中止和团灭；三次死亡（H5-99、100、101）已在第 94–96 轮改，[第 97 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round91.md)（playerbots 0ba70afb，含前几轮）专项 6/8 未通过，第 98 轮修复。playerbots 59b63c22，二进制 ws-m93-1223，未推送。

2026-12-25 [第 90 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round90full.md) **达标：66/66 通关、66 场零死亡**，无中止和团灭。core 02ac5c750、playerbots ca3f9437、raidtest 9e1bd8d，二进制 ws-m90-1223，未推送。[第 91 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round91.md)改安卡赫特两组连打（H5-96）和后撤惊动没开的怪（H5-97），验证中。

2026-12-25 [第 88 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round88full.md) **达标**：66/66 通关、65 场零死亡，无中止和团灭；唯一死亡是古达克溺水（H5-94，核心寻路漏洞）。[第 89 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round89.md)修灵魂洪炉和矿坑近危，[第 90 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round90.md)修溺水。

2026-12-24 [第 80 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round80full.md) **达标**：66/66 通关、64 场零死亡，无中止和团灭；[专项](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round80.md) 22/22 零死亡。两次死亡（H5-73 复发、H5-69 新起因）在[第 81 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round81.md)修：专项 22/22 通关、1 死（新问题 H5-85）；[第 81 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round81full.md) **66/66 通关、66 场零死亡**。第 82 轮修 H5-85，专项进行中，playerbots b655f82c，二进制 ws-m82-1223，未推送。

2026-12-24 [第 79 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round79full.md) **达标**：66/66 通关、64 场零死亡，无中止和团灭。两次死亡（魔枢追巡逻 H5-82、矿坑误判开战 H5-83）在第 80 轮修。playerbots 1322e334，二进制 ws-m79-1223，未推送。

2026-12-24 [第 78 轮全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round78full.md) **不达标**：65/66 通关，魔环 1 场中止（H5-59），冠军的试炼 3 人各死一次。[第 79 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round79.md)修这两处和 H5-53，补丁审查中，未编译。playerbots 088ba100，未推送。

2026-12-24 [第 70 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round70.md) 22/22 通关、20 场零死亡，法庭一场险些团灭：风暴召唤者停在楼梯顶没人打（H5-74，第 73 轮改）。[第 71 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round71.md) 14/14 通关、1 死，圣女震荡达标，法庭绕背减伤一半但盗贼输出降 30%。[第 72 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round72.md) 15/16 通关，叉状闪电达标，法庭团灭一场（H5-74、75）。[第 73 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round73.md)（022fe746）岩石大厅 6/6 零死亡，召唤者死得更快。[第 74 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round74.md)（a7d170a1）16/16 零死亡，岩石大厅判据达标，映像大厅盗贼贴憎恶太近吃呕吐，第 75 轮改。[第 75 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round75.md)（cbdaacfe）映像大厅 8/8 零死亡，呕吐达标，但干等翻倍、盗贼输出略低于要求。第 74 轮版在 WSL 的 18 场回归已出 1 场团灭（闪电大厅 671 组，H5-76）和 1 场中止（艾卓寻路绕圈，H5-77），[第 76 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round76.md)（核心 09d9cf3ef，playerbots 49a818b8）改核心寻路和一处路线，专项 8/8 零死亡；66 场验收 64 通关、2 死，本机另 2 场因盒盖休眠中止，不算完整验收。两处死因（魔环战后走不出冰区、城堡治疗穿过首领正面）在[第 78 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round78.md)改，专项 8/8 零死亡（[结论](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round78.md)）。[第 77 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round77.md) 盗贼干等和三组集合点专项 16/16 通关、1 死（法庭牧师，H5-53，未改）。66 场验收 11:05 起用同一最终版（核心 09d9cf3ef，playerbots 088ba100，ws-m78-1223，批次 lfull78x、hfull78x、wfull78x）在三台机器上跑。第 74 轮改了所有副本共用的法师规则，66 场全量验收要用最终版整批重跑。未推送，这几轮改过的副本要用最终版重跑验收。

2026-12-24 [第 69 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round69.md) 岩石大厅 16/16 通关、三人各死一次，叉状闪电避让因按法术目标找读条从未触发。[第 70 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round70.md)（playerbots 48e7620f）改按朝向判断，并让闪电大厅先在平台等将军，22 场进行中。[远端全量验收](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-remote66.md) 42/42 通关、39 场零死亡，这两个副本改完后要用新版重跑。

2026-12-24 [第 68 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round68.md) 映像大厅 16/16 零死亡通关，盗贼不再干等，每秒伤害 1088 升到 1473，H5-64 定稿。远端全量验收 42 场进行中。[第 69 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round69.md)改岩石大厅叉状闪电（H5-66）。playerbots f86c5dbd，二进制 ws-m68-1223，未推送。

2026-12-23 [第 67 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round67.md) 映像大厅 14/14 零死亡通关。盗贼吃憎恶正面技能减半，但输出掉 12%，原因是绕不过去或没有背后可站时干等。[第 68 轮](investigations/heroic-unified-2026-12-16/fix31/PLAN-round68.md)让坦克把憎恶归到一面，同时跑全量验收的远端部分。playerbots 4e48a128，二进制 ws-m67-1223，未推送。

2026-12-23 [第 66 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round66.md) 22/22 通关，21 场零死亡。H5-63 已改，三场触发、无副作用，远处救人还没有样本。唯一一次死亡是映像大厅盗贼绕背走进憎恶正面，记为 H5-64，下一步修。playerbots fe83094a，二进制 ws-m66-1223，未推送，未做全量验收。

2026-12-23 [第 65 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round65.md) **66 场全量验收通过**，66 通关，65 场零死亡，无中止和团灭。唯一一次死亡是安卡赫特法师被王子吸血，队友看不见目标站着没去，记为 H5-63，第 66 轮修。playerbots d4a8a444，二进制 ws-m64-1223，未推送。

2026-12-23 [第 64 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round64.md) 22/22 零死亡通关。H5-61 保留，安卡赫特明显减少，法庭几乎没变。下一步第 65 轮用同一版本跑 66 场全量。playerbots d4a8a444，二进制 ws-m64-1223。

2026-12-23 [第 63 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round63.md) 22/22 零死亡通关。H5-60、57 保持，H5-62 没有可验证的样本。下一步第 64 轮 H5-61，新加入的怪先留给坦克。playerbots dc206fd6，二进制 ws-m63-1223。

2026-12-23 [第 62 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round62.md) 21/22 通关，1 死，魔环中止一场。H5-60、57 指标改善，H5-58 无样本，新增 H5-61、62。playerbots 3c8334c4，二进制 ws-m62-1223。

2026-12-23 [第 61 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round61.md) 7/8 零死亡通关，岩石大厅法庭一场五人团灭。古达克坡道和岩石大厅前组各四场接怪符合预期。优先 H5-60 接住冲向治疗的保护者、H5-58 治疗阵亡后的补位。三机已收批，playerbots fa831435，二进制 ws-m60-1223。

2026-12-23 [第 60 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round60.md) 专项 22 场通关，21 场零死亡。魔环一波四死，首查牧师补距离和替补治疗。旧落点对照 8 场零死亡，一次入口桥坠落。新落点规避奥爆 45/45，冰伤仍超标。

2026-12-23 [第 59 轮](investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round59.md) 22 场专项通关 20，17 场零死亡通关。魔环、古达克、岩石大厅各死一人，艾卓、城堡各中止一场。[八轮对比](investigations/heroic-unified-2026-12-16/fix31/TREND.md)显示死亡增量集中在岩石大厅。第 60 轮验证掩体、跳水与城堡接怪，另查坡道越位和碎裂读条。

2026-12-23 [第 58 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round58.md) 16 本 66/66，63 场零死亡，无团灭、中止，通过验收。三机空闲，playerbots 0e27a295。三次死亡均已看回放，优先查伊洛姆战后避险与治疗，再查碎裂叠伤、法庭嘲讽后仇恨。古达克元素掉层与巡逻超时继续独立跟踪。

2026-12-23 [第 57 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round57.md) 21/22 通关，20 场零死亡。古达克巨像战元素掉层中止，保留独立问题。复验 0e27a295。

2026-12-23 [第 56 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round56.md) 16 本 65/66 通关，63 场零死亡，古达克一次团灭。七次死亡已复核。下一阶段验证拉怪取消与短环识别。

2026-12-23 [第 55 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round55.md) 打断、脱战取消范围增益、危险复生专项 22 场全击杀，20 场零死亡。矿坑两次死亡均已复核。沿用 39c9d41e 做全量验收。

2026-12-22 [第 54 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round54.md) 已停止。三项站位改动 252fb2ec 完成 16 本回归，66 场全击杀，零团灭、零中止，60 场零死亡，未达到 63 场门槛。七次死亡已逐例核对，继续前先读结论和缺陷清单。

2026-12-22 [第 53 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round53.md) 三项站位专项 22 场全击杀，21 场零死亡。古达克法师跟随越过坦克。用 252fb2ec 完成同分配跨本复验。

2026-12-22 [第 52 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round52.md) 16 本 66 场全击杀，64 场零死亡，零中止、零团灭。艾卓尼鲁布转向丢视线、达克萨隆贴坦顺劈和古达克治疗回撤优先。

2026-12-22 [第 51 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round51.md) 城堡 22 场全零死亡，没有复现英格瓦台边重击。第 52 轮用 af6c82be 验证 16 本 66 场。

2026-12-22 [第 50 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round50.md) 闪电大厅 22/22 零死亡，符文师 22/22 接战，无跳过。五场冲锋后仍连拉。

2026-12-22 [第 49 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round49.md) 城堡 22/22，20 场零死亡。解咒响应中位 2197 降至 1333 毫秒，40 次命中中 39 次有响应。盗贼两次死亡分别查近战落点与闷棍。下一步验证拉怪计时和平台边缘。

2026-12-22 [第 48 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round48.md) 闪电大厅 22/22，21 场零死亡。N1 仍有两场下层采样，另有一场冲锋连拉死三人、一场 1205 漏怪。城堡驱散和拉怪计时分别验证。

2026-12-22 [第 47 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round47.md) 16 本 66 场全击杀，63 场零死亡，4 次死亡均已复盘。已恢复三机测试和四线程增量编译。接下来先验证 602 网格，再验证队友驱散。

2026-12-22 已恢复，[第 47 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round47.md)沿用 5b3327c4 进行 16 本 66 场回归。H5-30 [同组接战复查](investigations/heroic-unified-2026-12-16/fix30/GROUP-contact.md)将巡逻、坡道和预控分开核验。

2026-12-21 [第 46 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round46.md) 三机 22 场全击杀，无死亡、团灭或中止。当晚按要求暂停。[132 场离线复核](investigations/heroic-unified-2026-12-16/fix30/OFFLINE-round46.md)优先查领队已停步时跟随队员提前接怪。

2026-12-21 [第 45 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round45.md) 21/22，城堡 1031 停滞，水池 11/11 清鱼。[第 46 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round46.md) 验证坦克在视线被挡时横移。

2026-12-21 [第 44 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round44.md) 22/22 零死亡，单撤后 21 次变形先开，旧水边与坡岸均漏鱼。[第 45 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round45.md) 验证首次到位和萨满仇恨。

2026-12-21 [第 43 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round43.md) 21/22，零死亡，古达克拉怪视线中止，7 次放弃水池。[第 44 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round44.md) 两个对照和选怪验证。

2026-12-21 [第 42 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round42.md) 22/22，21 场零死亡。达克萨隆治疗下坡折返，牧坦死亡。[第 43 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round43.md) 复核转标、治疗视线、集合、弹道和坡岸。

2026-12-21 [第 41 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round41.md) 21/22 击杀，零死，达克萨隆脱战骷髅中止。[第 42 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round42.md) 分开检验转火顺序和西岸集合。

2026-12-21 [第 40 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round40.md) 撤回组 16 场、岸上拉怪组 6 场分别零死亡。[第 41 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round41.md) 复验中立误标、坦克先接和过桥前上岸。

2026-12-21 [第 39 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round39.md) 候选 15/16 击杀，6 死、1 团灭。脱战旧骷髅阻断转火。[第 40 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round40.md) 单撤 3415f3bd，复跑两台 Mac 的 16 场。

2026-12-21 [第 38 轮](investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round38.md) 回退组 6/6 零死亡击杀，候选组 16/16 击杀，2 死。水中回拉改善，预控未通过。[第 39 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round39.md) 分开验证坦克先接怪与治疗保留防恐。

2026-12-21 [第 37 轮专项](investigations/heroic-unified-2026-12-16/fix30/FINDINGS.md) 14/22 击杀，8 次古达克干岸卡位，零死亡。已撤回该站位。[第 38 轮](investigations/heroic-unified-2026-12-16/fix30/PLAN-round38.md) WSL 只回退站位，两台 Mac 验证跨本改动。详见清单 H5-01 至 05、22、23。

2026-12-21 [英雄统一回归第 36 轮通过](investigations/heroic-unified-2026-12-16/fix29/FINDINGS-round36.md)。ws-m42-1220，playerbots `68af7efe`。16 本 66 场全部零死亡击杀，三台已空闲。首次本机启动 lm1 中断，整批重跑为 lm1r，遗留 ID 见 chain_x.sh。下一步优先验证古达克 377 单蛇干岸接战。

2026-12-21 英雄统一回归第 35 轮 [44/44 击杀，41 场零死亡](investigations/heroic-unified-2026-12-16/fix29/FINDINGS.md)。三次死亡复核为古达克 418 巡逻、699 预控开怪、达克萨隆大厅回拉后雷霆风暴抢仇恨。

2026-12-19 夜 第二十轮回归跑完（[结论](investigations/heroic-unified-2026-12-16/fix25/FINDINGS.md)，ws-m26-1219，playerbots `3874f040`）：64 场 63 击杀 1 团灭、零死亡 61 场，因 1 次团灭未通过。三处失败（矿坑第二次伏击团灭、安卡赫特巡逻、之巅旋风斩）立项为第二十四轮（[方案和第一批结果](investigations/heroic-unified-2026-12-16/fix27/PLAN.md)）；紫罗兰监狱开怪第二十一到二十六轮见 [fix26](investigations/heroic-unified-2026-12-16/fix26/FINDINGS.md)。全部只在本地，未推送。

2026-12-19 傍晚 第二十轮在 home-mbp 开跑（[方案](investigations/heroic-unified-2026-12-16/fix25/PLAN.md)，ws-m26-1219，playerbots `3874f040` 本地未推送）：安卡赫特放行移动中的暗影冲撞躲避、紫罗兰监狱补“等候时不走向目标”的找门范围；随后接 64 场全副本回归 hf1–hf8（home-mbp 进不了映像大厅，那 4 路改给安卡赫特和紫罗兰监狱）。结果未出。

2026-12-20 英雄统一回归第三十轮（[结论](investigations/heroic-unified-2026-12-16/fix28/FINDINGS-round30.md)，ws-m37-1220，三台 66 场全副本回归）：65 击杀、1 中止、3 人次死亡，没过关。拉怪结束判据改成只在 40 码内成立，安卡赫特坦克下楼就地开打 0/5，保留。失败四处都与改动无关：魔环 431 号怪群被动引怪、冠军的试炼回忆阶段恐惧、古达克毒性新星躲避走不动、魔环入口盗贼跟随移动掉下平台；前三项的修法在第三十一轮（[方案](investigations/heroic-unified-2026-12-16/fix28/PLAN.md)，playerbots `00d4995b`，本地，未推送），第四项待审查。

2026-12-19 英雄统一回归第十九轮（[结论](investigations/heroic-unified-2026-12-16/fix24/FINDINGS.md)，ws-m25-1219，playerbots `658903d4`，只在 home-mbp）：24 场 24 击杀、全部零死亡（紫罗兰监狱 16、安卡赫特 8）。两项紫罗兰监狱改动的计数都没达到目标：守护者等人 8 秒没让“接住守护者前出门的队”变少（晚接住的原因是每来一队就退回集合点的循环）；“等候时不走向目标”有一个找门范围的洞。岩石大厅击退穿地板的核心补丁审查没过，已撤，记为偶发遗留（919 场 1 次）。

2026-12-19 英雄统一回归第十八轮（[紫罗兰监狱](investigations/heroic-unified-2026-12-16/fix22/FINDINGS.md)、[安卡赫特](investigations/heroic-unified-2026-12-16/fix23/FINDINGS.md)，ws-m24-1219，playerbots `b6dc41d9`）：紫罗兰监狱 32 场 32 击杀、31 场零死亡，死的 1 次是没进战斗的牧师走到门上；安卡赫特 16 场全击杀零死亡，但暗影冲撞记住落点没生效（打到人的施法 47%，基线 48%），原因是上游一条乘数在 bot 移动时禁掉了躲避。

2026-12-19 英雄统一回归第十七轮（[瞬发物品](investigations/heroic-unified-2026-12-16/fix20/FINDINGS.md)、[紫罗兰监狱](investigations/heroic-unified-2026-12-16/fix21/FINDINGS.md)，ws-m22-1219，playerbots `cb273a44`）：48 场 46 击杀、45 场零死亡。瞬发物品边走边用达到目标（为用物品停下 0 次，基线 25/176 场）。紫罗兰监狱出怪前退开改强制移动保留；治疗换到坦克看得见的点造成一次团灭，已撤回（`33dba496`）。

2026-12-19 英雄统一回归第十六轮（[结论](investigations/heroic-unified-2026-12-16/fix19/FINDINGS.md)，ws-m21-1219，playerbots `249bbff0` 本地未推送）：44 场 44 击杀、43 场零死亡（魔枢 22/22、紫罗兰监狱 21/22）。魔枢奥莫洛克前巡逻组的拉怪点前移后，其他人留在后面 20/22、坦克到点等 5–24 秒（上一轮白等 167–246 秒）、时长回到 45.1 分。紫罗兰监狱“坦克在门 30 码内其他人退开”只管住一半（门附近 12 次里 4 次仍有人在 23 码内）；死的 1 次是牧师等在看不见坦克的台阶上、出怪时走上门，修法（[方案](investigations/heroic-unified-2026-12-16/fix21/PLAN.md)）并入第十七轮。第十七轮（`ws-m22-1219`，playerbots `cb273a44`）另含共享层一项：瞬发物品边走边用（[方案和审查](investigations/heroic-unified-2026-12-16/fix20/PLAN.md)；176 场回归里为用法力宝石或药水停步 25 次，10 次打断移动类动作；最初写的 423/63 是口径错了，已更正），三台在跑。

2026-12-19 英雄统一回归第十五轮（[结论](investigations/heroic-unified-2026-12-16/fix18/FINDINGS.md)，ws-m20-1219，playerbots `e02ebe85` 本地未推送）：52 场 52 击杀、50 场零死亡（安卡赫特 20/20、紫罗兰监狱 19/20、魔枢 11/12）。安卡赫特巡逻先打非坦克 6/31 → 0/20；谢沃兹远程不再站在他 11 码内、球不再炸到远程；紫罗兰监狱坦克贴门时其他人退到 23 码外 11/12 → 0/5。魔枢巡逻组拉怪点设远了，每场白等约 3 分钟，和“坦克离门 20 码外规则不生效”一起在第十六轮改（[方案](investigations/heroic-unified-2026-12-16/fix19/PLAN.md)，ws-m21-1219，三台在跑）。遗留：遗忘者暗影冲撞 32 场打到非坦克 41 人次（没死人）、躲避移动中途停下后 5 秒内不重新起步。

2026-12-19 晨 [16 本统一回归](investigations/heroic-unified-2026-12-16/regress/FINDINGS.md)（`ws-m17-1218`，三台各一轮）：176 场 172 击杀，4 场中止都是 home-mbp 映像大厅进本被拒（环境）；有效 172 场里 164 场零死亡（95.3%，和 12-16 基线的 61/64 相同），8 场死 11 人次，没有团灭。前十四轮修过的位置没有再死人，死亡换到了别处：安卡赫特 2 场、紫罗兰监狱 2 场、魔枢/矿坑/洪炉/岩石大厅各 1 场。第十五轮（[fix18/PLAN.md](investigations/heroic-unified-2026-12-16/fix18/PLAN.md)，六项，playerbots 分支 `heroic-r14` `e02ebe85`、管理库 `cc33a313`，都未推送）针对其中 5 场，`ws-m20-1219` 三台在跑。

2026-12-17 本机[英雄五人本统一筛查](investigations/heroic-unified-2026-12-16/FINDINGS.md)：四库 fork 主干 64 场全击杀、61 场零死亡、3 人次死亡。三次死亡各有一个共享层根因（嘲讽空档、群伤时上盾压过救人、驱散被公共冷却饿死）。修复版 `ws-f2-1217`（playerbots 本地分支 `heroic-regress-2026-12-16` `5012bcc6`，未推送）16 场零死亡，同版本验收批见 [accept/PLAN.md](investigations/heroic-unified-2026-12-16/accept/PLAN.md)。

2026-12-18 夜 第十四轮（playerbots 分支 `heroic-r14` `94806c6b`，只改之巅路线，未推送）：一层坡道口的 pack 606 排到上坡之前。之巅 14/14 击杀、全部零死亡；坡道口那组先清 38/170 → 14/14。见 [fix17/FINDINGS.md](investigations/heroic-unified-2026-12-16/fix17/FINDINGS.md)。三台随后各跑一轮 16 本统一回归（本机 u1–u8、home-mbp hu1–hu8、WSL wu1–wu8）。
2026-12-18 第十三轮（`ws-m17-1218`，playerbots `577e40b8` 本地提交未推送）：伊米隆改到大厅中间打、队伍留在南侧，走船时近战不追。之巅 22/22 击杀、21 零死亡；走船撞灾祸时非坦克单次吃 ≥1 万 6/48 → 0/96，坦克追船 107/119 → 4/88。唯一死亡是一二层坡道口 pack 606 被队员抄近路惊动（170 场里同形态 16 场）。见 [fix16/FINDINGS.md](investigations/heroic-unified-2026-12-16/fix16/FINDINGS.md)。本机随后用同一版本跑 16 本 × 4 场统一回归（u1–u8）。
2026-12-18 英雄统一回归第十二轮（[结论](investigations/heroic-unified-2026-12-16/fix15/FINDINGS.md)，ws-m16-1218）：22 场 22 击杀、21 场零死亡（之巅 10、达克萨隆 4、闪电大厅 4、古达克 4）。等巡逻走开改成站在集合点等（共享层，已审查）：之巅下层大厅巡逻先开怪 81/138 → 0/10。之巅萨满对狂战士放战栗图腾：恐惧时长中位 4 → 2 秒，跑出 15 码以上 48/191 → 0/28。唯一死亡是伊米隆灾祸（旧问题）：诊断显示退不开是因为被亡者尖啸昏迷，远程站在灵魂船停靠点 10 码内（未修）。提交只在本地（playerbots 1ee344ea）。

2026-12-18 英雄统一回归第十一轮（[结论](investigations/heroic-unified-2026-12-16/fix14/FINDINGS.md)，ws-m15-1218）：22 场 22 击杀、20 场零死亡（之巅 15、安卡赫特 6、映像大厅 1）。斯卡迪吐息改成看龙飞向哪一侧就换边：吐息开始时还站在被喷一半 0.86 → 0.02 人次/次，单次吃 1 万以上 48/123 场 → 0/15。之巅 761 等待 120 → 15 秒。之巅 2 场死 5 人次，都是旧问题：伊米隆灾祸退不开、下层大厅坦克被恐惧跑进下一组（未修）。提交只在本地（playerbots ce206912）。

2026-12-18 英雄统一回归第十轮（[结论](investigations/heroic-unified-2026-12-16/fix13/FINDINGS.md)，ws-m14b-1218）：22 场 22 击杀、21 场零死亡。没写集合点的首领改成走上去打，城堡三首领开打后施法者贴着坦克 14–15/15 → 0/4；古达克桥面网格补了两条连接，犀牛 5/5 走到石台；斯瓦拉 10 层停手后没人超过 14 层；之巅 761 第一个目标不是坦克 33/130 → 0/5（多花约 2 分钟）。之巅死 1 人（斯卡迪吐息，读条期间不 tick，旧机制，未修）。第九轮（控制闸门不等够不着的控制）见 [fix12](investigations/heroic-unified-2026-12-16/fix12/FINDINGS.md)。提交都只在本地（playerbots 0a601ded、核心 88887664e）。

2026-12-18 英雄统一回归第八轮（之巅/城堡/古达克，[结论](investigations/heroic-unified-2026-12-16/fix11/FINDINGS.md)）：之巅 pack 1158 集合点后移后非坦克先挨打 0.95 → 0.11 次/场；停步点按仇恨半径外推后三本近档非坦克先挨打减半以上（playerbots `2d4a27d1`，本地，未推送），22 场 21 击杀、2 人次死亡均与改动无关；代价是城堡每场慢约 3 分钟，其中控制闸门白等够不着的控制约 40 秒，修法见 [第九轮方案](investigations/heroic-unified-2026-12-16/fix12/PLAN.md)。遗留：古达克升起平台下落水致一场中止、斯瓦拉献祭叠层。

2026-12-18 英雄统一回归第七轮（之巅为主，[结论](investigations/heroic-unified-2026-12-16/fix10/FINDINGS.md)）：停步点改取路径上的点后 pack 650 不再被放弃（7/44 → 0/38），灾祸和戈托克弧形重击不再打到远程；修正版 playerbots `4ad7df12`（本地，未推送）之巅 22 场 21 场零死亡，剩下一次是 pack 1158 集合点在巡逻仇恨半径内（下一轮候选）。喝水唤醒没被触发过，未验证。

2026-12-16 [英雄魔环入口复验](investigations/oc-run-2026-12-16/FINDINGS.md)通过。WSL 同版 18/18，零死亡、无中止、尾王战中零脱骑。翡翠龙最低采样 43.7%。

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
| 岩石大厅 | **16/16 击杀、0 死亡**（h40+h41，`ws-hos-1215i`，12-15 本机；已推送 playerbots `6776da09`） | PoS 第二次伏击已复验通过。AN 两项已复验通过 | [hos-run](investigations/hos-run-2026-12-14/FINDINGS.md)、[回归](investigations/regress-hos-2026-12-15/FINDINGS.md) |
| 紫罗兰监狱 | **18/18 击杀、零死亡、无重开**（12-15 Windows WSL，`ws-vh-1215g`，已推送 playerbots `8e7e5287`） | 增援首秒集火、重复条目超时、Xevozz 低血 | [整本记录](testing/bosses/heroic-vh-run/README.md) |
| 魔枢 | **同版连续 18/18，零死亡、零中止**（12-17 WSL n19–n21） | 1640 无跳过，644 仍有非坦爆发承伤 | [魔枢](testing/bosses/heroic-nexus-run/README.md)、[验收记录](investigations/nexus-run-2026-12-17/FINDINGS.md) |
| 闪电大厅 | home-mbp r35+r36 16/16，1 死亡、1 跳过 | 1180 已修，双蒸汽仍有跨组连喷 | [HoL](testing/bosses/heroic-hol-run/README.md) |
| 艾卓-尼鲁布 | **16/16 击杀、0 死亡、0 中止**（i1+i2，ws-an-1216h，12-16 本机） | playerbots `d7f8a020`。关注散兵背刺与首王蜂群 | [本次复验](investigations/an-regress-2026-12-16/FINDINGS.md)、[12-12 基线](investigations/an-run-2026-12-11/FINDINGS.md) |
| 灵魂洪炉 | **16/16 击杀、0 死亡**（fos_k9 b1+b2，`ws-fos-1212t`，12-13 home-mbp；已合并推送） | 盗贼闷棍从不成功（路线 cc=0 绕开）；戒律牧师只刷盾 | [FoS](testing/bosses/heroic-fos-run/README.md)、[fos-run](investigations/fos-run-2026-12-12/FINDINGS.md) |
| 萨隆矿坑 | **16/16 击杀、零死亡、零中止**（12-16 本机 k1 + k2） | [第二次伏击复验](investigations/pos-ambush-2026-12-15/FINDINGS.md)上下层 32 波零死，后续回归留意躲圈后治疗距离 | [PoS](testing/bosses/heroic-pos/README.md) |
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
- 2026-12-13 home-mbp 乌特加德城堡**稳定通关**：ws-uk-1213j 入口整本 b12+b13 连续 16 场全击杀、零死亡、无中止（首次达到结项标准）。路线 F1–F4/F6（熔炉房拉怪点）；共享层：拉怪结束判据 F5/F8/F9、盗贼闷棍按真人接近（警觉半径、从背后、扰乱转身、等待点）F12、萨满净化攻击者增益 F13；UK 层：灾祸打击治疗门 F10、黑暗粉碎避让 F11、原始幼龙非坦克站侧后且查地面 F14b。12-13 已合并推送 fork（playerbots `e4031b7d`）。最终二进制跨副本回归 16 场 15 击杀；HoR 中止 1 场是 realm 6 角色缺准入任务 24710/24712（环境）；死亡 4 人次（VH 传送门刷在牧师旁、HoL 坦克副目标仇恨、AK 塔达拉姆拥抱、HoL 艾欧纳尔火花），都不在改动路径上。遗留：1729 幼龙先打非坦克、加怪时坦克换目标、闷棍成功率低等，见 [uk-run-2026-12-13](investigations/uk-run-2026-12-13/FINDINGS.md)、[regress-uk-2026-12-13](investigations/regress-uk-2026-12-13/FINDINGS.md)。
- 2026-12-13 Windows WSL 闪电大厅**稳定通关**：hol_579 + hol_spotover 连续 12 场全击杀、零死亡、无中止（用户定的判据：一批 6/6 零死亡）。路线：坡底等待、1160/627/579 拉怪点按视线和游走范围重选、655 挂在 627 后；HoL 层：洛肯新星逃离先验路径、艾欧纳火花在治疗射程内风筝。共享层：pass 段被打的掉队者算在战斗（只有 HoL 路线有 pass）、队伍被打时不吃喝、拉怪点等满后走过去拉（领队打架 >10 s 才重新计时）。跨副本回归 reg_a/b/c 15/18：魔枢 1181 卡死（10–11 月已有）、AK 暮光厅团灭（已知）、魔枢 1676 卡死（1212m 引入，1212n 修正后 3/3）。playerbots `eeea9fd6`（合并 fork main 后 `2165996f`）。见 [hol-run](investigations/hol-run-2026-12-12/FINDINGS.md)。
- 2026-12-16 本机[艾卓-尼鲁布](investigations/an-regress-2026-12-16/FINDINGS.md) 从入口连续 16 场零死亡、零中止。南坡清三组再等王织网，尾王门内集合，践踏读条不跟随回追，贴身背面也躲。共享层保留进行中的集合移动。跨副本 X1 8/8，矿坑 1376 盗贼先引两只战士死亡一次。playerbots 主干 `d7f8a020`，a1 三条中断记录见调查。
- 2026-12-15 本机岩石大厅**稳定通关**：ws-hos-1215i 入口整本 h40+h41 连续 16 场全击杀、零死亡、无中止。Tribunal 按攻略站位（坦克守楼梯脚、远程在房间里 20 码外），不追楼梯上的唤雷者、坦克只在半血以上去打停在楼梯脚的；近战躲护卫顺劈；躲黑暗物质先断自己的读条、落点靠集合点；构造体短路、圣女悲伤风暴各有躲避。共享层只改一处：自己和主坦克同处迷惑/可打断昏迷时不放人人为己（取代 AN 克里克希尔专用乘数）。跨副本回归 32 场 30 击杀：PoS 第二次伏击 r3 团灭、r4 死 4（[12-16 复验 16 场零死亡](investigations/pos-ambush-2026-12-15/FINDINGS.md)）、AN 哈多诺克斯团灭（12-16 在 AN 分支复验通过），均无迷惑/昏迷光环、不经过本次改动。见 [hos-run](investigations/hos-run-2026-12-14/FINDINGS.md)、[regress-hos](investigations/regress-hos-2026-12-15/FINDINGS.md)；原始数据在 `../wow335-data/investigations/`。
- 2026-12-15 home-mbp 闪电大厅**标准结项**：`ws-hol-t2` 加路线 V7 加 602 新导航网格，b23+b24 连续 16 场全击杀、零死亡、无中止。从 main 起共跑 24 批 192 场。死因按顺序清掉：巡逻巨人、坡顶 627/655 巡逻、泰坦先锋毒矛、1180 先开非坦克、熔渣坑掉到下层网格、579 集合点吸到坡下、艾欧纳火花。改动都只在 HoL（路线、`src/Ai/Dungeon/HoL/`、602 网格 `walkableHeight 13`），没做跨副本回归；全部未提交。遗留 7 项（627 拉怪点在火元素激怒范围内、雕像唤醒、700/沃尔坎、火花波动等），见 [hol-run-2026-12-14](investigations/hol-run-2026-12-14/FINDINGS.md)。
- 2026-12-13 Windows WSL 魔枢**通关**：nx_spike 6/6 击杀、零死亡、无中止（`ws-nexus-1213d`）。魔枢层：裂隙目标只在阿诺玛鲁斯战生效（1181 卡死根因：路边裂隙与 dps assist 每刻互抢目标）、奥莫洛克尖刺立着时只从尖刺里走出。共享层：拉怪点等待只在领队离开 40 码后回来或死亡后重新计时（修正 HoL 线 2165996f 在魔枢 1640 的卡死）。回归 6 本有拉怪点的副本 6/6 击杀、2 死（与改动无关）。见 [nexus-run](investigations/nexus-run-2026-12-13/FINDINGS.md)。
- 2026-12-13 本机英雄安卡赫特整本**稳定通关**（分支 ak-2026-12-13，已合并 fork main 并推送）：
  - **结项**：b18+b19（ws-ak-1213r）连续 16 场全击杀、零死亡、零中止。
  - 修过的机制：1180 巡逻拉怪点、塔达拉姆之眼反制与死亡 Shadowfury（盗贼佯攻在潜行时不用）、火焰球选边、烈焰风暴躲避、暮光 Darkcaster 对峙、697 崖边样条落坑（共享层 `SplineIntoPit`）、245 和 1897 改在怪身边打。
  - 拉怪层与 UK F5/F8/F9 逐字相同；已接到 fork main 2165996f（UK+HoL，无冲突），b20（ws-ak-1213s）8/8 死 1（1897，已改路线）。
  - 跨副本回归（ws-ak-1213s，32 场）31/32，唯一未击杀为 HoS Tribunal 团灭；5 人次死亡都在各本已知段，倒推不经过 AK 共享层改动，见 [regress-ak-2026-12-13](investigations/regress-ak-2026-12-13/FINDINGS.md)；过程见 [ak-run-2026-12-13](investigations/ak-run-2026-12-13/FINDINGS.md)。
  - 合并 fork main e9344565（魔枢拉怪点等待修法）后只编译确认，用户定不再回归。
- 2026-12-14 home-mbp 达克萨隆要塞**稳定通关**：ws-dtk-1213m 入口整本 b20+b21 连续 16 场全击杀、零死亡、无中止（首次达到结项标准）。DTK 层：萨隆亚骷髅嘲讽名字错（T1）且排在骨甲后（T8）、尸体爆炸只躲带光环的尸体（T4）、德雷德咆哮前萨满放战栗图腾（T12）；路线：第一大厅两簇 cc=0 拆开、第一簇等在第二簇集合点并在拉怪点打（T11/T11d）、北侧呕吐者 pull=22（T11c）、1207/1304 拉怪点。共享层（均经独立审查）：副本里火元素图腾只对 boss（F1）、自动射击不打断移动（T10）、避地面 AoE 先打断自己的引导（T13）；核心：正义防御触发的 31980 不再把 100 码内战斗中的怪全拉来（F2）。最终二进制跨副本回归 16/16 击杀、无中止，死亡 2 人次（VH 传送门怪刷在盗贼身上、HoS 盗贼站施法者正面吃分叉闪电），都不在改动路径上。遗留：第二簇也在队伍集合点上打、诺沃斯一阶段脱战去拾取、非引导时吃满暴风雪三跳。见 [dtk-run-2026-12-13](investigations/dtk-run-2026-12-13/FINDINGS.md)、[regress-dtk-2026-12-13](investigations/regress-dtk-2026-12-13/FINDINGS.md)。

- 2026-12-15 Windows WSL 紫罗兰监狱 b9–11 同版入口 18/18，零死亡、无中止、无事件重开。达标，仍需观察增援首击、集合超时和 Xevozz 低血。见 [VH 调查](investigations/vh-run-2026-12-15/FINDINGS.md)。

## 下一步（待用户定）

1. 2026-12-17 home-mbp，ws-hol-risk35，英雄 200 档、100 ms。r35+r36 同版 16/16 通关，1 死亡、1 跳过。1180 寻路修复后 32 场未再卡住。全图蒸汽非坦正伤从 76 次降至 15 次，仍有 1 次跨组连喷。下一步核对移动决策和坦克击退落点。 见[调查结果](investigations/hol-risk-2026-12-15/RESULTS.md)。
2. HoL 追查 627 被发现后追击、700 补拉前的移动目标，另保留 1230 击退方向和距离的核查。
3. 魔枢 Magus 入口卡死：需在 DungeonRunActions.cpp fighting/holder 分支加 trace（要编译）。

## 规则

- 一次一个变量，每批至少 5 场；12:00 每日重置在测试机上由重启脚本关掉（需要本机有标记文件 `azerothcore-wotlk/env/dist/etc/no-daily-instance-reset`，脚本启动前把 `instance_reset` 推后一年；没有标记就照常重置，启动输出会提示；重置钟点 2026-12-08 起改为北京时间 04:00，`Instance.ResetTimeHour = 20`，按 UTC 计）；Mac 插电开盖（电池上 caffeinate 无效），跑时监控电源。
- 不改装备/作弊/难度/补给，不预清 NPC，不同步上游；编译、推送须征得同意。
- 查库只用只读账号（home-mbp 用 codex_ro，本机 PoS 用 codex_pos_ro）。长期配置 ~/.config/wow335/mysql-ro.cnf 不入库，放在 /private/tmp 私有目录的临时副本用完删除。
- 批次分析：`python3 tools/runlab/segments.py --route <route> <批次目录>`；单场回放 `tools/runlab/replay.py`。

[11-14 HoS 交接](testing/HANDOVER-2026-11-14-HOS.md) · [上一版入口（HoS D1–V1 批次表）](testing/archive/START-HERE-2026-11-14-hos-batches.md) · [Boss 台账](testing/BOSS-LEDGER.md) · [测试文档规则](testing/README.md)
