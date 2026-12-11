# pos_open：开怪头 4 秒输出职业不放 AoE、不给攻击者铺 DoT（2026-12-10，home-mbp，用户同意）

- 依据：pos_fw r4（法师开怪 3.6 秒烈焰风暴，两只 FW 秒法师）、pos_reach r7（法师 1.5 秒对坦克没碰过的 591 放活体炸弹，痛苦镇压给了法师，坦克随后被打死、团灭）。
- 改（共享层）：OpeningThreatMultiplier（ThreatStrategy.cpp，注册在 CombatStrategy）。非坦克、组队、有存活主坦克时，任一攻击者被本 bot 第一次看到不到 4 秒，就把 Aoe 类动作和 CastDebuffSpellOnAttackerAction 压成 0；治疗法术除外。对当前目标的单体输出不受影响。
- 注意：「combat start time」只在 wait for attack 策略下维护（GenericTriggers.h 警告），所以乘子自己记每只攻击者的首次出现时间。法师身上没有 threat 策略，ThreatMultiplier 对它不生效。
- 其余同 pos_reach（未提交）。
- 指标：整本击杀 / 0 死亡；pack 1586 与第二波伏击上半段法师首个 AoE / 活体炸弹(攻击者) 距首次交战的时间（应 ≥4 s）及非坦克伤害；整本时长（输出损失）。
- 共享层改动待 PoS 稳定后统一跨副本回归。

**中止（2026-12-10 23:40）**：乘子从怪进入 attackers 列表起计时，坦克走去拉怪时拉怪目标已在列表里，r6 一发活体炸弹在交战 2.2 秒就放了。改为从怪进入战斗起计时后重跑为 pos_open。
