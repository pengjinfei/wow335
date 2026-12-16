# 死亡表：docs/investigations/an-regress-2026-12-16/b1

8 场，3 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | b1/realm1 | 978 s (16:18) | priest_disc:1072 | boss 800 1xAnub'arak (21 yd) | damage in window: CAST 阿努巴拉克 Pound 32537 (100%)<br>gap 25.1 yd at 964 s -> 18.3 at death; closed by the victim +8.2 yd, by the tank -0.8 yd | replay/b1-realm1.html#t=975 ([截图](replay/b1-realm1-975.png)) | 读条期间治疗补视线走到萨满位置，进入正面 15.56 码，牧师只在 10+体型内躲 | C 读条暂停追治疗目标，统一按锥长躲 |
| 2 | b1/realm3 | 1009 s (16:49) | mage_fire:1074 | boss 800 1xAnub'arak (21 yd) | damage in window: CAST 阿努巴拉克 Pound 41122 (100%)<br>gap 20.5 yd at 997 s -> 18.7 at death; closed by the victim +0.0 yd, by the tank +1.8 yd | replay/b1-realm3.html#t=1006 ([截图](replay/b1-realm3-1006.png)) | 王靠近至 14.4 码，边缘没有径向落点，改读火球 | C 检查锥侧出口 |
| 3 | b1/realm3 | 1009 s (16:49) | shaman_elemental:1075 | boss 800 1xAnub'arak (22 yd) | damage in window: CAST 阿努巴拉克 Pound 21651 (100%); TARGETED 腐尸甲虫 melee 97 (0%)<br>gap 21.0 yd at 997 s -> 19.6 at death; closed by the victim +0.0 yd, by the tank +1.4 yd | replay/b1-realm3.html#t=1006 ([截图](replay/b1-realm3-1006.png)) | 王靠近至 14.8 码，边缘没有径向落点，改读闪电箭 | C 检查锥侧出口 |

## 逐次倒推

### 1. b1/realm1 978 s (16:18) priest_disc:1072

```
== priest_disc:1072 died at 978.6 s; tank paladin_prot:1071; window 963.6-978.6 s
  963 hp 16439/17050 gap  23.9
  964 hp 16439/17050 gap  25.1 moved v 1.2 t 0.0 (gap +1.2)
  965 hp 16439/17050 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
  966 hp 16439/17050 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
  967 hp 16439/17050 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
  968 hp 16439/17050 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
  969 hp 16439/17050 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
  970 hp 16439/17050 gap  25.1 moved v 0.0 t 0.0 (gap -0.0) | near: 腐尸甲虫#699@9->shaman_elemental:1075
  971 hp 16439/17050 gap  25.1 moved v 0.0 t 0.0 (gap -0.0) | near: 腐尸甲虫#701@8->shaman_elemental:1075
  972 hp 16439/17050 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
  973 hp 16439/17050 gap  18.1 moved v 0.9 t 6.9 (gap -7.0)
  974 hp 16439/17050 gap  13.7 moved v 0.9 t 6.5 (gap -4.6) | tank did: reach melee
  975 hp 16439/17050 gap  11.8 moved v 2.7 t 0.0 (gap -1.9)
  976 hp 16439/17050 gap  11.6 moved v 7.5 t 5.6 (gap -0.6)
  977 hp 16439/17050 gap  18.3 moved v 0.0 t 6.8 (gap +6.8)
  978 hp     0/13890 gap  18.3 moved v 0.0 t 0.0 (gap -0.0)
      978.6 hit  32537 阿努巴拉克#104 Pound CAST(on him; meleeing paladin_prot:1071)
   damage in window: CAST 阿努巴拉克 Pound 32537 (100%)
   gap 25.1 yd at 964 s -> 18.3 at death; closed by the victim +8.2 yd, by the tank -0.8 yd
```

### 2. b1/realm3 1009 s (16:49) mage_fire:1074

