# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/../../wow335-data/investigations/heroic-unified-2026-12-16/v5

8 场，6 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | v5/realm5 | 1859 s (30:59) | paladin_prot:1131 | summoned 1000 second ambush, lower (29 yd) | damage in window: TARGETED 阵亡的战士 melee 15856 (45%); TARGETED 阵亡的战士 Arcing Slice 11648 (33%); CAST 怒骨冰骸 Frostbolt 7562 (22%); TARGETED 怒骨冰骸 Frostbolt 0 (0%)<br>gap 0.0 yd at 1844 s -> 0.0 at death; closed by the victim -23.5 yd, by the tank -23.5 yd | replay/v5-realm5.html#t=1856 ([截图](replay/v5-realm5-1856.png)) | 第二次伏击下层，4 只阵亡的战士加 2 只怒骨冰骸，1839.6 同时接战，首目标都是坦克。战士的弧光切割 69579 在坦克身上叠到 5 层，几只同时出手时一秒内就是 15–19k：1843.9–1844.4 三记弧光切割加一发寒冰箭把坦克从 26874 打到 11787，痛苦压制、圣佑术、圣疗都在这一下交掉；牧师 1845–1848 把他抬回满血。1849–1857 牧师 12 秒在用魔杖（回放面板“AI 执行 shoot”，团灭回顾“AI 空转 12 秒”），坦克停在 86%、身上有虚弱灵魂上不了盾。圣佑术 1856 到期后，1858.0–1858.2 第二次同时出手把他从 23207 打到 7561，1859.4 两记弧光切割补死。真人：这组先杀或打断冰骸、坦克的减伤错开交；牧师在两次爆发之间把坦克顶满并提前读条。回放 1856 秒截图已看：坦克脚下三个冰霜圈，目标是只剩 18% 的冰骸，两个嘲讽都在冷却。 | 验收期间不改。与本轮六项改动无关：坦克身上已有虚弱灵魂，修法 F 只管给别人的盾；修法 C 改的是 1376，不是这里。证据: 基线四场矿坑的六次第二次伏击坦克全部跌破 40%（最低 20.6%），子任务倒推（nearmiss/pos.md）当时就指出这组没有任何打断冰骸或错开减伤的处理。这次是同一风险第一次致死。列为矿坑首要待修：两次同步爆发之间治疗空转、减伤一次交光。 |
| 2 | v5/realm5 | 1865 s (31:05) | shaman_elemental:1135 | summoned 1000 second ambush, lower (26 yd) | damage in window: TARGETED 阵亡的战士 melee 15757 (78%); TARGETED 阵亡的战士 Arcing Slice 4485 (22%)<br>gap 11.8 yd at 1860 s -> 7.6 at death; closed by the victim +4.2 yd, by the tank +0.0 yd | replay/v5-realm5.html#t=1862 ([截图](replay/v5-realm5-1862.png)) | 坦克 1859 倒地后的连带死亡：四只战士和冰骸转向其余四人，萨满 在 1865 秒被近战和弧光切割打死，无人能接怪。这一行的截图没有单独看：属于坦克死后的团灭过程，站位以第 1 行的 1856 秒截图和事件流为准。 | 同第 1 行：根因是坦克在第二次同步爆发中死亡，坦克死后的死亡不单独设修法。证据: 事件流里四人的致死伤害全部发生在 1860 秒坦克死亡之后，来源都是原先打坦克的那几只怪。 |
| 3 | v5/realm5 | 1865 s (31:05) | mage_fire:1134 | summoned 1000 second ambush, lower (27 yd) | damage in window: TARGETED 阵亡的战士 melee 13878 (61%); TARGETED 怒骨冰骸 Frostbolt 8760 (39%)<br>gap 9.9 yd at 1860 s -> 8.3 at death; closed by the victim +1.7 yd, by the tank +0.0 yd | replay/v5-realm5.html#t=1862 ([截图](replay/v5-realm5-1862.png)) | 坦克 1859 倒地后的连带死亡：四只战士和冰骸转向其余四人，法师 在 1865 秒被近战和弧光切割打死，无人能接怪。这一行的截图没有单独看：属于坦克死后的团灭过程，站位以第 1 行的 1856 秒截图和事件流为准。 | 同第 1 行：根因是坦克在第二次同步爆发中死亡，坦克死后的死亡不单独设修法。证据: 事件流里四人的致死伤害全部发生在 1860 秒坦克死亡之后，来源都是原先打坦克的那几只怪。 |
| 4 | v5/realm5 | 1869 s (31:09) | rogue_assassination:1133 | summoned 1000 second ambush, lower (7 yd) | damage in window: TARGETED 阵亡的战士 melee 17702 (79%); TARGETED 怒骨冰骸 melee 4672 (21%)<br>gap 38.7 yd at 1855 s -> 31.6 at death; closed by the victim -0.2 yd, by the tank +7.3 yd | replay/v5-realm5.html#t=1866 ([截图](replay/v5-realm5-1866.png)) | 坦克 1859 倒地后的连带死亡：四只战士和冰骸转向其余四人，盗贼 在 1869 秒被近战和弧光切割打死，无人能接怪。这一行的截图没有单独看：属于坦克死后的团灭过程，站位以第 1 行的 1856 秒截图和事件流为准。 | 同第 1 行：根因是坦克在第二次同步爆发中死亡，坦克死后的死亡不单独设修法。证据: 事件流里四人的致死伤害全部发生在 1860 秒坦克死亡之后，来源都是原先打坦克的那几只怪。 |
| 5 | v5/realm5 | 1873 s (31:13) | priest_disc:1132 | summoned 1000 second ambush, lower (27 yd) | damage in window: TARGETED 阵亡的战士 melee 15715 (58%); TARGETED 阵亡的战士 Arcing Slice 11271 (42%)<br>gap 7.1 yd at 1862 s -> 7.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/v5-realm5.html#t=1870 ([截图](replay/v5-realm5-1870.png)) | 坦克 1859 倒地后的连带死亡：四只战士和冰骸转向其余四人，牧师 在 1873 秒被近战和弧光切割打死，无人能接怪。这一行的截图没有单独看：属于坦克死后的团灭过程，站位以第 1 行的 1856 秒截图和事件流为准。 | 同第 1 行：根因是坦克在第二次同步爆发中死亡，坦克死后的死亡不单独设修法。证据: 事件流里四人的致死伤害全部发生在 1860 秒坦克死亡之后，来源都是原先打坦克的那几只怪。 |
| 6 | v5/realm8 | 1049 s (17:29) | mage_fire:1174 | gossip 208 Arthas: the Town Hall (wp20), Epoch (72 yd) | damage in window: TARGETED 永恒猎人 melee 32596 (100%)<br>gap 38.1 yd at 1044 s -> 38.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/v5-realm8.html#t=1046 ([截图](replay/v5-realm8-1046.png)) | 市政厅内，永恒密探和永恒猎人一组两只。坦克和盗贼在东侧门口打密探，法师和萨满站在房间西北角，猎人 1041.8 起一直近战法师，离坦克 38 码，超出正义防御 30 码；坦克的正义防御在这 8 秒里给了另一名队员（guid 1173），两个嘲讽随后都在冷却（回放面板各剩 5 秒）。法师边挨打边读火球，8 秒吃了 12 下共 32596，牧师加了一口 6630 没顶住。真人：这组两只一起拉到坦克身边打，远程不单独站到房间另一头。回放 1046 秒截图已看：猎人在楼上西北角贴着法师，坦克在 38 码外的门口。 | 验收期间不改。与本轮六项改动无关。证据: 基线净化斯坦索姆 r5、r7 两场同一种怪（27743/27744）已有两次连打非坦克 9.5k、11.6k 的记录，护送和转波时队员与坦克脱节是该副本基线就有的近危。列入待修：市政厅这组的拉怪和站位。 |

