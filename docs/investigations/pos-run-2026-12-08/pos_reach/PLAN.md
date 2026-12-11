# pos_reach：治疗「走近看得见坦克」的 10–11 码死区（2026-12-10，home-mbp）

- 依据：pos_fw r8 坦克死于 pack 1586。牧师在 (1061.55,71.23) 离坦克 10.9 码、无视线，15 秒里每 tick「reach party member to heal」FAILED，只奶到坦克一次。ReachPartyMemberToHealAction 按二维距离 >10 选 8 码目标，ReachCombatTo 却按 8 + 双方战斗距离（约 3）= 11 判「已到」→ 原地不动。
- 改（共享层）：选靠近距离时用同样的量法（GetExactDist 与 10 + 双方 reach 比较）。死区消失，>5 码看不见就一定会挪。
- 其余同 pos_fw（未提交）。
- 指标：整本击杀 / 0 死亡；治疗「reach party member to heal」FAILED 连续 ≥3 tick 的段数（pos_fw 对照）；pack 1586 非坦克伤害。
- 共享层改动待 PoS 稳定后统一跨副本回归。
- 未改：r8 盗贼追上队伍时冲过坦克 5 码引怪；r4 法师开怪 3.6 秒放烈焰风暴被两只 FW 秒（48 场中法师 AoE 在 3–4 秒约 20 场，伤到人 2 场）。
