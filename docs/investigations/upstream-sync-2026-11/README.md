# 2026-11 上游同步：接手核对

更新：2026-11-05。**最新实施结果见 [IMPLEMENTATION-2026-11-05.md](IMPLEMENTATION-2026-11-05.md)**：自身附魔与 AK 坡道修正已实现，最终 AK 3/5，UP/HoS 补测 2/4、0/4，仍有 blocker。八库收尾、服务已停；修复源码/路线未提交。

下文冻结的是实施前只读核对：当时未编译、重启、开场或推送。之后用户授权实施，本轮构建、运行和最终指纹以链接的实施记录为准；下文的“当前”“工作树干净”和服务状态仅指该历史快照。

## 当前事实

| 仓库 | 分支 / HEAD | 核对结果 |
|---|---|---|
| 管理库 | main / ff29676 | 仍有 10 月至今的文档、脚本未提交；本轮不混合提交 |
| core | main / 162f697b6 | 合并 aab236b62（上游 93333d6a9，478 commits），再增加 HasQueuedPackets；跟踪代码干净，另有未跟踪 sync.sh / sync.since |
| playerbots | main / e0f7c0e0 | 合并 5a226c99（上游 05a1f6fc，112 commits），保留 2f8bd434 的全部祖先，再修枚举与 DTK 等待；工作树干净 |
| raidtest | dev / ab1ce4e | 适配 WorldSession、Item::CreateItem 和配置成员改名；仍有未跟踪 AK -cc 场景 |

11-05 通过 SSH `git ls-remote <fork> refs/heads/main` 核对：core 远端 main=162f697b6，playerbots 远端 main=e0f7c0e0。playerbots 本地 mine/main 仍是 e68dc35d，故显示 ahead 129；这是本地追踪引用陈旧，不能据此判定未推送。本轮未 fetch。

当前 **无 worldserver/authserver/caffeinate，45000–45007 无监听**；8 个 characters 库 `finished_at IS NULL` 都为 0。11-04 交接的“8 realm 正在跑、剩余一小时 caffeinate”已经过期。最后终态为 realm6/run2472 的 11-04 21:59:25。

## 配置、二进制与接口

- 八份运行 playerbots.conf 完全相同，SHA-256 前缀 9f3d76dddeee；均无生效的 AiPlayerbot.* 旧键，并保留 .bak-2026-11。
- 核对十个本地值：DungeonRouteDir 为主树绝对路径；EmulateGravity、EmulateAreaTriggers、AutoAvoidAoeWithoutMaster 为 1；BotCheats 为空；AutoEquipUpgradeLoot、LogInGroupOnly、MinRandomBots、MaxRandomBots 为 0；SelfBotLevel=2。本地四个功能的 Playerbots.* 加载点也仍存在。
- core 增加只读 HasQueuedPackets；raidtest 等待 headless session 登录包排空，不再直接读取已删除的队列接口。CreateItem 移除 temp 参数；配置成员改为 UpperCamelCase。当前已生成并跑过回归的二进制为 ws-sync1104 / ws-sync1104b。
- ws-sync1104 SHA-256=93705a7261780ded8e1b2890e55cb6546f8dabce3940b33d212d787e898e558c。
- ws-sync1104b SHA-256=5788d2a681a758924f2b276928bd260b04da0f96dc52277f10e0f7e91aabffd2，本轮实测匹配。它在 21:06 构建，e0f7c0e0 在 22:00 提交，因此元数据 module 仍写 727d3d0d；修复先在工作区构建、回归后提交的对应关系来自交接和构建时序，不能把元数据 HEAD 当完整源码指纹。
- 11-04 交接记载 SQL 自动迁移及备份；本轮只确认 ~/wow335-backup-2026-11-04/ 内数据库压缩备份和 ws-head2f8b 存在，未恢复验证，也未重审全部 SQL。

## 回归账（新基线，不能与 10 月样本合算）

范围均为 Heroic、整本 `heroic-<副本>-run-h5g`、5 人 heroic5gear-n5talents-v2 / ilvl 200；运行配置 BotCheats=""、AutoEquipUpgradeLoot=0。旧装备/天赋与新批次的详细核对见归档 AK 分析。本轮复查 8 库 11-04 起的全部 32 条 run/attempt，仅统计已终态记录；跨库键为 (realm, run)。

