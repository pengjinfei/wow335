# 死亡表：docs/investigations/regress-hos-2026-12-15/r2

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r2/realm3 | 876 s (14:36) | mage_fire:1074 | boss 800 1xAnub'arak (31 yd) | damage in window: CAST 阿努巴拉克 Pound 38790 (100%); TARGETED 腐尸甲虫 melee 150 (0%)<br>gap 30.5 yd at 863 s -> 5.5 at death; closed by the victim +21.5 yd, by the tank +6.1 yd | - | 法师 866.8 后停止施法，873–876 以 7 码/秒直线走进阿努巴拉克正面；倒推：871.85 目标甲虫被坦克打死→丢目标→dps assist 连续失败、attackers 为空→HasFight=false 切非战斗引擎→follow 跟坦克走进正面；躲践踏 USELESS（FindThreatTarget 在法师的仇恨表里找不到 boss）。静态视线已测 6 组全 true（realm2 两遍法），attackers 为何为空未查清，需加诊断，吃践踏 38.8k；无任何控制光环，人人为己门不涉及 | 不修（本次回归）：与 HoS 改动无关——共享层只改人人为己类解控（窗口内无控制、无该法术施放），AN 专用的蛛网乘数只作用于克里克希尔；践踏走位是 AN 已知遗留（an-rim-fall-and-pound） |
| 2 | r2/realm3 | 876 s (14:36) | shaman_elemental:1075 | boss 800 1xAnub'arak (24 yd) | damage in window: CAST 阿努巴拉克 Pound 22413 (97%); TARGETED 腐尸甲虫 melee 577 (3%)<br>gap 23.5 yd at 863 s -> 13.1 at death; closed by the victim +8.4 yd, by the tank +2.8 yd | - | 萨满同一时刻向 boss 方向移动 8.4 码进入践踏范围，吃 22.4k；无控制光环 | 不修（本次回归）：同 #1，与改动无关，归 AN 践踏遗留 |

## 逐次倒推

### 1. r2/realm3 876 s (14:36) mage_fire:1074

```
== mage_fire:1074 died at 876.3 s; tank paladin_prot:1071; window 861.3-876.3 s
  861 hp 16473/16473 gap  19.9
  862 hp 16473/16473 gap  27.6 moved v 0.0 t 8.0 (gap +7.8)
  863 hp 16473/16473 gap  30.5 moved v 0.0 t 2.9 (gap +2.9)
  864 hp 16473/16473 gap  30.5 moved v 0.0 t 0.0 (gap -0.0)
  865 hp 16473/16473 gap  30.5 moved v 0.0 t 0.0 (gap -0.0)
  866 hp 16473/16473 gap  30.5 moved v 0.0 t 0.0 (gap -0.0)
  867 hp 16473/16473 gap  30.5 moved v 0.0 t 0.0 (gap -0.0)
  868 hp 16473/16473 gap  27.4 moved v 0.0 t 3.3 (gap -3.1) | near: 腐尸甲虫#674@6->mage_fire:1074, 腐尸甲虫#675@7->paladin_prot:1071
      868.4 hit    150 腐尸甲虫#674 melee TARGETED
  869 hp 16323/16473 gap  24.3 moved v 0.0 t 3.3 (gap -3.1)
  870 hp 16323/16473 gap  21.6 moved v 0.0 t 4.0 (gap -2.8) | near: 腐尸甲虫#680@10->shaman_elemental:1075, 腐尸甲虫#678@10->shaman_elemental:1075, 腐尸甲虫#679@10->shaman_elemental:1075 | tank did: drop target
  871 hp 16323/16473 gap  23.1 moved v 0.0 t 1.7 (gap +1.6) | tank did: set facing
  872 hp 16323/16473 gap  23.1 moved v 0.0 t 0.0 (gap -0.0)
  873 hp 16323/16473 gap  21.8 moved v 4.6 t 3.4 (gap -1.3)
  874 hp 16323/16473 gap  14.5 moved v 7.3 t 0.0 (gap -7.3)
  875 hp 16323/16473 gap   8.0 moved v 7.4 t 0.0 (gap -6.5) | tank did: hammer of the righteous
  876 hp     0/13453 gap   5.5 moved v 6.9 t 2.6 (gap -5.2) | near: 阿努巴拉克#104@10->paladin_prot:1071
      876.3 hit  38790 阿努巴拉克#104 Pound CAST(on him; meleeing paladin_prot:1071)
   damage in window: CAST 阿努巴拉克 Pound 38790 (100%); TARGETED 腐尸甲虫 melee 150 (0%)
   gap 30.5 yd at 863 s -> 5.5 at death; closed by the victim +21.5 yd, by the tank +6.1 yd
```

