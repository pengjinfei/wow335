# pos_cwfirst 结果（2026-12-08，home-mbp）

**0/8，8 场全灭在第二波伏击下层。改动没有按预期生效：只抄了 AN 守望者写法的一半，目标来回切。**

## 机制

- realm 3 `Playerbots.log`：三个输出职业各 45–61 次 `T:coldwraith first`，`attack coldwraith - OK` 后下一 tick 就是
  `dps assist - OK`，逐 tick 交替。`dps assist` 把目标换回坦克的目标（Fallen Warrior），触发又成立，循环。
- AN 原写法还有 `KrikthirMultiplier`：守望者在场时把 `DpsAssistAction` 与群攻权重归零。缺了它，"优先"动作和 dps assist 每 tick 互相覆盖。
- 换目标每次要几个 tick（见 playerbot-target-switch-tick-cost），来回切的结果是谁都没打好。

## 指标（第二波下层最后一战，`/private/tmp/pos-ro-*/cwm.py`）

| | pos_base（7 场团灭） | pos_cwfirst（8 场） |
|---|---|---|
| Coldwraith 挨打占全队输出 | 0–31%（中位 ~11%） | 1–3%（realm 3 21%） |
| 全队输出（这一战） | 17.6万–50.4万 | 5.1万–37.7万 |
| 坦克开打后存活 | 9–27 s | 8–32 s |
| 寒冰箭打坦克 | 2.5–5.0 万（4–10 发） | 1.2–7.3 万（3–14 发） |
| 打断 | 0–5 | 0–2 |
| Coldwraith 击杀 | 0 | 0 |

- 比基线更差：Coldwraith 挨打占比从 0–31% 掉到 1–3%，总输出也降。坦克存活时间没变。
- realm 2 最后一战 107 s，notes "leader dead or outside the instance"——仍是同一战场团灭（死亡坐标 947,45,569）。

## 下一步

pos_cwmult：补上 ColdwraithMultiplier（输出职业在 attackers 里有活着的 Coldwraith 时，dps assist 与群攻归零），见 ../pos_cwmult/PLAN.md。
