# 死亡表：../wow335-data/investigations/vh-run-2026-12-15/b5

6 场，4 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | b5/realm2 | 710 s (11:50) | rogue_assassination:1138 | summoned 90 Portal Guardian / Keepers (51 yd) | damage in window: CAST 32191 Backstab 22299 (85%); TARGETED 32191 melee 3937 (15%)<br>gap 18.4 yd at 701 s -> 8.5 at death; closed by the victim +32.9 yd, by the tank -24.5 yd | replay/b5-realm2.html#t=707 | 坦克停在门外约 9 码时盗贼继续跟到 10.6 码，接敌后又背向三名潜伏者 | P7 提前停步，精英门消失后不再向外跑 |
| 2 | b5/realm2 | 798 s (13:18) | shaman_elemental:1140 | summoned 89 at the seal (22 yd) | damage in window: TARGETED 30961 melee 10192 (50%); TARGETED 30662 melee 7468 (36%); TARGETED 30961 Brutal Strike 2824 (14%)<br>gap 14.9 yd at 786 s -> 8.1 at death; closed by the victim +0.0 yd, by the tank +6.8 yd | replay/b5-realm2.html#t=795 | 萨满站在 0 号门通往封印的途中，先接四只，仍在原位群攻 | P10 带增援回坦克 |
| 3 | b5/realm6 | 551 s (9:11) | shaman_elemental:1140 | summoned 90 Portal Guardian / Keepers (56 yd) | damage in window: TARGETED 30962 melee 9335 (42%); TARGETED 30961 melee 9117 (41%); TARGETED 30963 melee 2654 (12%); TARGETED 30961 Brutal Strike 1083 (5%)<br>gap 38.5 yd at 545 s -> 34.0 at death; closed by the victim +4.5 yd, by the tank +0.0 yd | replay/b5-realm6.html#t=548 | 刷怪前萨满横穿门边，坦克带着守卫在另一侧 | P8 本侧避让，P9 坦克留守，P10 带怪归队 |
| 4 | b5/realm6 | 767 s (12:47) | shaman_elemental:1140 | summoned 90 Portal Guardian / Keepers (53 yd) | damage in window: TARGETED 32191 melee 12927 (69%); TARGETED 30667 melee 5716 (31%)<br>gap 28.0 yd at 754 s -> 6.7 at death; closed by the victim +7.5 yd, by the tank +13.1 yd | replay/b5-realm6.html#t=764 | 萨满在上一波撤离点喝水，下一扇门正好在身边，接怪后仍群攻 | P10 被精英追击先靠近坦克。饮水中途出现新门仍有风险 |

## 逐次倒推

### 1. b5/realm2 710 s (11:50) rogue_assassination:1138

```
== rogue_assassination:1138 died at 710.5 s; tank paladin_prot:1136; window 695.5-710.5 s
  695 hp 18524/18524 gap   4.5 | tank did: apply stone
  696 hp 18524/18524 gap   2.6 moved v 1.0 t 1.0 (gap -1.9) | tank did: dungeon run advance
  697 hp 18524/18524 gap  13.2 moved v 7.9 t 8.1 (gap +5.9)
  698 hp 18524/18524 gap  12.7 moved v 7.9 t 7.5 (gap -0.5) | tank did: loot
  699 hp 18524/18524 gap   9.6 moved v 8.1 t 6.9 (gap -4.3) | tank did: dungeon run advance
  700 hp 18524/18524 gap  15.0 moved v 4.7 t 8.1 (gap +4.9) | tank did: loot
  701 hp 18524/18524 gap  18.4 moved v 4.7 t 8.1 (gap +3.4) | tank did: loot
  702 hp 18524/18524 gap  18.1 moved v 8.1 t 7.7 (gap -0.3) | tank did: loot
  703 hp 18524/18524 gap  14.7 moved v 8.0 t 4.6 (gap -3.4) | tank did: add all loot
  704 hp 18524/18524 gap   8.6 moved v 8.0 t 1.3 (gap -6.1) | tank did: dungeon run advance
  705 hp 18524/18524 gap  10.6 moved v 4.9 t 6.5 (gap +2.6)
  706 hp 18524/18524 gap   4.4 moved v 6.6 t 0.0 (gap -6.2) | tank did: apply stone
  707 hp 18524/18524 gap   2.6 moved v 2.3 t 0.0 (gap -1.8)
  708 hp 18524/18524 gap   6.1 moved v 0.0 t 4.5 (gap +3.6) | near: 32191#160@7->paladin_prot:1136, 32191#161@8->rogue_assassination:1138, 32191#162@9->rogue_assassination:1138 | tank did: consecration
      708.5 hit   3937 32191#162 melee TARGETED
  709 hp 14587/18524 gap   3.9 moved v 6.0 t 1.2 (gap -2.3) | near: 32191#162@4->paladin_prot:1136, 32191#160@4->paladin_prot:1136, 32191#161@4->paladin_prot:1136 | tank did: tank assist
  710 hp  8263/18524 gap   8.5 moved v 7.9 t 0.9 (gap +5.5)
      710.3 hit   6324 32191#160 Backstab CAST(on him; meleeing paladin_prot:1136)
      710.5 hit   8009 32191#162 Backstab CAST(on him; meleeing paladin_prot:1136)
      710.5 hit   7966 32191#161 Backstab CAST(on him; meleeing paladin_prot:1136)
   damage in window: CAST 32191 Backstab 22299 (85%); TARGETED 32191 melee 3937 (15%)
   gap 18.4 yd at 701 s -> 8.5 at death; closed by the victim +32.9 yd, by the tank -24.5 yd
```