### 2. r2/realm3 876 s (14:36) shaman_elemental:1075

```
== shaman_elemental:1075 died at 876.3 s; tank paladin_prot:1071; window 861.3-876.3 s
  861 hp 17239/17239 gap  12.7
  862 hp 17239/17239 gap  20.6 moved v 0.0 t 8.0 (gap +7.9)
  863 hp 17239/17239 gap  23.5 moved v 0.0 t 2.9 (gap +2.9)
  864 hp 17239/17239 gap  23.5 moved v 0.0 t 0.0 (gap -0.0)
  865 hp 17239/17239 gap  23.5 moved v 0.0 t 0.0 (gap -0.0)
  866 hp 17239/17239 gap  23.5 moved v 0.0 t 0.0 (gap -0.0)
  867 hp 17239/17239 gap  23.5 moved v 0.0 t 0.0 (gap -0.0)
      867.8 hit     87 腐尸甲虫#675 melee TARGETED
  868 hp 17152/17239 gap  20.3 moved v 0.0 t 3.3 (gap -3.2) | near: 腐尸甲虫#675@0->paladin_prot:1071, 腐尸甲虫#674@1->mage_fire:1074
  869 hp 17061/17239 gap  17.2 moved v 0.0 t 3.3 (gap -3.1) | near: 腐尸甲虫#676@3->shaman_elemental:1075, 腐尸甲虫#674@6->paladin_prot:1071
      869.2 hit     91 腐尸甲虫#676 melee TARGETED
  870 hp 16662/17239 gap  14.3 moved v 0.0 t 4.0 (gap -2.9) | near: 腐尸甲虫#678@3->shaman_elemental:1075, 腐尸甲虫#680@3->shaman_elemental:1075, 腐尸甲虫#679@3->shaman_elemental:1075, 腐尸甲虫#677@4->shaman_elemental:1075, 腐尸甲虫#676@10->paladin_prot:1071 | tank did: drop target
      870.1 hit    104 腐尸甲虫#678 melee TARGETED
      870.1 hit     92 腐尸甲虫#680 melee TARGETED
      870.1 hit     92 腐尸甲虫#679 melee TARGETED
      870.3 hit    111 腐尸甲虫#677 melee TARGETED
  871 hp 16662/17239 gap  15.9 moved v 0.0 t 1.7 (gap +1.6) | tank did: set facing
  872 hp 16662/17239 gap  15.9 moved v 0.0 t 0.0 (gap -0.0)
  873 hp 16662/17239 gap  12.9 moved v 6.5 t 3.4 (gap -3.1)
  874 hp 16662/17239 gap   6.9 moved v 7.5 t 0.0 (gap -6.0)
  875 hp 16662/17239 gap   5.6 moved v 7.5 t 0.0 (gap -1.3) | tank did: hammer of the righteous
  876 hp     0/14149 gap  13.1 moved v 6.9 t 2.6 (gap +6.7)
      876.3 hit  22413 阿努巴拉克#104 Pound CAST(on him; meleeing paladin_prot:1071)
   damage in window: CAST 阿努巴拉克 Pound 22413 (97%); TARGETED 腐尸甲虫 melee 577 (3%)
   gap 23.5 yd at 863 s -> 13.1 at death; closed by the victim +8.4 yd, by the tank +2.8 yd
```

