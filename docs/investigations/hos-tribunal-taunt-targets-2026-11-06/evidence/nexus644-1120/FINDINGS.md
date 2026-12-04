# nexus644-1120 结果

整本 4/5 击杀（realm1/2/3/5），0 团灭，1 中止（realm4，卡住）。09:47–09:52 断电 5.5 分钟，pmset 无 Sleep，最大 Update time diff 164 ms，批次有效。

## pack 644 拉怪点 544,96（本批唯一变量）

- 打到 644 的 4 场全部是"晚连"：726 在 +48–56 s 接上坦克（20–26 码），644 已死，0 死亡。
- 早连 0 场（前两批 6/15，其中 3 团灭）；644 开打后队员离 726 最近 26 码起（前两批 14–22 码）。
- 拉怪点等待 trace 0 条：视线没有回退。

## realm4 中止：入口 Azure Magus 卡住（与本改动无关，along 164 早于 644）

- Azure Magus（126452）在 13/15 场开场约 25 s 就在 (221.9,-26.6) 接上非坦克队员，坦克同时在前方 (279.7,-4) 打 Azure Warder。
- realm1 等：坦克打完 Warder 后约 54 s 往回走，Magus 被一起打掉。
- realm4：坦克打完 Warder 后停在原地，日志反复 "waiting: <队员> 4x yd away"；3 名队员与 Magus 打了 500 s（血量 84%→31%），坦克始终 57.5 码外未参战，stall_abort 于 529 s。
- 待查：为何坦克在 realm4 没有回去；为何 3 人打 Magus 掉血这么慢。

## 补查：realm4 Magus 卡住（只读，2026-11-20）

- Azure Magus（126452，SmartAI 远程施法，巡逻 MovementType 2）开场约 25 s 接上队员，近 15 场 13 场如此，通常无害。
- realm4：只有牧师在打 Magus（500 s 打出 7.2 万，承伤 63.8 万全靠自疗）。贼在 19 码外不动：reach melee 被追敌上限拒绝 890 次
  （reach-leash anchor=坦克 anchorDist≈59–62 > leash 38.5，ReachTargetActions.cpp IsChaseLeashed），出手全部 OUT_OF_RANGE(97)。
- 领队 529 s 里执行推进 244 次、失败 240 次，原地不动，等待原因一直是"贼 49 码外"。DungeonRunActions.cpp 已有"走向正在被打的队员"
  （run 1936，同一只 Magus）与 15 s 后"走向缠住队员的怪"两段；realm4 两段都没有生效，后者的 trace 0 条。没有直接日志能区分是
  fighting 为空（牧师攻击者列表为空）还是 MoveTo 被拒——要再加一条 trace 才能定。
- 频率：所有留存批次里 Nexus 入口这个位置只卡过这 1 次（run 2546）。

## 补查：pack 407 reach pull 失败（只读，2026-11-20）

- 本批 realm1 15 次、realm3 17 次，realm2/5 0 次；全部是 Horde Ranger（26801）。
- Ranger 126666 在出生点 (389.5,148.7) 原地 25 码射坦克，不跑过来。坦克"拉中"后，return to pull position（目标在战斗中就回拉怪点）
  把坦克带回 316–326，Ranger 不跟；reach pull 又把坦克带向 358–364。来回约 20 s 后坦克贴上去近战（realm1 215.9 s victim=110）。
- 影响：近 15 场 0 死亡、0 团灭，只浪费约 20 s。真人做法是断视线让远程怪走过来；要修得改代码（拉中后目标原地不动 N 秒就别回拉怪点），优先级低。