## 逐次倒推

### 1. v5/realm5 1859 s (30:59) paladin_prot:1131

```
== paladin_prot:1131 died at 1860.0 s; tank paladin_prot:1131; window 1845.0-1860.0 s
 1844 hp  5227/26874 gap   0.0 | near: 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#448@3->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131 | tank did: divine protection
      1845.0 hit      0 怒骨冰骸#453 Frostbolt TARGETED
 1845 hp 15062/26874 gap   0.0 moved v 3.2 t 3.2 (gap +6.4) | near: 阵亡的战士#448@1->paladin_prot:1131, 阵亡的战士#449@1->paladin_prot:1131, 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#450@2->paladin_prot:1131
 1846 hp 15062/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#448@1->paladin_prot:1131, 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#449@2->paladin_prot:1131
 1847 hp 18084/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#450@1->paladin_prot:1131, 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131
 1848 hp 26874/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#450@1->paladin_prot:1131, 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131
      1848.3 hit      0 怒骨冰骸#453 Frostbolt TARGETED
 1849 hp 26874/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131
 1850 hp 26874/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131 | tank did: tank assist
 1851 hp 26874/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131 | tank did: hand of reckoning
      1851.5 hit      0 阵亡的战士#450 Arcing Slice TARGETED
      1851.7 hit      0 阵亡的战士#451 Arcing Slice TARGETED
      1851.9 hit      0 怒骨冰骸#453 Frostbolt TARGETED
      1852.0 hit      0 阵亡的战士#448 Arcing Slice TARGETED
 1852 hp 26874/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131 | tank did: tank assist
 1853 hp 26874/26874 gap   0.0 moved v 0.7 t 0.7 (gap +1.4) | near: Frostbite Invisible Stalker#461@1->0, 阵亡的战士#451@1->paladin_prot:1131, 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#449@2->paladin_prot:1131 | tank did: tank assist
      1853.9 hit      0 阵亡的战士#449 melee TARGETED
      1854.0 hit    683 阵亡的战士#448 melee TARGETED
 1854 hp 24659/26874 gap   0.0 moved v 7.8 t 7.8 (gap +15.6) | near: 阵亡的战士#451@3->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131, 阵亡的战士#450@3->paladin_prot:1131, 阵亡的战士#448@3->paladin_prot:1131, Frostbite Invisible Stalker#461@9->0
      1854.1 hit   1532 阵亡的战士#450 melee TARGETED
 1855 hp 23207/26874 gap   0.0 moved v 5.5 t 5.5 (gap +11.0) | near: 阵亡的战士#449@2->paladin_prot:1131, 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131 | tank did: holy shield
      1855.3 hit   1452 阵亡的战士#451 melee TARGETED
 1856 hp 23207/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#449@2->paladin_prot:1131, 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131
 1857 hp 23207/26874 gap   0.0 moved v 1.0 t 1.0 (gap +2.1) | near: 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131 | tank did: reach melee
      1857.7 hit    476 阵亡的战士#451 melee TARGETED
      1858.0 hit   2309 阵亡的战士#449 melee TARGETED
      1858.0 hit   2620 阵亡的战士#448 melee TARGETED
 1858 hp  7561/26874 gap   0.0 moved v 2.3 t 2.3 (gap +4.7) | near: 阵亡的战士#450@2->paladin_prot:1131, 阵亡的战士#451@2->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131 | tank did: reach melee
      1858.1 hit   3962 阵亡的战士#449 Arcing Slice TARGETED
      1858.1 hit   2417 阵亡的战士#450 melee TARGETED
      1858.2 hit   7562 怒骨冰骸#453 Frostbolt CAST(on him; meleeing mage_fire:1134)
 1859 hp  3403/26874 gap   0.0 moved v 2.9 t 2.9 (gap +5.8) | near: 阵亡的战士#448@3->paladin_prot:1131, 阵亡的战士#450@3->paladin_prot:1131, 阵亡的战士#449@3->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131 | tank did: set facing
      1859.4 hit   3871 阵亡的战士#450 Arcing Slice TARGETED
      1859.4 hit   3815 阵亡的战士#451 Arcing Slice TARGETED
      1860.0 hit   2359 阵亡的战士#449 melee TARGETED
      1860.0 hit   2008 阵亡的战士#448 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 15856 (45%); TARGETED 阵亡的战士 Arcing Slice 11648 (33%); CAST 怒骨冰骸 Frostbolt 7562 (22%); TARGETED 怒骨冰骸 Frostbolt 0 (0%)
   gap 0.0 yd at 1844 s -> 0.0 at death; closed by the victim -23.5 yd, by the tank -23.5 yd
```

