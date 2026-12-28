# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/hfull1145

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | hfull1145/realm3 | 2756 s (45:56) | paladin_prot:1116 | summoned 1680 Scourgelord Tyrannus (24 yd) | damage in window: TARGETED 天灾领主泰兰努斯 melee 3045 (73%); member rogue_assassination:1118 Overlord's Brand 876 (21%); member mage_fire:1119 Overlord's Brand 264 (6%)<br>gap 0.0 yd at 2741 s -> 0.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/hfull1145-realm3.html#t=2753 ([截图](replay/hfull1145-realm3-2753.png)) | 牧师被一排寒冰冲击隔在 50 多码外，“靠近坦克”和“离开冰面”每拍互相推翻，原地来回约 45 秒，坦克从约 5 千血慢慢掉光 | H5-120：致死第 1 次，按收尾标准只记账；再致死一次就改 |
| 2 | hfull1145/realm3 | 2758 s (45:58) | rogue_assassination:1118 | summoned 1680 Scourgelord Tyrannus (16 yd) | damage in window: TARGETED 天灾领主泰兰努斯 Forceful Smash 27188 (74%); SPLASH 霜牙 Hoarfrost 9503 (26%)<br>gap 10.2 yd at 2743 s -> 10.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/hfull1145-realm3.html#t=2755 ([截图](replay/hfull1145-realm3-2755.png)) | 坦克死后首领转向旁边的盗贼，一下强力猛击 27188 | 随第 1 条 |

## 逐次倒推

### 1. hfull1145/realm3 2756 s (45:56) paladin_prot:1116

```
== paladin_prot:1116 died at 2756.7 s; tank paladin_prot:1116; window 2741.7-2756.7 s
 2741 hp  3826/28894 gap   0.0 | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2742 hp  3674/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116 | tank did: shield of righteousness
      2742.6 hit    152 mage_fire:1119#119 Overlord's Brand member
 2743 hp  3562/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
      2743.6 hit    112 mage_fire:1119#119 Overlord's Brand member
 2744 hp  3562/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2745 hp  3562/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2746 hp  3562/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2747 hp  2804/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116 | tank did: holy shield
      2747.1 hit    466 天灾领主泰兰努斯#179 melee TARGETED
      2747.7 hit    292 rogue_assassination:1118#118 Overlord's Brand member
 2748 hp  2804/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2749 hp  2142/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
      2749.5 hit    662 天灾领主泰兰努斯#179 melee TARGETED
 2750 hp  1850/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
      2750.7 hit    292 rogue_assassination:1118#118 Overlord's Brand member
 2751 hp  1238/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
      2751.9 hit    612 天灾领主泰兰努斯#179 melee TARGETED
 2752 hp  1238/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2753 hp   946/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
      2753.7 hit    292 rogue_assassination:1118#118 Overlord's Brand member
 2754 hp   946/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2755 hp   946/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2756 hp     0/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@7->rogue_assassination:1118
      2756.7 hit   1305 天灾领主泰兰努斯#179 melee TARGETED
   damage in window: TARGETED 天灾领主泰兰努斯 melee 3045 (73%); member rogue_assassination:1118 Overlord's Brand 876 (21%); member mage_fire:1119 Overlord's Brand 264 (6%)
   gap 0.0 yd at 2741 s -> 0.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 2. hfull1145/realm3 2758 s (45:58) rogue_assassination:1118

```
== rogue_assassination:1118 died at 2758.5 s; tank paladin_prot:1116; window 2743.5-2758.5 s
 2743 hp 18524/18524 gap  10.2 | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2744 hp 18524/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2745 hp 18524/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2746 hp 18524/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2747 hp 18524/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116 | tank did: holy shield
 2748 hp 18524/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2749 hp 18524/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2750 hp 18524/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2751 hp 18524/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2752 hp  9021/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
      2752.7 hit   9503 霜牙#178 Hoarfrost SPLASH(on 0)
 2753 hp  9021/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2754 hp  9021/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2755 hp  9021/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@5->paladin_prot:1116
 2756 hp  9021/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@3->rogue_assassination:1118
 2757 hp 10217/18524 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@2->rogue_assassination:1118
 2758 hp     0/16384 gap  10.2 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾领主泰兰努斯#179@3->shaman_elemental:1120
      2758.5 hit  27188 天灾领主泰兰努斯#179 Forceful Smash TARGETED
   damage in window: TARGETED 天灾领主泰兰努斯 Forceful Smash 27188 (74%); SPLASH 霜牙 Hoarfrost 9503 (26%)
   gap 10.2 yd at 2743 s -> 10.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

