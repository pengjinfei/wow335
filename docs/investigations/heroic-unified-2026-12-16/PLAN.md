# 英雄五人本统一筛查 · 2026-12-16

依据：[交接文档](../../testing/HANDOVER-2026-12-16-HEROIC.md) P0。16 本各 4 场共 64 场，同一构建，期间不改任何行为输入。
这是筛查，不是验收：每本 4 场只能排出修复顺序，不能判稳定。

## 冻结输入

| 项 | 值 |
|---|---|
| 二进制 | `var/bin/ws-u1-1216`，sha256 `04bfead7…acbc3981` |
| 核心 | `fc3f07418`（mine/main），工作区干净 |
| mod-playerbots | `d7f8a020`（mine/main），工作区干净 |
| mod-raidtest | `9e1bd8d`（origin/dev），工作区干净。比 AN 验收用的 `7fc00f3` 多一个魔环载具观测提交，只动 `AttemptObserver.cpp` |
| 构建 | 增量 `-j4`，只重编 `GitRevision.cpp`、`AttemptObserver.cpp`，无告警无错误 |
| 配置 | 八路共用 `playerbots.conf`：`CombatReactDelayWithoutMaster = 100`、`DynamicReactDelay = 0`、`PerfMonEnabled = 0` |
| 场景 | 15 本 `heroic-<本>-run-h5g`（200 档），映像大厅 `heroic-hor-run-h219`（219 档）。部署文件与 raidtest `9e1bd8d` 的 `conf/*.dist` 逐字节相同 |
| 净化斯坦索姆 | 沿用 `FixtureInstanceData=0:3,6:2` 跳过开场，不覆盖粮箱和开场剧情 |

路线、场景、阵容、配置的 sha256 由 `run.py` 预检写入每批 `inputs.json`，批后复核未漂移。

## 派发表（列 = realm）

| 批次 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| r1 | pos | an | nexus | cos | hol | ak | up | hos |
| r2 | vh | oc | dtk | gd | uk | fos | toc | hor |
| r3 | up | hos | pos | an | nexus | cos | hol | ak |
| r4 | toc | hor | vh | oc | dtk | gd | uk | fos |
| r5 | hol | ak | up | hos | pos | an | nexus | cos |
| r6 | uk | fos | toc | hor | vh | oc | dtk | gd |
| r7 | nexus | cos | hol | ak | up | hos | pos | an |
| r8 | dtk | gd | uk | fos | toc | hor | vh | oc |

`chain.sh` 连跑八批，任一批控制器报错即停。已收尾的批次跳过，不重复派发。

## 开跑前核实（2026-12-16）

- 八路端口 45000–45007 无监听，无残留 worldserver 或控制器。
- 库内未结束记录只有交接文档列出的三条：realm1 `2798`、realm2 `2784`、realm3 `2794`。控制器只豁免这三个编号，其余未结束记录仍拒跑。
- 16 个场景在将要运行的 realm 上的历史：映像大厅在 realm 2、4、6、8 均有击杀记录，准入任务齐备。
  魔环（realm 2、4）、紫罗兰监狱（realm 5、7）、乌特加德城堡（realm 5、7）是该 realm 首次运行，会新建角色。
- `instance_reset` 余量约一年，标记文件 `no-daily-instance-reset` 在。
- 魔环 `OccDrakeAttackAction::RubyDrakeAction` 末尾缺返回值（上游代码）。全 bot 队伍骑 3 琥珀 2 翡翠，不骑红龙，这条路径不执行，基线不改它。

## 每批收尾要数的东西

对数据目录 `../wow335-data/investigations/heroic-unified-2026-12-16/<批次>/` 跑：

```bash
D=../../../../wow335-data/investigations/heroic-unified-2026-12-16
python3 ../../../tools/runlab/deathtable.py $D/<批次> --names <ro.cnf> --replay --shots   # 每次死亡一行，回放和死前截图
python3 ../../../tools/runlab/deathtable.py --check $D/<批次>/DEATHS.md
python3 summary.py $D                                                                     # 64 场总表，见下
```

`summary.py` 按副本汇总：终态（击杀、团灭、中止、超时）、死亡人次、耗时中位与最慢、路线跳项、首领复位、
非坦克跌破 40% 与任意成员跌破 20% 的事件数（连续低血合并为一次）。每本再各跑一次 `segments.py`、`anomalies.py`、`nearmiss.py`。

## 判读规则

- 基础设施异常（服务器退出、派发失败、准入拒绝）单列，不计入行为统计，也不补跑覆盖原记录。
- 64 场跑完之前不改策略、路线、配置。之后的修复批次重新编号，不与本基线拼接。
- 修复顺序按"死亡和团灭占比"排，近危只作为同一机制的前兆证据，逐项写三行对照后再动手。