### 2. v5/realm5 1865 s (31:05) shaman_elemental:1135

```
== shaman_elemental:1135 died at 1866.0 s; tank paladin_prot:1131; window 1851.0-1866.0 s
 1850 hp 16289/16289 gap   3.6 | near: 阵亡的战士#449@1->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131, 阵亡的战士#450@4->paladin_prot:1131 | tank did: tank assist
 1851 hp 16289/16289 gap   3.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#449@1->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131, 阵亡的战士#450@4->paladin_prot:1131 | tank did: hand of reckoning
 1852 hp 16289/16289 gap   3.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#449@1->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131, 阵亡的战士#450@4->paladin_prot:1131 | tank did: tank assist
 1853 hp 16289/16289 gap   3.0 moved v 0.0 t 0.7 (gap -0.6) | near: 阵亡的战士#449@1->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131, Frostbite Invisible Stalker#461@4->0, 阵亡的战士#450@4->paladin_prot:1131 | tank did: tank assist
 1854 hp 16289/16289 gap   4.4 moved v 2.7 t 7.8 (gap +5.4) | near: 阵亡的战士#449@3->paladin_prot:1131, 阵亡的战士#448@3->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131, 阵亡的战士#450@3->paladin_prot:1131, Frostbite Invisible Stalker#461@6->0
 1855 hp 16289/16289 gap   7.3 moved v 7.5 t 5.5 (gap +8.0) | near: 阵亡的战士#449@7->paladin_prot:1131, 阵亡的战士#448@7->paladin_prot:1131, 阵亡的战士#451@7->paladin_prot:1131, 阵亡的战士#450@7->paladin_prot:1131 | tank did: holy shield
 1856 hp 16289/16289 gap   7.0 moved v 1.2 t 0.0 (gap -0.3) | near: 阵亡的战士#451@5->paladin_prot:1131, 阵亡的战士#449@6->paladin_prot:1131, 阵亡的战士#448@6->paladin_prot:1131, 阵亡的战士#450@6->paladin_prot:1131
 1857 hp 16289/16289 gap   7.7 moved v 0.9 t 1.0 (gap +0.7) | near: 阵亡的战士#451@5->paladin_prot:1131, 阵亡的战士#449@6->paladin_prot:1131, 阵亡的战士#448@8->paladin_prot:1131, 阵亡的战士#450@8->paladin_prot:1131 | tank did: reach melee
 1858 hp 16289/16289 gap   9.5 moved v 0.7 t 2.3 (gap +1.7) | near: 阵亡的战士#449@7->paladin_prot:1131, 阵亡的战士#451@8->paladin_prot:1131, 阵亡的战士#448@8->paladin_prot:1131, 阵亡的战士#450@8->paladin_prot:1131 | tank did: reach melee
 1859 hp 16289/16289 gap  10.4 moved v 1.8 t 2.9 (gap +1.1) | near: 阵亡的战士#450@8->paladin_prot:1131, 阵亡的战士#449@8->paladin_prot:1131, 阵亡的战士#451@8->paladin_prot:1131, 阵亡的战士#448@8->paladin_prot:1131 | tank did: set facing
 1860 hp 16289/16289 gap  11.8 moved v 0.0 t 2.7 (gap +1.4)
 1861 hp 16289/16289 gap  10.1 moved v 2.3 t 0.0 (gap -1.7) | near: 阵亡的战士#449@3->shaman_elemental:1135, 阵亡的战士#450@3->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134, 阵亡的战士#451@3->shaman_elemental:1135
      1862.0 hit   3377 阵亡的战士#449 melee TARGETED
 1862 hp  7204/16289 gap   7.6 moved v 5.1 t 0.0 (gap -2.5) | near: 阵亡的战士#451@1->shaman_elemental:1135, 阵亡的战士#449@2->shaman_elemental:1135, 阵亡的战士#450@3->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134
      1862.2 hit   2564 阵亡的战士#450 melee TARGETED
      1862.5 hit   3144 阵亡的战士#451 melee TARGETED
 1863 hp  8494/16289 gap   7.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@1->shaman_elemental:1135, 阵亡的战士#449@2->shaman_elemental:1135, 阵亡的战士#450@3->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134
      1864.0 hit      0 阵亡的战士#449 melee TARGETED
 1864 hp  7943/16289 gap   7.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@1->shaman_elemental:1135, 阵亡的战士#449@2->shaman_elemental:1135, 阵亡的战士#450@3->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134
      1864.2 hit    551 阵亡的战士#450 melee TARGETED
      1864.9 hit   3275 阵亡的战士#451 melee TARGETED
 1865 hp   183/16289 gap   7.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@1->shaman_elemental:1135, 阵亡的战士#449@2->shaman_elemental:1135, 阵亡的战士#450@3->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134
      1865.5 hit   4485 阵亡的战士#449 Arcing Slice TARGETED
      1866.0 hit   2846 阵亡的战士#449 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 15757 (78%); TARGETED 阵亡的战士 Arcing Slice 4485 (22%)
   gap 11.8 yd at 1860 s -> 7.6 at death; closed by the victim +4.2 yd, by the tank +0.0 yd
```

