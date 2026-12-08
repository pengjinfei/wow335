# pos_cwmult：Coldwraith 优先 + 压住 dps assist（2026-12-08，home-mbp）

- 依据：pos_cwfirst 只抄了 AN 守望者写法的一半。realm 3 日志里每个输出职业的 `attack coldwraith - OK` 与 `dps assist - OK`
  逐 tick 交替（各约 60 次），目标来回切换，Coldwraith 几乎没挨打（法师 5.5k、萨满 0；坦克仍吃 9 发寒冰箭 4.7 万，21 s 死）。
- 改动（相对 pos_cwfirst 的唯一变量）：补上 AN `KrikthirMultiplier` 的另一半——ColdwraithMultiplier：输出职业在 attackers 里有活着的
  Coldwraith 时，`DpsAssistAction` 和群攻（ThreatType Aoe）权重归零。diff 在 playerbots.diff（含 pos_cwfirst 部分）。
- 输入：二进制 ws-pos-cwmult（sha 4b8d05f3…）；路线、场景、配置与 pos_base 相同。
- 指标：同 pos_cwfirst/PLAN.md（第二波下层：坦克吃的寒冰箭、打断、Coldwraith 存活时长、坦克存活、通过率），另看输出职业打到 Coldwraith 的伤害占比
  与 `dps assist` / `attack coldwraith` 交替次数是否消失。
- 风险：群攻归零让 4 只 Fallen Warrior 期间少了 AoE；Coldwraith 在视线外时 Attack 失败、dps assist 又被压住 → 输出职业可能空转（看 attack coldwraith 的 FAILED/IMPOSSIBLE）。
