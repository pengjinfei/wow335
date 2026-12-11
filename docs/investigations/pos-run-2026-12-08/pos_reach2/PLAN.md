# pos_reach2：治疗近距离无视线时直接走向目标（2026-12-11，home-mbp）

- 依据：pos_hold1441 r5 第一波伏击，牧师离坦克 5–9 码、无视线（Forge 物件一带），20 秒里「reach party member to heal」几乎每 tick FAILED，坦克在 6% 停留后死亡。ReachCombatTo(2) 要求停在 2 + 双方体型 ≈ 5 码，牧师在 5.6 码只挪 0.6 码，仍被挡。pos_open r5（pack 1586，牧师 21–29 码 FAILED）可能同类。
- 改（共享层，ReachPartyMemberToHealAction）：无视线且距离 ≤ 10 + 双方体型时，MoveTo 目标本人位置；更远仍 ReachCombatTo(8)。
- 其余同 pos_hold1441（路线 1586/1441 hold）。
- 指标：治疗「reach party member to heal」连续 FAILED ≥3 tick 的段数（对照 pos_hold1441）；整本击杀 / 0 死亡。