### 3. v5/realm5 1865 s (31:05) mage_fire:1134

```
== mage_fire:1134 died at 1866.0 s; tank paladin_prot:1131; window 1851.0-1866.0 s
 1850 hp 16473/16473 gap   3.6 | near: 阵亡的战士#449@1->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131, 阵亡的战士#450@4->paladin_prot:1131 | tank did: tank assist
 1851 hp 16473/16473 gap   3.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#449@1->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131, 阵亡的战士#450@4->paladin_prot:1131 | tank did: hand of reckoning
 1852 hp 16473/16473 gap   3.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#449@1->paladin_prot:1131, 阵亡的战士#448@2->paladin_prot:1131, 阵亡的战士#451@3->paladin_prot:1131, 阵亡的战士#450@4->paladin_prot:1131 | tank did: tank assist
 1853 hp 16473/16473 gap   4.0 moved v 1.0 t 0.7 (gap +0.4) | near: 阵亡的战士#449@2->paladin_prot:1131, 阵亡的战士#448@3->paladin_prot:1131, 阵亡的战士#451@4->paladin_prot:1131, Frostbite Invisible Stalker#461@5->0, 阵亡的战士#450@5->paladin_prot:1131 | tank did: tank assist
 1854 hp 16473/16473 gap   6.4 moved v 7.4 t 7.8 (gap +8.5) | near: 阵亡的战士#449@8->paladin_prot:1131, 阵亡的战士#448@8->paladin_prot:1131, 阵亡的战士#451@8->paladin_prot:1131, 阵亡的战士#450@8->paladin_prot:1131
 1855 hp 16473/16473 gap   7.1 moved v 1.7 t 5.5 (gap +2.0) | near: 阵亡的战士#449@7->paladin_prot:1131, 阵亡的战士#448@7->paladin_prot:1131, 阵亡的战士#451@7->paladin_prot:1131, 阵亡的战士#450@7->paladin_prot:1131 | tank did: holy shield
 1856 hp 16473/16473 gap   6.8 moved v 1.1 t 0.0 (gap -0.3) | near: 阵亡的战士#451@5->paladin_prot:1131, 阵亡的战士#449@6->paladin_prot:1131, 阵亡的战士#448@6->paladin_prot:1131, 阵亡的战士#450@6->paladin_prot:1131
 1857 hp 16473/16473 gap   7.8 moved v 1.4 t 1.0 (gap +0.8) | near: 阵亡的战士#451@6->paladin_prot:1131, 阵亡的战士#449@7->paladin_prot:1131, 阵亡的战士#448@8->paladin_prot:1131, 阵亡的战士#450@8->paladin_prot:1131 | tank did: reach melee
 1858 hp 16473/16473 gap   8.9 moved v 1.4 t 2.3 (gap +1.3) | near: 阵亡的战士#449@6->paladin_prot:1131, 阵亡的战士#451@7->paladin_prot:1131, 阵亡的战士#448@7->paladin_prot:1131, 阵亡的战士#450@7->paladin_prot:1131 | tank did: reach melee
 1859 hp 16473/16473 gap   9.5 moved v 2.4 t 2.9 (gap +1.1) | near: 阵亡的战士#450@7->paladin_prot:1131, 阵亡的战士#449@8->paladin_prot:1131, 阵亡的战士#448@8->paladin_prot:1131, 阵亡的战士#451@8->paladin_prot:1131 | tank did: set facing
 1860 hp 16473/16473 gap   9.9 moved v 1.0 t 2.7 (gap +0.6) | near: 阵亡的战士#449@9->mage_fire:1134, 阵亡的战士#450@9->mage_fire:1134, 阵亡的战士#448@9->mage_fire:1134, 阵亡的战士#451@9->mage_fire:1134, Frostbite Invisible Stalker#461@9->mage_fire:1134
 1861 hp 13636/16473 gap   8.3 moved v 3.2 t 0.0 (gap -1.7) | near: 阵亡的战士#449@2->shaman_elemental:1135, 阵亡的战士#450@2->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134, 阵亡的战士#451@3->shaman_elemental:1135
      1861.6 hit   5985 怒骨冰骸#453 Frostbolt TARGETED
      1862.0 hit   4318 阵亡的战士#448 melee TARGETED
 1862 hp  9318/16473 gap   8.3 moved v 0.1 t 0.0 (gap -0.0) | near: 阵亡的战士#451@1->shaman_elemental:1135, 阵亡的战士#449@1->shaman_elemental:1135, 阵亡的战士#450@2->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134
 1863 hp  9318/16473 gap   8.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@1->shaman_elemental:1135, 阵亡的战士#449@1->shaman_elemental:1135, 阵亡的战士#450@2->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134
      1864.0 hit   5077 阵亡的战士#448 melee TARGETED
 1864 hp  5579/16473 gap   8.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@1->shaman_elemental:1135, 阵亡的战士#449@1->shaman_elemental:1135, 阵亡的战士#450@2->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134
 1865 hp  4207/16473 gap   8.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#451@1->shaman_elemental:1135, 阵亡的战士#449@1->shaman_elemental:1135, 阵亡的战士#450@2->shaman_elemental:1135, 阵亡的战士#448@3->mage_fire:1134
      1865.0 hit   2775 怒骨冰骸#453 Frostbolt TARGETED
      1866.0 hit   4483 阵亡的战士#448 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 13878 (61%); TARGETED 怒骨冰骸 Frostbolt 8760 (39%)
   gap 9.9 yd at 1860 s -> 8.3 at death; closed by the victim +1.7 yd, by the tank +0.0 yd
```

