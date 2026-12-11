# pos_conf：已提交 5b17efbf 的复跑（2026-12-09，home-mbp）

- 依据：pos_hoar + pos_walk 14/16 击杀、12/16 零死亡；剩余死亡分散（Ick 1 团灭 + 1、Garfrost 法师深度冻结 1、第二波伏击 1、前段杂兵 1），没有单一主因。先多攒 8 场同输入样本看稳定性与分布，再决定改哪一段。
- 改动：无。输入 ws-pos-walk（sha 0fff9d94…，= mymac/pos 5b17efbf）、路线 sha 1f19fe44…。
- 指标：整本击杀、0 死亡场次；各段死亡分布（deaths.py）。
