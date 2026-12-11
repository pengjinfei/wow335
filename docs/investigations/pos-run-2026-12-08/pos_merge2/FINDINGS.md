# pos_merge2 结果（2026-12-09，home-mbp，ws-pos-merge 原样第二批）

**整本 8/8 击杀，5 场 0 死亡。** 合并后两批合计 15/16 击杀、9/16 零死亡；合并前同输入三批 22/24、18/24。零死亡率 56% 对 75%，16 场对 24 场的样本下差别不显著（单场死亡的位置都分散），暂不判定为合并退化。

| 场 | 段 | 机制 |
|---|---|---|
| r1 盗贼 | 冰柱隧道 along 1558 | Collapsing Icicle 11.6k + Fallen Warrior + Wrathbone Skeleton（pos_conf r8 法师同处同法） |
| r3 萨满 | Garfrost 深度冻结 | 17.5k 爆发。牧师在岩石后（"garfrost hide behind rock" 反复 FAILED），看不见萨满 → 深度冻结触发的盾/痛苦压制/快速治疗全都 CanCastSpell 失败，整段一次没触发 |
| r6 坦克 | 前段 along 371 | Ymirjar Skycaller 70292 10.4k |

- **法师寒冰屏障已验证**：r2 法师被点名，深度冻结剩 1.7 s 时开寒冰屏障（45438），爆发无伤害（改名 6aedee42 生效）。
- 待修：治疗看不见深度冻结目标时应先走到能看见的位置（萨满无自保）。