### 2. b5/realm2 798 s (13:18) shaman_elemental:1140

```
== shaman_elemental:1140 died at 798.5 s; tank paladin_prot:1136; window 783.5-798.5 s
  783 hp 17239/17239 gap  14.5
  784 hp 17239/17239 gap  12.3 moved v 7.3 t 4.7 (gap -2.0) | tank did: drop target
  785 hp 17239/17239 gap  14.0 moved v 4.8 t 6.2 (gap +1.8)
  786 hp 17239/17239 gap  14.9 moved v 0.0 t 1.4 (gap +0.9)
  787 hp 17239/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0)
  788 hp 17239/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0)
  789 hp 17239/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
  790 hp 17239/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
  791 hp 17239/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0)
  792 hp 17239/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0)
  793 hp 17239/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
  794 hp 17239/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0)
  795 hp   774/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#180@3->shaman_elemental:1140, 30961#182@4->shaman_elemental:1140, 30662#181@4->shaman_elemental:1140, 30662#183@4->shaman_elemental:1140 | tank did: drop target
      795.3 hit   3390 30961#180 melee TARGETED
      795.4 hit   3012 30662#181 melee TARGETED
      795.5 hit   6802 30961#182 melee TARGETED
      795.5 hit   3261 30662#183 melee TARGETED
  796 hp   774/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#182@3->shaman_elemental:1140, 30961#180@3->shaman_elemental:1140, 30662#181@4->shaman_elemental:1140, 30662#183@4->shaman_elemental:1140 | tank did: tank assist
  797 hp   869/17239 gap   8.4 moved v 0.0 t 6.5 (gap -6.5) | near: 30961#182@3->shaman_elemental:1140, 30961#180@3->shaman_elemental:1140, 30662#181@4->shaman_elemental:1140, 30662#183@4->shaman_elemental:1140
      797.3 hit      0 30961#180 melee TARGETED
      797.4 hit      0 30662#181 melee TARGETED
      797.5 hit      0 30961#182 melee TARGETED
      797.5 hit   1195 30662#183 melee TARGETED
  798 hp     0/14149 gap   8.1 moved v 0.0 t 0.4 (gap -0.4) | near: 30961#180@3->priest_disc:1137, 30961#182@3->priest_disc:1137, 30662#181@3->mage_fire:1139, 30662#183@3->priest_disc:1137
      798.5 hit   2824 30961#180 Brutal Strike TARGETED
   damage in window: TARGETED 30961 melee 10192 (50%); TARGETED 30662 melee 7468 (36%); TARGETED 30961 Brutal Strike 2824 (14%)
   gap 14.9 yd at 786 s -> 8.1 at death; closed by the victim +0.0 yd, by the tank +6.8 yd
```

### 3. b5/realm6 551 s (9:11) shaman_elemental:1140

