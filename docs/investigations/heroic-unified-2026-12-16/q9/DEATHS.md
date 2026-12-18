# 死亡表：/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/q9

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | q9/realm2 | 844 s (14:04) | mage_fire:1074 | boss 777 1xGortok Palehoof (11 yd) | damage in window: SPLASH 戈托克·苍蹄 Arcing Smash 6994 (54%); SPLASH 戈托克·苍蹄 Withering Roar 5892 (46%)<br>gap 3.0 yd at 829 s -> 3.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/q9-realm2.html#t=841 ([截图](replay/q9-realm2-841.png)) | 戈托克·苍蹄。法师、萨满、盗贼都贴在坦克身上（法师离坦克 3 码，15 秒没动），站在首领正面；弧形重击（48260，正面顺劈）和枯萎咆哮（59267，全队）一起打，法师 9 秒停在 58% 血没被加，第二次咆哮加顺劈 0.25 秒内 8404 致死。回放 841 秒截图已看：四个人叠在平台北侧一个点上，首领贴着他们，牧师在南边 15 码。真人：远程站在首领侧后方的远处，只有坦克在正面。 | 不在本批改，和本轮无关：非坦克挨弧形重击每场 6.6–7.4 次，各版本相同（fix5 11 场 73 次，fix7 22 场 149 次，本批 22 场 163 次，其中法师和萨满占一半以上）。属于共性分析里“顺劈和正面技能打到站在坦克身边的远程”，记入之巅副本层清单：戈托克战远程不站首领正面。 |

## 逐次倒推

### 1. q9/realm2 844 s (14:04) mage_fire:1074

```
== mage_fire:1074 died at 844.2 s; tank paladin_prot:1071; window 829.2-844.2 s
  829 hp 14473/15473 gap   3.0
      829.9 hit   1536 戈托克·苍蹄#51 Arcing Smash SPLASH(on paladin_prot:1071)
  830 hp 12937/15473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  831 hp 12937/15473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  832 hp 12937/15473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  833 hp 12937/15473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  834 hp 12937/15473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
      834.6 hit   2946 戈托克·苍蹄#51 Withering Roar SPLASH(on paladin_prot:1071)
  835 hp  8991/14473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  836 hp  8991/14473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  837 hp  8991/14473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  838 hp  8991/14473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  839 hp  8991/14473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  840 hp  8991/14473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  841 hp  8991/14473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
  842 hp  8991/14473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: shield of righteousness
  843 hp  8991/14473 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
      844.0 hit   2946 戈托克·苍蹄#51 Withering Roar SPLASH(on paladin_prot:1071)
  844 hp     0/13453 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
      844.2 hit   5458 戈托克·苍蹄#51 Arcing Smash SPLASH(on paladin_prot:1071)
   damage in window: SPLASH 戈托克·苍蹄 Arcing Smash 6994 (54%); SPLASH 戈托克·苍蹄 Withering Roar 5892 (46%)
   gap 3.0 yd at 829 s -> 3.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