| 边界 / 时间 | 场景 | kill / 总数 | 失败细分 |
|---|---|---|---|
| sync1104，18:38 | AK | 4/8 | 3 wipe + 1 aborted（萨满附魔循环、along 1665） |
| sync1104，19:31–20:17 | UK | 4/5 | 1 wipe |
| 同上 | AN / GD / Nexus / HoL | 各 1/1 | 仅 smoke 级样本，不能称稳定验收 |
| 同上 | UP / HoS | 各 0/1 | 各 1 wipe，不能判断是否退化 |
| 同上，DTK 修复前 | DTK | 0/5 | 1 wipe + 4 aborted，四场最终都退回同一 hold，但 progress 分别为 300 / 662 / 316 / 316 |
| sync1104b，21:07，DTK 修复后 | DTK | 3/4 | 1 wipe |
| sync1104b，21:07 | AK | 2/4 | 1 wipe + 1 aborted（963 中层孤岛） |

AK 两版本合计虽然是 6/12，但中间有共享层修复，后续效果比较仍须分别保留 4/8 与 2/4；“与旧版 4/8 相同”只能作描述，不能证明无回归。

关键记录：

- 新附魔异常：realm1/run2469/attempt1788429692；火舌动作 OK、后续无对应施法，跟随被挤掉，1665 中止。GetTradeData 提前返回分支在合并前已存在；缺当时交易状态，**根因未证实**，不能直接归因某个上游 PR，也不能当成已知吃喝问题关闭。
- DTK 修复前：realm4/run2482 是团灭；realm5/run2444、realm6/run2471、realm7/run2467、realm8/run2472 是卡死中止。不是“5 场全部沿 300 卡死”。
- DTK 修复后：realm1/run2472 团灭，realm2/run2467、realm3/run2481、realm4/run2484 通关。
- AK 第二批：realm5/run2445 团灭，realm6/run2472、realm7/run2468 通关，realm8/run2473 在 963 中止，tank=(518.4,-794.9,1.9)。

可复查查询（分别连接 acore_characters 与 acore_characters2–8，仅 SELECT）：

```sql
SELECT r.id, r.scenario_key, r.started_at, r.finished_at,
       a.id AS attempt_id, a.result, a.duration_ms, a.deaths, a.notes
FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id
WHERE r.started_at >= '2026-11-04' AND r.finished_at IS NOT NULL
ORDER BY r.id;
```

## 机制结论与下一步

1. **DTK 的已定位缺陷来自本地 c29e3194**：`!_held.empty()` 跨怪组充当“本包已拉过”，回选不可攻击的场景尸体。e0f7c0e0 在 NextItem 和 Execute 两个判定中都改成仅认本 item 的 `_pullAttempts`。历史 DTK 成功样本早于 10-13，不能当作仅差本次合并的对照；上游对触发频率的影响未隔离。
2. **新基线只完成初步回归**：优先闭合萨满附魔异常；UP/HoS 各补到至少 5 场后按失败机制判断。TOC 骑战整套采用上游实现，本批未覆盖；Naxx 的旧 15/15 也不等于新版本回归通过。
3. **继续 AK 时优先局部路线方案**：963 直走暮光 hold 掉孤岛仍在，候选为该段强制沿坡道 805→826→…→1122。全局“不同层就走节点”fix10 已否决，不重开。其他问题为首厅 Web Grab/连包、712/708 治疗迟到、补 buff 挤掉跟随、耶戈达 AoE 引怪。
4. 项目仍处于全 bot 自动整本通关的稳定性阶段；上游新增 raid 分工能力值得后续复用，但不能据此宣称本项目的分工层与真人协作已验收。

## 持久化证据

以下是 11-04 各阶段的历史原文快照，其中“未构建/未提交”等描述仅针对原分析阶段，现状以上文为准：

- [AK 合并后因果分析](evidence/ak-post-merge-analysis-2026-11-04.md)：来自 /tmp/codex-sync1/REPORT.md。
- [DTK 卡死因果分析](evidence/dtk-stall-analysis-2026-11-04.md)：来自 /tmp/codex-dtk/REPORT.md。
- [playerbots 冲突决策](evidence/playerbots-conflict-decisions-2026-11-04.md)：来自 playerbots 的 gitignored .agents/plans/DECISIONS.md。

本次接手的另一输入为 ~/.claude/projects/-Users-nowcoder-IdeaProjects-github-wow335/handoff/HANDOFF.md（11-04 22:10）。其部署/结果摘要已在上文按实测纠正，不把外部 handoff 或临时路径当唯一证据。