```
== shaman_elemental:1140 died at 551.1 s; tank paladin_prot:1136; window 536.1-551.1 s
  536 hp 17239/17239 gap  23.2
  537 hp 17239/17239 gap  23.2 moved v 0.0 t 0.0 (gap -0.0)
  538 hp 17239/17239 gap  23.2 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
  539 hp 17239/17239 gap  22.4 moved v 1.8 t 0.0 (gap -0.7)
  540 hp 17239/17239 gap  20.8 moved v 6.4 t 0.0 (gap -1.7)
  541 hp 17239/17239 gap  21.2 moved v 7.5 t 0.0 (gap +0.4) | tank did: consecration
  542 hp 17239/17239 gap  24.1 moved v 7.6 t 0.0 (gap +2.9)
      542.9 hit   3221 30961#149 melee TARGETED
  543 hp 14018/17239 gap  31.1 moved v 7.4 t 0.0 (gap +6.9) | near: 30961#149@8->shaman_elemental:1140, 30962#147@8->shaman_elemental:1140
      543.6 hit   3360 30962#147 melee TARGETED
  544 hp 11948/17239 gap  38.4 moved v 7.5 t 0.0 (gap +7.3) | near: 30961#149@7->shaman_elemental:1140, 30962#147@7->shaman_elemental:1140
  545 hp 11948/17239 gap  38.5 moved v 0.3 t 0.0 (gap +0.1)
  546 hp 11948/17239 gap  38.5 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#149@7->shaman_elemental:1140 | tank did: judgement of wisdom
      546.2 hit      0 30961#149 melee TARGETED
  547 hp 11948/17239 gap  34.0 moved v 4.5 t 0.0 (gap -4.5) | near: 30961#149@1->shaman_elemental:1140
      547.1 hit   1083 30961#149 Brutal Strike TARGETED
  548 hp 10865/17239 gap  34.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#149@1->shaman_elemental:1140, 30963#148@3->shaman_elemental:1140, 30962#147@4->shaman_elemental:1140
      548.2 hit   2778 30961#149 melee TARGETED
  549 hp 11235/17239 gap  34.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#149@3->shaman_elemental:1140, 30963#148@3->shaman_elemental:1140, 30962#147@4->shaman_elemental:1140
      549.1 hit   2654 30963#148 melee TARGETED
      549.1 hit   3352 30962#147 melee TARGETED
  550 hp  5229/17239 gap  34.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#149@3->shaman_elemental:1140, 30963#148@3->shaman_elemental:1140, 30962#147@4->shaman_elemental:1140
      550.2 hit   3118 30961#149 melee TARGETED
  551 hp  2111/17239 gap  34.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#149@3->shaman_elemental:1140, 30963#148@3->shaman_elemental:1140, 30962#147@4->shaman_elemental:1140
      551.1 hit   2623 30962#147 melee TARGETED
   damage in window: TARGETED 30962 melee 9335 (42%); TARGETED 30961 melee 9117 (41%); TARGETED 30963 melee 2654 (12%); TARGETED 30961 Brutal Strike 1083 (5%)
   gap 38.5 yd at 545 s -> 34.0 at death; closed by the victim +4.5 yd, by the tank +0.0 yd
```

### 4. b5/realm6 767 s (12:47) shaman_elemental:1140

```
== shaman_elemental:1140 died at 767.7 s; tank paladin_prot:1136; window 752.7-767.7 s
  752 hp 11920/17239 gap  23.7 | tank did: dungeon run advance
  753 hp 11920/17239 gap  27.2 moved v 0.0 t 7.0 (gap +3.5)
  754 hp 13237/17239 gap  28.0 moved v 0.0 t 1.3 (gap +0.8) | tank did: flash of light on party
  755 hp 14331/17239 gap  28.0 moved v 0.0 t 0.0 (gap -0.0)
  756 hp 14407/17239 gap  28.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: flash of light on party
  757 hp 15648/17239 gap  28.0 moved v 0.0 t 0.0 (gap -0.0)
  758 hp 16818/17239 gap  28.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: add all loot
  759 hp 16818/17239 gap  28.0 moved v 0.0 t 0.0 (gap -0.0)
  760 hp 17239/17239 gap  28.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: apply stone
  761 hp 17239/17239 gap  28.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: cast blessing
  762 hp 17239/17239 gap  28.0 moved v 0.0 t 0.0 (gap -0.0)
  763 hp 17239/17239 gap  17.6 moved v 7.2 t 5.3 (gap -9.9) | tank did: dungeon run advance
  764 hp 17239/17239 gap  10.7 moved v 1.8 t 7.6 (gap -6.6)
  765 hp  2207/17239 gap   6.7 moved v 0.0 t 4.4 (gap -4.0) | near: 32191#177@4->shaman_elemental:1140, 32191#179@4->shaman_elemental:1140, 30667#178@4->shaman_elemental:1140 | tank did: drop target
      765.6 hit   2987 32191#179 melee TARGETED
      765.6 hit   1537 32191#179 melee TARGETED
      765.7 hit   3159 32191#177 melee TARGETED
      765.7 hit   1633 32191#177 melee TARGETED
      765.8 hit   5716 30667#178 melee TARGETED
  766 hp  3448/17239 gap   6.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30667#178@4->shaman_elemental:1140, 32191#179@4->shaman_elemental:1140, 32191#177@4->shaman_elemental:1140
  767 hp     0/14149 gap   6.7 moved v 0.0 t 0.0 (gap -0.0) | near: 32191#177@2->paladin_prot:1136, 32191#179@2->paladin_prot:1136, 30667#178@4->paladin_prot:1136 | tank did: holy shield
      767.6 hit    846 32191#179 melee TARGETED
      767.7 hit   1919 32191#177 melee TARGETED
      767.7 hit    846 32191#177 melee TARGETED
   damage in window: TARGETED 32191 melee 12927 (69%); TARGETED 30667 melee 5716 (31%)
   gap 28.0 yd at 754 s -> 6.7 at death; closed by the victim +7.5 yd, by the tank +13.1 yd
```

