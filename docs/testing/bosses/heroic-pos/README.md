# 英雄萨隆矿坑（Pit of Saron，map 658）

[第 58 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round58.md) 上层双目标 4/4，23 条寒冰箭有六条打到牧师。四轮合计 20 场 25 条，持续保护治疗的效果仍不明确。

[第 56 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round56.md) 上层两只均为打断目标 3/4，保护治疗仍需复验。

[第 55 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round55.md) 11 场全击杀。巡逻接战间隙和加弗斯特各死一次。上层双目标覆盖 7/11，仍待提高。

[第 54 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round54.md) 上层两次打断都落在 #424，另一只冰骸四次寒冰箭击杀牧师。

[第 47 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round47.md) 四场击杀。lfull473/realm7 坦克先接 1586，但四怪吃到治疗仇恨后先杀牧师，见 H5-34。

> 2026-09-26，ilvl 200 档（`heroic5gear-n5talents-v1`），隔离 boss 战，`MasterlessAvoidAoe=1`。勘察见 [SURVEY](SURVEY.md)。
> 进本门槛：任务 Echoes of Tortured Souls（24499/24511）。已在数据库给测试角色 851–855 补完成记录（同时补了映像大厅的 24710/24712）。

| boss | 场景 | 结果 | 状态 |
|---|---|---|---|
| Forgemaster Garfrost | `heroic-pos-garfrost-h5g` | 改前 0/6（42%、25%、36%、72%、43%、77%）；改后 1/3（run1137 击杀；run1138 21%、run1139 55%）；试过近战也躲岩石 0/5（run1288–1292），已撤回 | 跳过待确认（BACKLOG 19） |
| Ick + Krick | `heroic-pos-ick-h5g` | 改前 0 次开战；开怪点移到 Ick 20 码处（raidtest `862dc13`）后 **5/5**（run1283–1287，零死亡，99–106 秒） | **完成** |
| Tyrannus | `heroic-pos-tyrannus-h5g` | **5/6**（run1329、1331–1334 击杀，0–2 死，144–165 秒；run1330 49% 团灭） | **基本稳定（隔离，跳过隧道）** |

## Garfrost

- **驱散死循环**（run1122）：永冻（70336）每 2 秒在有视线时重挂，牧师前 47 秒几乎只放驱散魔法 988，盗贼整场只挨 1.6 万也死了。playerbots 把 permafrost 加进不驱散名单。
- **躲岩石**：脚本 `spell_garfrost_permafrost` 跳过非近战、且萨隆岩石（GO 196485）在其与 boss 连线 4 码内的目标。第一版远程+治疗都躲（run1131）：治疗在岩石后看不见坦克，整场 14 个法术，72%。第二版只让远程 DPS 6 层起躲，run1137 击杀，法师永冻降到 12–24 跳。
- **近战也躲**（8 层起，run1288–1292）：0/5，比只让远程躲的 1/3 更差，已撤回并在代码注释里记下结果。
- **剩余**：近战与坦克躲不掉，run1138 盗贼 13.2 万、坦克 11.7 万永冻，两场团灭都是近战先死。

## Ick

- 前置怪 202156 距 Ick 8 码，清它会拉起 boss；改为全部 despawn（5 只 Horror）。
- 之后三场 8 秒内坦克无伤害：引擎日志每 tick `reach melee`/`reach spell` USELESS、`melee` FAILED，实际距离 42 码。
- **真因不是载具**：共享层的追击拴绳在治疗（坦克的锚点）离目标超过治疗距离时拒绝追击，而治疗站在 42 码外的旧开怪点。开怪点移到 Ick 20 码处后 5/5。

## Tyrannus

- 隔离形态：`FixtureInstanceData = 0:3,1:3,4:5`（Garfrost/Ick DONE、progress 5），跳过隧道 gauntlet；队伍传到 AT 5633 内，坦克发 AT 包开战，约 38 秒剧情后 Tyrannus 从 Rimefang 上跳下。移除奴隶刷点旁编队 202248/202163/202246/202165。
- 框架：Tyrannus 是 Rimefang 的载具乘客、无 DB spawn，用 `BossSpawnMode=script`；raidtest `9f59430` 放开 script 模式可配 `EngageTrigger=areatrigger`。开战确认在 AT 触发时即成立（boss_in_combat），38 秒无伤害阶段未被误判卡住。
- bot 未改。承伤：Icy Blast 地面区域（69628）击杀场约 4 万，团灭场 run1330 **14.6 万**（站在冰区里）；Overlord's Brand 复制伤害（69189）2–4 万，不是瓶颈。

## 2026-12-11 整本稳定通关（`heroic-pos-run-h5g`，home-mbp）

- 最终配置 pos_lowatk + pos_lowatk2：**16/16 击杀、0 死亡、0 中止**（ilvl 200 档 `heroic5gear-n5talents-v2`）。12-08 基线 0/8。
- 全部机制与逐批结果见 [pos-run-2026-12-08](../../../investigations/pos-run-2026-12-08/) 各批 FINDINGS.md 与 [START-HERE](../../../START-HERE.md) 12-08 至 12-11 各行。
- 路线 `658-pit-of-saron.route`；playerbots 至 `cb3c4e21`（PoS 策略、路线与共享层改动），raidtest `5bab135`（`KillOnInstanceData = 2:3`）。

## 2026-12-16 第二次伏击复验通过

HoS 回归 r3/5 团灭、r4/4 死四人后通过。五批旧回归有 8 场可比，上层零死亡。两场开怪约 27 秒先倒坦。有效治疗未一致下降，魔枢等待未改变两层间休整。牧师退到冰骸 38.5 码外，坦克拒追仍朝向冰骸一侧，四名战士从另一侧围攻。旧场没有朝向采样，结论依据相对位置、反击和后续实测。

本机 ws-pos-1216k，路线 658。牧师普通后退和躲圈保留治疗距离，坦克优先面向贴身战士，队伍开战后暂缓非战斗增益。两批各 8 路英雄整本全部击杀、无死亡无中止，原 +24–26 秒组合 0/16。196、1376 新增拉前禁控，其他组沿用原设置。后续回归关注 k2/5 的躲圈超距和 1352 重置。见[逐场回放分析、补丁及复算脚本](../../../investigations/pos-ambush-2026-12-15/FINDINGS.md)。