### 4. v5/realm5 1869 s (31:09) rogue_assassination:1133

```
== rogue_assassination:1133 died at 1869.9 s; tank paladin_prot:1131; window 1854.9-1869.9 s
 1854 hp 18524/18524 gap  34.1 | near: 怒骨冰骸#453@2->mage_fire:1134, 怒骨冰骸#452@3->paladin_prot:1131
 1855 hp 18524/18524 gap  38.7 moved v 0.0 t 5.5 (gap +4.7) | near: 怒骨冰骸#453@2->mage_fire:1134, 怒骨冰骸#452@3->paladin_prot:1131 | tank did: holy shield
 1856 hp 18524/18524 gap  38.7 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#453@2->mage_fire:1134, 怒骨冰骸#452@3->paladin_prot:1131
 1857 hp 18524/18524 gap  37.0 moved v 1.2 t 1.0 (gap -1.7) | near: 怒骨冰骸#453@2->mage_fire:1134, 怒骨冰骸#452@4->shaman_elemental:1135 | tank did: reach melee
 1858 hp 18524/18524 gap  33.6 moved v 2.1 t 2.3 (gap -3.5) | near: 怒骨冰骸#452@2->shaman_elemental:1135, 怒骨冰骸#453@3->mage_fire:1134 | tank did: reach melee
 1859 hp 18524/18524 gap  31.0 moved v 0.0 t 2.9 (gap -2.6) | near: 怒骨冰骸#452@2->shaman_elemental:1135, 怒骨冰骸#453@3->mage_fire:1134 | tank did: set facing
 1860 hp 18524/18524 gap  28.3 moved v 0.0 t 2.7 (gap -2.6) | near: 怒骨冰骸#452@2->shaman_elemental:1135, 怒骨冰骸#453@3->mage_fire:1134
 1861 hp 18524/18524 gap  31.6 moved v 3.5 t 0.0 (gap +3.3) | near: 怒骨冰骸#453@2->mage_fire:1134
 1862 hp 18524/18524 gap  31.6 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#453@2->mage_fire:1134
 1863 hp 18524/18524 gap  31.6 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#453@2->mage_fire:1134
 1864 hp 18524/18524 gap  31.6 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#453@2->mage_fire:1134
 1865 hp 18524/18524 gap  31.6 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#453@2->mage_fire:1134
 1866 hp 18524/18524 gap  31.6 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#453@2->rogue_assassination:1133
 1867 hp 13852/18524 gap  31.6 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#453@2->rogue_assassination:1133
      1867.2 hit   4672 怒骨冰骸#453 melee TARGETED
 1868 hp 13852/18524 gap  31.6 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#453@2->shaman_elemental:1135
 1869 hp  9276/18524 gap  31.6 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#453@2->shaman_elemental:1135, 阵亡的战士#451@5->rogue_assassination:1133, 阵亡的战士#449@6->rogue_assassination:1133, 阵亡的战士#450@6->rogue_assassination:1133, 阵亡的战士#448@7->rogue_assassination:1133
      1869.6 hit   4576 阵亡的战士#451 melee TARGETED
      1869.8 hit   3808 阵亡的战士#449 melee TARGETED
      1869.8 hit   4573 阵亡的战士#450 melee TARGETED
      1869.9 hit   4745 阵亡的战士#448 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 17702 (79%); TARGETED 怒骨冰骸 melee 4672 (21%)
   gap 38.7 yd at 1855 s -> 31.6 at death; closed by the victim -0.2 yd, by the tank +7.3 yd
```

