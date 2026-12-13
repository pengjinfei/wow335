# 灵魂洪炉英雄整本稳定通关（home-mbp，2026-12-12/13，分支 fos-2026-12-12）

**结项**：fos_k9 b1 + b2，二进制 `ws-fos-1212t`，**连续 16 场全击杀、零死亡、无中止**（ilvl 200 档 h5g，入口整本，1171–1414 s）。

## 本轮改动（只在 playerbots `src/Ai/Dungeon/FoS/` 与路线 `632-forge-of-souls.route`；核心无改动，共享层无改动）

真人打法来源：Wowpedia / Warcraft Wiki Devourer of Souls、Icy Veins FoS 指南；数值以 boss_devourer_of_souls.cpp、boss_bronjahm.cpp、Spell.dbc、spell_custom_attr 为准。

Devourer of Souls
- Wailing Souls 伤害 68873/70324 带 `SPELL_ATTR0_CU_CONE_LINE`：命中＝前半圆且离光束中线横向 < boss 体型 6.4 + 自身体型（每侧≈7.9 码），不是 5° 锥（spell_cone 不生效）。转向每跳 3°、方向由 aura Load 随机，读条 68912 期间 boss 一直转向被点名者。
  - 坦克也躲（A）；读条期间被点名者走到 boss 3 码内并占住 tick（K6/K7）；开扫后在前半圆带内走短的出口（侧移到边外 3 码或退到 boss 身后），走侧面时若仍在中线上先等第一跳再反向（K3–K5/K8）；离开前先打断自己的读条（MoveTo FORCED 不停读条）；带外的人绕到背后、每步 60°（K2）。
- Well of Souls（36536，4 码+体型，每秒 70323）：generic avoid aoe 不生效；Devourer 动作里出井，Wailing 背后等候点避井；走近与出带不避井（井每秒 3k、光束每 0.5 秒 6–8k）（W/K9）。
- Mirrored Soul 期间照样打断 Phantom Blast（E）。
Bronjahm
- 风暴阶段（瞬移后定身）全员进 10 码圈、叠到 4 码内，不再等碎片（C、J、L）；风暴阶段不 flee（M，治疗 flee 与叠人来回）；萨满 8 码内插战栗图腾（D′）；牧师治疗风暴阶段给自己 Fear Ward、整场不给坦克上（N）。
小怪
- Soulguard Reaper 冰霜新星（70209，15 码）：治疗/远程退到 18 码；不算正在打自己的那只；落点离主坦克 ≤28 码、按地面高度（GetMapHeight，高差 ≤3 码）判坦克视线（P/P2/P3）。
- 路线：pack 180、732 `cc=0`（盗贼去闷棍从未成功，被看破先挨打）；pack 840 在巡逻路径上 node 801 处等、pull=20。

## 结项批指标（16 场）
- 光束 8 次：被点名者 0–2 跳，旁人 0 跳（基线 17–23 跳、多次死亡）。
- 井：每场 0–21k（fos_k5–k7 每场 0–124k）。
- 冰霜新星打治疗：16 场 2 次（基线 3.5 次/场）。
- Bronjahm 风暴伤害跳数：每场 0–12（早期每场 30–40）；碎片吞噬 0。
- 兜底触发：move from reaper nova 每场 16–84 次（按设计每次战斗都会触发）；战栗图腾每场 1 次；风暴阶段自身 Fear Ward 11/16 场（其余场风暴前 Fear Ward 在冷却）。

## 遗留（能通关但没解释/没修）
- 共享清怪控制层：FoS 32+ 场盗贼 0 次闷棍成功（潜行走到 6–9 码不出手）；本轮用路线 cc=0 绕开，未查根因。
- 共享治疗层：戒律牧师在多人掉血时轮流上盾、偶有整 tick 无动作，两次死亡相关（fos_k4 realm8、fos_k6 realm2）；治疗 trace 被截断看不到队首动作。
- 骨法师 Shield of Bones 破盾爆裂打近战 5k，未处理。
- Bronjahm 恐惧被战栗图腾缩短的效果只按 1 秒采样估计。

## 跨副本回归
未做：diff 只在 `Ai/Dungeon/FoS/` 与 632 路线，其它副本不加载这些代码（FoS 策略只在 map 632 装配），行为与 main 相同。

## 过程
批次与每批 FINDINGS：fos_tank → fos_all → fos_cone → fos_tremor → fos_wail → fos_jk → fos_stack → fos_k2 → fos_m → fos_beam（核心临时诊断取证）→ fos_k3（首个 8/8 零死亡）→ fos_k4 → fos_final → fos_k5 → fos_k6 → fos_k7 → fos_w → fos_p3（11 场连续零死亡后断）→ fos_k8 → fos_k9（结项）。
核心 H（spell_cone 难度复制）已撤回：对 CONE_LINE 光束无效。
