# pos_icyesc：Tyrannus 段从冰面逃到离所有冰面都安全的点（2026-12-10，home-mbp）

- 依据：Icy Blast（69232 带 dst）落点到受伤者距离统计（rock+wgap 16 场 646 跳）：多数在 5–9 码，即有效半径约 9 码而不是 7。通用 avoid aoe 只看身上那一块、退到半径 +1 码，不查别的冰面：wgap r2 牧师在相距 16 码的两块之间来回走，6 s 吃 13.5k。
- 改动（Tyrannus 段冰面处理，单一主题）：新 PoS 触发/动作 "rimefang icy blast"（ACTION_EMERGENCY+1，高于 avoid aoe）：离任何冰面中心 < 10 码时，在 360°×3–18 码里找离所有冰面中心 ≥ 10.5 码、走得最近的点（远程/治疗保持在射程内、近战靠近 boss）；6cdcc50e 绕行的间距同步改为 10.5 码。
- 输入：ws-pos-icyesc（sha 7fc98ebd…）= d9f028aa + 本改动；路线 1f19fe44…。
- 指标：Tyrannus 段冰面跳数/人、≥4 跳连续（icy.py，对比 rock/wgap）；Rimefang 冰面死亡；整本击杀与零死亡。
- 风险：躲得更勤、输出/治疗时间减少；落点在平台边缘外（MoveTo 寻路兜底）。
