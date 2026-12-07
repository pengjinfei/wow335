# VH 整本 · 改动 1：贴身且未进战的目标直接攻击（2026-12-07）

## 依据（基线 vh_wave/vh-full-baseline，8 路）

- lane 4、7 的“无进展中止”都发生在**第 18 波 Cyanigosa**：她 `MoveJump` 到 `MiddleRoomLocation`
  (1892.29, 805.70, 38.44)，与路线波次条目的 `hold=1892.3,805.7,38.4` 是同一点，落在坦克身上；
  `PullEndTrigger` 见目标在 5 码内即判“已拉到”结束开怪，她的 `MoveInLineOfSight` 为空不主动进战，
  双方站满 300 s。lane 4 整场 `pull action - OK` 为 0；lane 2 同点碰巧在 20 s 后开打并击杀。
- lane 5 不是这个问题：206 s 时漏掉的两批小怪砸穿大门（封印 58040 每 3 s 一点、共 100 点，
  到达时刻估算约 91 点），`InstanceCleanup()` 重置整个事件。本批不处理。
- lane 2 是真击杀（Cyanigosa 1014→1046 s 从 50.5 万打到 0）；`boss_hp_min=100%` 是观察器的
  bossGuid 没绑到第 18 波才召唤的 Cyanigosa，不是假通关。

## 改动（唯一变量）

playerbots `mymac/vh-wave`：`DungeonRunAdvanceAction::Pull` 中，目标未进战且在近战距离内时直接 `Attack`，
不走开怪流程。二进制 `var/bin/ws-vh-pullnear` sha256 09671e58…。

## 指标

- 主：到达 Cyanigosa 的场次里，她进入战斗的比例与落地到进战的秒数（基线 1/3 进战：lane 2 约 20 s，lane 4/7 从未）。
- 副：各段团灭分布与基线对比（本改动只在“目标贴身且未进战”时生效，预期波次战斗不变）。

## 风险

- 其他整本里“贴身未进战”的目标（被控住的怪、刚刷新在身边的怪）也会被直接攻击，而不是走开怪回拉。
  整本回归要在 HoS/AK 等再跑一批确认。
