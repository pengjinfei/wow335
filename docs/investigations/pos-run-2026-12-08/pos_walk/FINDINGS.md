# pos_walk 结果（2026-12-09，home-mbp，ws-pos-walk = 已提交 mymac/pos 5b17efbf）

**整本 7/8 击杀，5 场 0 死亡。** Tyrannus 段 0 团灭、0 死亡；FW 只在 r6 与坦克互打（坦克接住，无人死），刷出数全为 3（pos_hoar r3 团灭时 6）。Hoarfrost 30 次命中、命中后 0 死亡。

pos_hoar + pos_walk 合计 14/16 击杀、12/16 零死亡。

## 死亡（均不在改动段）

| 场 | 段 | 机制 |
|---|---|---|
| r3 团灭 | Ick & Krick（along 957） | boss 条目带的 Plagueborn Horror（252k）先打死牧师（近战 11k + Pustulant Flesh 8k），随后 Toxic Waste 逐个点杀。此前 6 批 46 场 Ick 段 0 死亡，本批改动在 Ick 段不生效（Tyrannus/Rimefang 才触发），按方差处理 |
| r7 坦克 | 前段杂兵 along 230 | Wrathbone Laborer + Ymirjar Skycaller + Iceborn Proto-Drake 同时打坦克 |
| r7 法师 | Garfrost 深度冻结 | 13.2k 血吃 11.2k 爆发 + Throw Saronite 4k。**寒冰屏障从未开过**：PoS 的 "deep freeze" 动作对法师解析成法师自己的天赋法术动作（MageAiObjectContext 同名键），日志 11 次 `A:deep freeze - USELESS`。之前批次法师靠躲岩石清层数活下来，掩盖了这个缺陷 |
| r7 萨满 | Ick（along 974） | Blight Bomb 9.6k + Toxic Waste 8.8k |
| r8 坦克+法师 | 第二波伏击（along 1104） | Fallen Warrior |

下一步：PoS 深度冻结动作/触发改名 "garfrost deep freeze"（已改未编译）；同类重名检查见管理记忆。pos_conf（5b17efbf 原样复跑 8 场）运行中。
