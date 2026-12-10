# pos_ghoul：Necrolyte 巡逻组与 Ghoul 组定点拉（2026-12-10，home-mbp，只改路线）

- 依据：drake r7 走向 pack 195 时法师在坦克前、离 Ghoul 18 码，4 只精英 1.5 s 打死法师，后续少一人团灭。Ghoul 系（37711/12/13）每场对非坦克 4–46k，≥33k 的场次有人死（head2 r3/r8、drake r7）。pack 197 的 Necrolyte 沿 path 2022730 从 (610.9,99.5) 经 Ghoul 旁到 (622.8,183.7) 巡逻，Ghoul 西、北侧拉怪点都在其路线上。
- 改动：pack 197 → along 194，hold=node 177 (577.9,114.4) from=node 193 (590.8,104.9) pull=24 spotwait=60（巡逻南端时拉，离 Ghoul 35 码）；pack 195 → along 196，hold=node 177，from=(605,112) pull=24。routecheck 无新告警。
- 输入：ws-pos-tankds（= d135fbdf；代码未变，5adf832f 只改路线）；路线 sha 707da082…。
- 指标：Ghoul 系对非坦克伤害（基线 tankds 4–20k、drake 4–33k、head2 4–46k）；along 140–200 死亡；整本击杀与零死亡。
- 风险：坦克站 from 时被 Necrolyte 巡逻或 Ghoul 提前拉；拉怪等待拖时间。
