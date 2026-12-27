# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/hpass1102

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | hpass1102/realm1 | 2582 s (43:02) | shaman_elemental:1120 | pack 1586 2xWrathbone Skeleton, 2xFallen Warrior (hold/from: the tank's own pull spot, 1055-1058,80-87, is out of sight from the south where the healer comes; the priest stood 6-29 yd off unable to heal and the tank died, pos_fw r8 and pos_open r5; .raidtest los: hold to from and 3 yd round it all clear. stay=1: a rogue catching up ran 5 yd past the tank and pulled it, pos_fw r8) (25 yd) | damage in window: TARGETED 阵亡的战士 melee 12323 (69%); CAST 阵亡的战士 Arcing Slice 5664 (31%)<br>gap 10.1 yd at 2574 s -> 9.7 at death; closed by the victim +1.2 yd, by the tank -1.0 yd | replay/hpass1102-realm1.html#t=2579 ([截图](replay/hpass1102-realm1-2579.png)) | 1. 坦克对战士 #228 只有 47 仇恨时，没进战斗的法师就在读条（第 109 轮让全队提前思考的副作用），怪先转法师再转萨满。2. 牧师躲冰锥按坦克选落点，走到看不见萨满的位置，“躲冰锥”和“走近伤员”来回 4 秒，萨满 47% 起没得到任何治疗 | 第 111 轮 5b829272：只有坦克和治疗提前思考。第 112 轮：治疗躲避选点优先看得见伤员的点。和第 110 轮的岩石改动无关 |

## 逐次倒推

### 1. hpass1102/realm1 2582 s (43:02) shaman_elemental:1120

```
== shaman_elemental:1120 died at 2582.4 s; tank paladin_prot:1116; window 2567.4-2582.4 s
 2567 hp 13605/17239 gap   8.8 | tank did: collapsing icicle
 2568 hp 13605/17239 gap   9.0 moved v 0.0 t 0.5 (gap +0.2) | tank did: flash of light on party
 2569 hp 16431/17239 gap   9.0 moved v 0.0 t 0.0 (gap -0.0)
 2570 hp 16431/17239 gap   7.6 moved v 2.3 t 4.8 (gap -0.6) | near: 塌落的冰锥#953@8->0 | tank did: dungeon run advance
 2571 hp 16488/17239 gap   9.5 moved v 4.8 t 8.0 (gap +1.9)
 2572 hp 16488/17239 gap   4.9 moved v 7.6 t 3.0 (gap -4.5)
 2573 hp 16545/17239 gap   2.2 moved v 4.9 t 2.2 (gap -2.7)
 2574 hp 16545/17239 gap  10.1 moved v 1.6 t 7.8 (gap +8.4) | tank did: drop target
 2575 hp 16602/17239 gap   8.6 moved v 1.4 t 2.5 (gap -1.4) | tank did: collapsing icicle
 2576 hp 16602/17239 gap   9.1 moved v 0.0 t 0.9 (gap +0.6) | near: 阵亡的战士#208@9->paladin_prot:1116, 怒骨骷髅#187@9->paladin_prot:1116
 2577 hp 16602/17239 gap   9.3 moved v 0.0 t 0.1 (gap +0.1) | near: 阵亡的战士#228@7->mage_fire:1119, 阵亡的战士#208@8->paladin_prot:1116, 怒骨骷髅#231@9->paladin_prot:1116, 怒骨骷髅#187@9->paladin_prot:1116 | tank did: hand of reckoning
 2578 hp  8134/17239 gap   7.3 moved v 0.0 t 2.1 (gap -1.9) | near: 阵亡的战士#228@2->shaman_elemental:1120, 阵亡的战士#208@8->paladin_prot:1116, 怒骨骷髅#231@9->paladin_prot:1116, 怒骨骷髅#187@9->paladin_prot:1116 | tank did: holy shield
      2578.4 hit   2804 阵亡的战士#228 melee TARGETED
      2578.5 hit   5664 阵亡的战士#228 Arcing Slice CAST(on him; meleeing mage_fire:1119)
 2579 hp  8134/17239 gap   8.3 moved v 0.0 t 1.8 (gap +1.0) | near: 阵亡的战士#228@2->shaman_elemental:1120, 阵亡的战士#208@8->paladin_prot:1116, 怒骨骷髅#231@9->paladin_prot:1116, 怒骨骷髅#187@9->paladin_prot:1116
 2580 hp  1722/17239 gap   8.6 moved v 0.0 t 1.9 (gap +0.4) | near: 阵亡的战士#228@2->shaman_elemental:1120, 阵亡的战士#208@8->paladin_prot:1116, 怒骨骷髅#231@9->paladin_prot:1116, 怒骨骷髅#187@9->paladin_prot:1116 | tank did: avenger's shield
      2580.4 hit   6412 阵亡的战士#228 melee TARGETED
 2581 hp  1722/17239 gap   8.3 moved v 0.0 t 2.3 (gap -0.3) | near: 阵亡的战士#228@2->shaman_elemental:1120, 阵亡的战士#208@8->paladin_prot:1116, 怒骨骷髅#231@9->paladin_prot:1116, 怒骨骷髅#187@9->paladin_prot:1116
 2582 hp     0/14149 gap   9.7 moved v 0.0 t 5.3 (gap +1.4) | near: 阵亡的战士#228@4->paladin_prot:1116, 阵亡的战士#208@8->paladin_prot:1116, 怒骨骷髅#231@9->paladin_prot:1116, 怒骨骷髅#187@9->paladin_prot:1116 | tank did: tank assist
      2582.4 hit   3107 阵亡的战士#228 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 12323 (69%); CAST 阵亡的战士 Arcing Slice 5664 (31%)
   gap 10.1 yd at 2574 s -> 9.7 at death; closed by the victim +1.2 yd, by the tank -1.0 yd
```

