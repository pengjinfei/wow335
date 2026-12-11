# pos_cand：候选组合复测稳定性（2026-12-09，home-mbp）

- 依据：pos_lane2 8/8（4 场 0 死亡）、pos_hold 7/8（4 场 0 死亡，冰面伤害最低）。pos_hold 的 pack 195 集合点依据错误（见 pos_hold/FINDINGS.md），撤回；其余不变。
- 输入：同一二进制 ws-pos-icy3（sha f407cd73…，C++ 与 pos_hold 相同）；路线 sha 1f19fe44…（= pos_icy2 路线：985 掉队条目 r45、pack 1330 集合点）。
- 目的：给候选组合多 8 场样本，统计击杀率、0 死亡率与死亡分布，判断是否已经"稳定打通、无减员"。
- 指标：整本击杀、0 死亡场次、死亡按路段分布（deaths.py）、冰面（icy.py）、Tyrannus FW（tyrfw.py）。