### 5. v5/realm5 1873 s (31:13) priest_disc:1132

```
== priest_disc:1132 died at 1873.6 s; tank paladin_prot:1131; window 1858.6-1873.6 s
 1858 hp 17050/17050 gap   5.5 | near: 阵亡的战士#450@7->paladin_prot:1131, 阵亡的战士#448@7->paladin_prot:1131, 阵亡的战士#451@7->paladin_prot:1131, 阵亡的战士#449@8->paladin_prot:1131 | tank did: reach melee
 1859 hp 17050/17050 gap   2.9 moved v 0.0 t 2.9 (gap -2.6) | near: 阵亡的战士#448@5->paladin_prot:1131, 阵亡的战士#449@5->paladin_prot:1131, 阵亡的战士#450@5->paladin_prot:1131, 阵亡的战士#451@6->paladin_prot:1131 | tank did: set facing
 1860 hp 14398/17050 gap   2.8 moved v 0.0 t 2.7 (gap -0.1) | near: 阵亡的战士#451@3->mage_fire:1134, 阵亡的战士#450@3->mage_fire:1134, 阵亡的战士#448@3->mage_fire:1134, 阵亡的战士#449@3->mage_fire:1134
      1860.1 hit   3989 阵亡的战士#451 melee TARGETED
      1860.1 hit   2652 阵亡的战士#450 melee TARGETED
 1861 hp 14398/17050 gap   6.3 moved v 4.2 t 0.0 (gap +3.5)
 1862 hp 14398/17050 gap   7.1 moved v 0.8 t 0.0 (gap +0.8)
 1863 hp 14398/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0)
 1864 hp 14398/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0)
 1865 hp 14398/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0)
 1866 hp 14398/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0)
 1867 hp 14398/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0)
 1868 hp 14398/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0)
 1869 hp 15661/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0)
 1870 hp 15661/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0)
 1871 hp 17050/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0)
 1872 hp 17050/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#448@6->priest_disc:1132, 阵亡的战士#450@6->priest_disc:1132, 阵亡的战士#449@6->priest_disc:1132, 阵亡的战士#451@7->priest_disc:1132
      1872.7 hit      0 阵亡的战士#448 melee TARGETED
      1872.8 hit    775 阵亡的战士#450 melee TARGETED
      1872.8 hit   4012 阵亡的战士#449 melee TARGETED
      1872.9 hit   4287 阵亡的战士#451 melee TARGETED
 1873 hp 17050/17050 gap   7.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#448@6->priest_disc:1132, 阵亡的战士#450@6->priest_disc:1132, 阵亡的战士#449@6->priest_disc:1132, 阵亡的战士#451@7->priest_disc:1132
      1873.5 hit   5653 阵亡的战士#449 Arcing Slice TARGETED
      1873.6 hit   5618 阵亡的战士#451 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 melee 15715 (58%); TARGETED 阵亡的战士 Arcing Slice 11271 (42%)
   gap 7.1 yd at 1862 s -> 7.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 6. v5/realm8 1049 s (17:29) mage_fire:1174

```
== mage_fire:1174 died at 1049.6 s; tank paladin_prot:1171; window 1034.6-1049.6 s
 1034 hp 16473/16473 gap  26.3 | tank did: drink
 1035 hp 16473/16473 gap  26.3 moved v 0.0 t 0.0 (gap -0.0)
 1036 hp 16473/16473 gap  26.3 moved v 0.0 t 0.0 (gap -0.0)
 1037 hp 16473/16473 gap  26.5 moved v 3.7 t 4.0 (gap +0.2) | tank did: dungeon run advance
 1038 hp 16473/16473 gap  27.2 moved v 7.2 t 8.1 (gap +0.7)
 1039 hp 16473/16473 gap  27.0 moved v 6.6 t 8.1 (gap -0.4) | tank did: loot roll
 1040 hp 16473/16473 gap  32.4 moved v 0.0 t 6.2 (gap +5.4) | tank did: drop target
 1041 hp 16473/16473 gap  33.0 moved v 0.0 t 4.8 (gap +0.7) | near: 永恒猎人#553@6->mage_fire:1174 | tank did: tank assist
      1041.8 hit   5100 永恒猎人#553 melee TARGETED
      1041.8 hit   2269 永恒猎人#553 melee TARGETED
 1042 hp 10394/16473 gap  33.4 moved v 0.0 t 1.6 (gap +0.4) | near: 永恒猎人#553@3->mage_fire:1174 | tank did: righteous defense on party
 1043 hp 12024/16473 gap  36.5 moved v 2.8 t 1.8 (gap +3.2) | near: 永恒猎人#553@5->mage_fire:1174 | tank did: tank face
      1043.3 hit      0 永恒猎人#553 melee TARGETED
      1043.4 hit   1416 永恒猎人#553 melee TARGETED
 1044 hp 15117/16473 gap  38.1 moved v 2.2 t 0.0 (gap +1.6) | near: 永恒猎人#553@4->mage_fire:1174
      1044.8 hit    912 永恒猎人#553 melee TARGETED
 1045 hp 15561/16473 gap  38.1 moved v 0.0 t 0.0 (gap -0.0) | near: 永恒猎人#553@3->mage_fire:1174 | tank did: avenger's shield
 1046 hp  9105/16473 gap  38.1 moved v 0.0 t 0.0 (gap -0.0) | near: 永恒猎人#553@3->mage_fire:1174
      1046.1 hit   4656 永恒猎人#553 melee TARGETED
      1046.1 hit   1800 永恒猎人#553 melee TARGETED
 1047 hp 11491/16473 gap  38.1 moved v 0.0 t 0.0 (gap -0.0) | near: 永恒猎人#553@1->mage_fire:1174
      1047.4 hit   2093 永恒猎人#553 melee TARGETED
      1047.4 hit   2151 永恒猎人#553 melee TARGETED
 1048 hp 11491/16473 gap  38.1 moved v 0.0 t 0.0 (gap -0.0) | near: 永恒猎人#553@1->mage_fire:1174
      1048.5 hit   4341 永恒猎人#553 melee TARGETED
      1048.5 hit   2057 永恒猎人#553 melee TARGETED
 1049 hp  5093/16473 gap  38.1 moved v 0.0 t 0.0 (gap -0.0) | near: 永恒猎人#553@1->mage_fire:1174
      1049.6 hit   3922 永恒猎人#553 melee TARGETED
      1049.6 hit   1879 永恒猎人#553 melee TARGETED
   damage in window: TARGETED 永恒猎人 melee 32596 (100%)
   gap 38.1 yd at 1044 s -> 38.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

