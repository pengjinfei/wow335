# pos_cwmult 结果（2026-12-08，home-mbp）

**第二波伏击 5/8 通过（pos_base 1/8，pos_cwfirst 0/8）；通过的 5 场全部在路线 1630 码"300 s 无进展"中止——Tyrannus 开场没触发（与本改动无关，见下）。**

## 第二波伏击逐段（`/private/tmp/pos-ro-*/cwseg.py`，按 ≥15 s 间隔切战斗，取有 Coldwraith 的段；上/下层按 Coldwraith 的 y 坐标）

| | 下层通过 | 上层通过 | 下层通过场次的死亡 |
|---|---|---|---|
| pos_base | 3/8（realm 1、3、6） | 1/3（realm 6） | realm 6 死 2 人 |
| pos_cwfirst | 0/8 | — | — |
| pos_cwmult | **7/8** | **5/7** | 7 场全部 0 死亡 |

- pos_cwmult 下层通过的 7 场每场都打死了 Coldwraith（6 场 2/2；realm 2、5 只出现 1 只、打死 1/1）。
  唯一失败的 realm 3 只打死 1/2，坦克 16 s 死。
- 上层失败的 realm 1、8 各打死 1/2，团灭。pos_base 上层失败的 realm 1、3 是 0/2。
- 之前 FINDINGS 里"7 场团灭都在下层"不准：基线 realm 1、3 是过了下层、死在上层（旧统计只取最后一战，且怪物没有 death 行，Coldwraith 击杀一直记成 0）。

## 机制核对

- realm 3 等场次 `dps assist` 与 `attack coldwraith` 的逐 tick 交替消失（pos_cwfirst 每个输出职业约 60 次）。
- 打到 Coldwraith 的伤害占这一战全队输出：下层 42–62%（pos_base 0–41%）；打断 2–5 次。

## 1630 码中止（与本改动无关，是路线问题）

- `Playerbots.log`：`dungeon-run ... route cleared progress=1630`；Tyrannus（36658）和 Rimefang 在 (1017.2,169.1,643.0) 活着、未进战斗。
- Tyrannus 开场由区域触发器 5633 启动（`at_tyrannus_event_starter`，中心 1006.9,179.0，半径 51.5）；1630 节点离中心 58 码。
- 路线把 Tyrannus 当 `summoned` 条目；领队进入 80 码（SUMMON_SIGHT）时 Tyrannus 还是 UNIT_FLAG_NON_ATTACKABLE，
  `NearestLivingMember` 为空 → `_summonedDone` → 路线清空，领队停在圈外。
- pos_base realm 6 能开 Tyrannus 是巧合：在 1611 码离条目 81.4 码（>80），继续走到 1646 码才判，已在圈内。
- 修法：路线加 `wait 1662 1024.1 159.1 628.7 ms=2000`（同 8e568fbf 的 `wait 990` 让领队踩伏击触发器 5579），批次 pos_tyrwait。

## 没验证的

- 群攻归零的代价没单独量（打 Fallen Warrior 的时间是否变长）。
- 每个输出职业打"离自己最近"的 Coldwraith，伤害可能分到两只上；上层失败的两场都是 1/2，集火同一只可能是下一个杠杆。
