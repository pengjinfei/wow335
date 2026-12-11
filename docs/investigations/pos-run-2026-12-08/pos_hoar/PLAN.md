# pos_hoar：Rimefang Hoarfrost 应对（2026-12-09，home-mbp）

- 依据：候选组合（已本地提交 mymac/pos 42f850ca）pos_hold + pos_cand 15/16 击杀、8/16 零死亡；pos_cand 的 2 次 Rimefang 死亡都是法师：Hoarfrost（69645，8.2–9.3k）打在已被冰面打掉一截血的法师身上。Hoarfrost（69246）读条 5 s，读完立刻落在目标身上：7.9–9.8k 冰霜 + 8 码内 5 s 昏迷；目标躲不开。48 次施放里 8 次打中 2–3 人（hoar.py 与按秒计数）。
- 改动（唯一变量，PoS 副本策略，"hoarfrost" 触发 ACTION_EMERGENCY + 2）：Rimefang 读 Hoarfrost 期间
  1. 治疗：目标没有虚弱灵魂就给真言术：盾，否则不满血就快速治疗；
  2. 目标是法师/盗贼、血量 <12000、读条剩 ≤1.5 s：寒冰屏障 / 暗影斗篷；
  3. 目标 11 码内的非坦克：背向目标走到 12 码外，避开 Icy Blast 冰面（昏迷会把人定在冰面里）。
- 输入：ws-pos-hoar（sha 27e940b2…）；路线 sha 1f19fe44…（与 pos_cand 相同）。
- 指标：Hoarfrost 每次命中人数、命中后 8 s 内死亡（hoar.py）、Rimefang 相关死亡；整本击杀与 0 死亡场次；冰面（icy.py）不应变差。
- 风险：读条 5 s 内治疗被占用；近战在坦克被点名时离开 boss 5 s。
