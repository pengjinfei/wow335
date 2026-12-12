# fos_k4（ws-fos-1212l：K4 出带余量 3 码 + 前半圆扫描中占住 tick）2026-12-13

8/8 击杀，0 团灭，1 死（realm8 治疗，Bronjahm 风暴阶段）。

- K4：5 次 Wailing，被点名者 1/1/2/2/1 跳（fos_k3 0–6），其他人 0 跳，0 死。保留。
- realm8 治疗死亡链：Magic's Bane（全队伤害，DBC 目标 22/15、半径 50000，设计如此）打掉治疗 10.3k 到 39%；接下来 3 秒治疗只给三个人各上一个盾（Disc 策略 PW:S 优先级最高，总有没 Weakened Soul 的人），没给自己补；随后被恐惧满 3 秒跑到 16 码外，减速走回途中被风暴打死。
- 4 批（fos_m..fos_k4，32 场）里恐惧共 38 次，落在治疗身上 13 次；牧师的 Fear Ward 只给主坦克、风暴时多半在冷却。
  → N：Bronjahm 全程不给坦克上 Fear Ward；风暴阶段牧师治疗给自己上（FoS 层新动作 "bronjahm fear ward"，与职业动作分名）。计数：风暴阶段落在治疗身上并生效的恐惧次数（基线 13/32 场）。
- 同批删除两处临时诊断（playerbots fos-wail-diag、核心 fos-wail-beam）；核心工作区回到干净。下一批 fos_final 起用 ws-fos-1212m 作为候选最终二进制计连续零死亡。
- 治疗在全队掉血时只刷盾是共享治疗层（DiscPriestStrategy）的取舍，没改；列入遗留。
