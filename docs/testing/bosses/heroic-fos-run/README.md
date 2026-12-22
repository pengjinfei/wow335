# 英雄灵魂洪炉 / 整本通关 / `heroic-fos-run-h5g`

[第 52 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round52.md) 四场零死亡。839 位置仍有 11 次非坦低于 40% 的窗口主要受到 69050 伤害。

[第 41 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round41.md) ln5/realm6 防恐自保触发，未中风暴。

[第 40 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round40.md) 五场治疗自保均生效，未采到恐惧和风暴伤害。前轮法师死亡另见 H5-17。

[第 39 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round39.md) 五场牧师自保，风暴伤害 0，另有法师在中心被 69050 击杀。

2026-12-21 [第 38 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round38.md) hn2/realm7 击杀，牧师死于恐惧后出圈。冷却已在上一组小怪使用。[下轮](../../../investigations/heroic-unified-2026-12-16/fix30/PLAN-round39.md) 在首领房内为自己预留防恐。

设计：[08-整本通关与AI带队](../../../08-整本通关与AI带队-设计.md)。第六个整本副本（map 632），阵容 `heroic5gear-n5talents-v2`（ilvl 200 档）。
逐 boss 线见 [heroic-fos](../heroic-fos/README.md)。路线：`modules/mod-playerbots/data/dungeon-routes/632-forge-of-souls.route`，
由 `tools/route-gen/routegen.py 632 1856,2702,1233,1124` 加 `tools/route-gen/overrides/632-forge-of-souls.txt` 生成。

**2026-12-13：稳定通关**（home-mbp `ws-fos-1212t`，fos_k9 b1+b2 连续 16 场全击杀、零死亡、无中止），机制与改动见 [fos-run-2026-12-12](../../../investigations/fos-run-2026-12-12/FINDINGS.md)。

**2026-10-06：整本通关**：从入口到 Devourer 击杀 2212（33.5 分钟，4 死）、2240（24.8 分钟，**0 死**）、2242（25.4 分钟，2 死）。
2241 在 Devourer 53% 时双方停手 10 分钟后被判卡住（boss 可攻击、未读条、仇恨在坦克，原因未查明，日志已被下一场冲掉）；待复现时现场查。
场景 `KillOnBossState = 1`（副本脚本 boss 编号 DATA_DEVOURER，不是状态值；照抄古达克写 3 时 Devourer 死了也不判击杀，2209）。

## 打法与修正

- **入口大厅**：中间是深渊，第一对守卫前的停步点落在深渊上空，坦克沿直线走进半空掉下去（2206）——共享层：停步点路径不是导航网格路径时向怪组挪。
- **坡道上 Bronjahm 前的四只灵魂守卫**（Reaper×2 人形、Adept 人形、Bonecaster 亡灵）：
  - 原先 FoS 策略没继承小怪控制链，四只同时上、伤害被 AoE 平摊，连灭（2218–2220）——策略改继承 `TrashCcPullStrategy`。
  - 变羊只分给 30 码内的目标，等候点在 50 码外时只分到闷棍（2224）——等候点挪到拉怪点 (5222,2395) 旁。2237 起零死亡通过。
  - 走向它们时停步点被拒、站 75 秒后跳过、穿怪去 Bronjahm（2218）——拉怪点 (5222,2395)，四只里三只在视线内。
- **Bronjahm**：
  - 策略原来在他在场时一律禁止坦克自动选目标，整本里坦克没目标，整场只打 1.5k（2213、2214）——只在目标已是他时禁止。
  - 平台旁 50–60 码的两只哨兵、两组噩梦+活化者原为旁路，打他时被引来（2237）——改为必清、排在他之前。2240、2242 验证通过。
- **Devourer**：2212、2209 打过；2026-12 回归里 Wailing Souls、Well of Souls 是主要死因，12-13 已修（见上）。

## 同轮共享层（2026-10-06 合并 playerbots `main` `f62b84ab`、raidtest `dev` `b538d45`）

停步点只按能打的怪算（冻结的巨像曾把停步点推回领队脚下，古达克 2203/2205）；停步点就在脚下或被拒时直接走向目标（UK 挖地道食尸鬼 2230）；
拉怪点改拉组内看得见的那只（DTK 蛮兵组 2216、魔枢 Telestra 前小队）；目标比下一个节点更近且在 40 码内时直接走过去（安卡赫特暮光区 2223）。
回归：安卡赫特 2226、艾卓-尼鲁布 2229、古达克 2231/2239、UK 2232/2233/2238、DTK 2235 击杀；DTK 第一大厅 2221/2227/2234 团灭（打嗝者巡逻圈离怪组 ≤25 码，原有波动）；魔枢 2228 灭在 Kolurg（原有）。
