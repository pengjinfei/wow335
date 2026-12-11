# pos_brand：Overlord's Brand 期间被烙印的输出停手（2026-12-10，home-mbp）

- 依据：69172 烙印 8 s 内，被烙印者每次伤害复制给 Tyrannus 的当前目标（69189），治疗 5.5 倍奶 Tyrannus（spell_generic.cpp spell_gen_overlords_brand）。bot 不处理：每批坦克 150–210k、约 650 次，萨满 83–102k、法师 65–90k（head1、toxic2）；toxic2 r2 坦克死前 6 s 有 5.6k 来自它。真人打法：被烙印的输出停手。
- 改动：PoS 乘数 OverlordsBrandMultiplier（被烙印的 dps：攻击/dps assist/有威胁类型的施法乘 0）+ 触发/动作 "overlords brand"→"stop for overlords brand"（ACTION_RAID+8：打断读条、AttackStop）。坦克与治疗不变。
- 输入：ws-pos-brand（sha a00a1ce3…）= a66e3cf9 + 本改动；路线不变。
- 指标：69189 次数/伤害（基线 head1 669/221k、toxic2 681/248k）；Tyrannus 时长；Tyrannus 段死亡；整本击杀与零死亡。
- 风险：输出下降拉长战斗（每人约 8 s/11 s 的 1/5 时间）；停手后换目标慢。
