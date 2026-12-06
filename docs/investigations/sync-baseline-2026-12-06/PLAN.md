# 上游同步后基线 · 计划 · 2026-12-06

## 依据

三库合并了上游（core 437 提交；playerbots 冷却接口改走 SpellHistory、副本策略改用 FindThreatTarget、PartyMemberToProtect 换成上游版、地面施法失败返回 false）。冒烟 HoS 一场击杀，但一场看不出击杀率变化。

## 输入

- 二进制 `ws-sync-orm-1206`：core 5d31ffab0、playerbots 722afda5、raidtest 6545497，三库都在 sync/2026-12。
- playerbots 722afda5 = 同步 + 恢复 Ormorok 尖刺触发器。它被 000c1bc3（控制链重构）误删，只影响魔枢 Ormorok 一战。
- 配置：live 默认（DynamicReactDelay = 0，CombatReactDelayWithoutMaster = 0，即 250 ms）。

## 批次（依次跑，每批 8 个 realm 各一场入口整本）

1. HoS → `hos/`
2. AK → `ak/`
3. HoL → `hol/`
4. 魔枢 → `nexus/`（同时验证 Ormorok 一战）
5. HoL 100 ms → `hol-react100/`
6. AK 100 ms → `ak-react100/`

第 5、6 批补齐 100 ms 没做过的 HoL、AK 回归，和第 2、3 批同二进制比较。

## 比较对象

同步前同场景的批次：
- HoS：`dungeon-clear-stage0-2026-12-05/hos-react250-*` 处理组。
- AK/HoL：`*-react250-1205` 处理组。
- 魔枢：`nexus-noprogress-1205`。

用 segments.py / anomalies.py 看团灭段，确认有没有出现新的失败段。

## 风险

- 共享库（world/auth/playerbots）已被新二进制升级，批次只用新二进制。
- 每批脚本检查重置余量，不跨 12:00。