```
== mage_fire:1074 died at 1009.9 s; tank paladin_prot:1071; window 994.9-1009.9 s
  994 hp 16473/16473 gap  15.2
  995 hp 16473/16473 gap  19.3 moved v 1.9 t 3.3 (gap +4.1)
  996 hp 16473/16473 gap  19.3 moved v 0.0 t 0.0 (gap -0.0)
  997 hp 16473/16473 gap  20.5 moved v 0.0 t 2.8 (gap +1.2)
  998 hp 16473/16473 gap  20.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
  999 hp 16473/16473 gap  20.5 moved v 0.0 t 0.0 (gap -0.0)
 1000 hp 16473/16473 gap  20.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1001 hp 16473/16473 gap  20.5 moved v 0.0 t 0.0 (gap -0.0)
 1002 hp 16473/16473 gap  16.4 moved v 0.0 t 6.2 (gap -4.2) | near: 腐尸甲虫#720@5->shaman_elemental:1075, 腐尸甲虫#722@7->shaman_elemental:1075, 腐尸甲虫#721@8->shaman_elemental:1075 | tank did: reach melee
 1003 hp 16473/16473 gap  11.7 moved v 0.0 t 5.0 (gap -4.7) | near: 腐尸甲虫#720@5->shaman_elemental:1075, 腐尸甲虫#722@9->paladin_prot:1071, 腐尸甲虫#721@9->paladin_prot:1071 | tank did: tank assist
 1004 hp 16473/16473 gap   8.8 moved v 0.0 t 3.4 (gap -2.9) | near: 腐尸甲虫#724@3->priest_disc:1072, 腐尸甲虫#722@9->priest_disc:1072, 腐尸甲虫#721@10->paladin_prot:1071 | tank did: drop target
 1005 hp 16473/16473 gap   8.9 moved v 0.0 t 7.9 (gap +0.1) | near: 腐尸甲虫#721@8->paladin_prot:1071, 腐尸甲虫#722@9->rogue_assassination:1073 | tank did: reach melee
 1006 hp 16473/16473 gap   9.6 moved v 0.0 t 0.8 (gap +0.7) | near: 腐尸甲虫#721@9->paladin_prot:1071 | tank did: tank assist
 1007 hp 16473/16473 gap  10.8 moved v 0.0 t 1.4 (gap +1.2) | tank did: holy shield
 1008 hp 16473/16473 gap  18.5 moved v 0.0 t 8.0 (gap +7.7)
 1009 hp 16473/16473 gap  18.7 moved v 0.0 t 0.3 (gap +0.3)
      1009.9 hit  41122 阿努巴拉克#104 Pound CAST(on him; meleeing paladin_prot:1071)
   damage in window: CAST 阿努巴拉克 Pound 41122 (100%)
   gap 20.5 yd at 997 s -> 18.7 at death; closed by the victim +0.0 yd, by the tank +1.8 yd
```

### 3. b1/realm3 1009 s (16:49) shaman_elemental:1075

```
== shaman_elemental:1075 died at 1009.9 s; tank paladin_prot:1071; window 994.9-1009.9 s
  994 hp 15496/17239 gap  15.9
  995 hp 15496/17239 gap  20.1 moved v 2.7 t 3.3 (gap +4.1)
  996 hp 15496/17239 gap  20.1 moved v 0.0 t 0.0 (gap -0.0)
  997 hp 15496/17239 gap  21.0 moved v 0.0 t 2.8 (gap +0.9)
  998 hp 15496/17239 gap  21.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
  999 hp 15496/17239 gap  21.0 moved v 0.0 t 0.0 (gap -0.0)
 1000 hp 15496/17239 gap  21.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1001 hp 15496/17239 gap  21.0 moved v 0.0 t 0.0 (gap -0.0)
 1002 hp 17239/17239 gap  16.1 moved v 0.0 t 6.2 (gap -4.8) | near: 腐尸甲虫#720@3->shaman_elemental:1075, 腐尸甲虫#722@6->shaman_elemental:1075, 腐尸甲虫#721@7->shaman_elemental:1075 | tank did: reach melee
      1002.1 hit     97 腐尸甲虫#720 melee TARGETED
      1002.6 hit      0 腐尸甲虫#722 melee TARGETED
      1002.7 hit      0 腐尸甲虫#721 melee TARGETED
 1003 hp 17239/17239 gap  11.2 moved v 0.0 t 5.0 (gap -5.0) | near: 腐尸甲虫#720@3->shaman_elemental:1075, 腐尸甲虫#722@8->paladin_prot:1071, 腐尸甲虫#721@8->paladin_prot:1071 | tank did: tank assist
      1003.1 hit      0 腐尸甲虫#720 melee TARGETED
 1004 hp 17239/17239 gap   7.9 moved v 0.0 t 3.4 (gap -3.3) | near: 腐尸甲虫#724@4->priest_disc:1072, 腐尸甲虫#721@9->paladin_prot:1071 | tank did: drop target
      1004.0 hit      0 腐尸甲虫#724 melee TARGETED
      1004.1 hit      0 腐尸甲虫#720 melee TARGETED
 1005 hp 17239/17239 gap  10.5 moved v 0.0 t 7.9 (gap +2.6) | near: 腐尸甲虫#721@9->paladin_prot:1071 | tank did: reach melee
 1006 hp 17239/17239 gap  11.3 moved v 0.0 t 0.8 (gap +0.8) | tank did: tank assist
 1007 hp 17239/17239 gap  12.2 moved v 0.0 t 1.4 (gap +1.0) | tank did: holy shield
 1008 hp 17239/17239 gap  19.3 moved v 0.0 t 8.0 (gap +7.1)
 1009 hp 17239/17239 gap  19.6 moved v 0.0 t 0.3 (gap +0.3)
      1009.9 hit  21651 阿努巴拉克#104 Pound CAST(on him; meleeing paladin_prot:1071)
   damage in window: CAST 阿努巴拉克 Pound 21651 (100%); TARGETED 腐尸甲虫 melee 97 (0%)
   gap 21.0 yd at 997 s -> 19.6 at death; closed by the victim +0.0 yd, by the tank +1.4 yd
```

