# D1 批次先结束两场的团灭原因（批次进行中写，2026-11-14 00:5x）

两场都没进入 Tribunal，交怪89的 `tribunal-protector-handoff` 日志均为 0 行，D1 改动未生效，不能归因于它；仍计入 k/5。脚本：[deaths.py](deaths.py)、[packs.py](packs.py)（只读归档 events.tsv.gz）。

## realm3 / run2505：原入口前段混群（388 s）

- 344.4–350.4 s 内 4 只 Dark Rune Theurgist(27963) + 3 只 Dark Rune Warrior(27960) 同时接入（前段 1000–1033,651–680 的静态怪群），7 精英同战。
- 357 s 萨满首死（被 27963 击杀），371 s 坦克死（10 s 内承受 35010 + 59152 共约 31k），之后牧师/盗贼/法师依次死。
- 与 C1 realm2（run2489，399.7 s，同一批 pack200/202/204 八只 spawn 在 348–361 s 接入）指纹一致，是已知前段风险，不是新回归。

## realm5 / run2469：Krystallus 已击杀，返程连拉两组（1314 s）

- Krystallus 约 1060 s 击杀（受到伤害 431,900，随后脱战）；该阶段法师 948 s 被盗贼身上的碎裂 61547 打死，之后复活，1105 s 全员 5/5。
- 返程：坦克/领队 1185–1210 s 持续以约 8 码/秒移动（tank_state moving=true、combat=false），从 (1047,741) 一路穿过前段走廊。前段这组 1 Warrior + 2 Theurgist 当时没清，1204.8 s 被带起来打后排；坦克没停，1209.8 s 又接上 905,666 的 Dark Rune Giant(27969, spawn 126736) + 2 Lightning Construct(27972)，6 精英同战。
- 1211 s 法师、1223 s 萨满先倒（27963），1235 s 坦克被 Construct 击杀，随后全灭。
- 机制：路线移动中队员进战时领队不停，把第一组拖进第二组。属于路线/跟随层，与 Tribunal 无关。
