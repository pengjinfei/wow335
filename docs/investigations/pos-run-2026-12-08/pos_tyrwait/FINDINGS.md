# pos_tyrwait 结果（2026-12-08，home-mbp）

**实际整本通关 5/8（realm 1、4、6、7、8 都打死了 Tyrannus），但全部被记成 aborted——场景的击杀判据读不到 PoS 的完成状态。**

## 结果

| realm | 结果 | 在哪 |
|---|---|---|
| 1、4、6、7、8 | Tyrannus 死（开打后 162 / 152 / 235 / 140 / 136 s），之后 300 s 无进展 → aborted | 全程队伍死亡 1 / 1 / 9 / 0 / 1 次 |
| 3、5 | 团灭 | 第二波伏击下层，Coldwraith 只杀 1/2，坦克 12 s 死 |
| 2 | 团灭 | 594 s，前期 Wrathbone Laborer（约 620,-10,513），坦克 36 s 死；未细查 |

- 路线 `wait 1662` 生效：5 场都进了触发器 5633，Gorkun 开场、Tyrannus 进战斗（pos_cwmult 5 场都停在圈外 1630）。
- 第二波伏击（与 pos_cwmult 合并 16 场）：下层通过 13/16，上层通过 10/13；失败的 5 段里 4 段都只杀了 1/2 只 Coldwraith。

## 为什么没记成 kill

- 场景 `KillOnBossState = 2` 读 `InstanceScript::GetBossState(2)`；PoS 副本脚本只用自己的 `_encounters`（`SetData(DATA_TYRANNUS, DONE)`），
  从不调 `SetBossState`，所以永远不是 DONE。
- Tyrannus 死后 Rimefang 一直 `combat=true` 停在空中（z 659），副本脚本没给它退场逻辑（`instance_pit_of_saron` 只在重载时把它设为不可见）；
  队伍等着，300 s 后被无进展判据中止。
- 修法：场景改 `KillOnInstanceData = 2:3`（UK 整本场景同法），批次 pos_kill。

## 没验证的

- pos_base realm 6"打掉 98% 后锁 Rimefang"可能同样是 Tyrannus 已死、判据没记——当时没查 Tyrannus 的 hp=0，待复核。
- realm 2 前期团灭没看回放。
