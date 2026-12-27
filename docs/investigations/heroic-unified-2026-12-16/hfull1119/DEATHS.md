# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/hfull1119

2 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | hfull1119/realm1 | 763 s (12:43) | mage_fire:1154 | gossip 57 herald: the Grand Champions (15 yd) | damage in window: SPLASH 黑骑士 Death's Bite 18917 (100%)<br>gap 10.8 yd at 756 s -> 10.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/hfull1119-realm1.html#t=760 ([截图](replay/hfull1119-realm1-760.png)) | 死亡撕咬每 3.5 秒打全队并叠层，这一口时 5 层。760.2 秒后法师剩 62%，牧师自己 56%，先奶了自己。763.3 秒标记挂到法师身上，0.6 秒后的一口 11344。冰箱动作已有，但标记到伤害只有 0.6 秒，法师又在读火球。 | 不改，记账（H5-116）。证据: 本场事件 67882 剩余时间倒推挂上时刻 763.3 秒，67875 命中 763.86 秒；法师虚弱灵魂还在，不能再上盾。近 32 场黑骑士第三阶段只死这一次。 |

## 逐次倒推

### 1. hfull1119/realm1 763 s (12:43) mage_fire:1154

```
== mage_fire:1154 died at 763.9 s; tank paladin_prot:1151; window 748.9-763.9 s
  748 hp 16473/16473 gap   8.4 | near: 黑骑士#153@9->paladin_prot:1151
  749 hp 16473/16473 gap   8.4 moved v 0.0 t 0.0 (gap -0.0) | near: 黑骑士#153@9->paladin_prot:1151
  750 hp 13302/16473 gap   8.4 moved v 0.0 t 0.0 (gap -0.0) | near: 黑骑士#153@9->paladin_prot:1151
      750.3 hit   3171 黑骑士#153 Death's Bite SPLASH(on paladin_prot:1151)
  751 hp 13302/16473 gap   8.4 moved v 0.0 t 0.0 (gap -0.0) | near: 黑骑士#153@9->paladin_prot:1151 | tank did: hammer of the righteous
  752 hp 13302/16473 gap   8.4 moved v 0.0 t 0.0 (gap -0.0) | near: 黑骑士#153@9->paladin_prot:1151
      752.7 hit      0 黑骑士#153 Death's Bite SPLASH(on paladin_prot:1151)
  753 hp 14592/16473 gap   8.4 moved v 0.0 t 0.0 (gap -0.0)
  754 hp 14592/16473 gap   9.8 moved v 0.0 t 1.7 (gap +1.4)
  755 hp 14592/16473 gap   9.8 moved v 0.0 t 0.0 (gap -0.0)
  756 hp 13785/16473 gap  10.8 moved v 0.0 t 1.7 (gap +0.9) | tank did: consecration
      756.4 hit    807 黑骑士#153 Death's Bite SPLASH(on paladin_prot:1151)
  757 hp 13785/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0)
  758 hp 13785/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0)
  759 hp 13785/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: hammer of the righteous
  760 hp 10190/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0)
      760.2 hit   3595 黑骑士#153 Death's Bite SPLASH(on paladin_prot:1151)
  761 hp 10190/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0)
  762 hp 10190/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0)
  763 hp 10190/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0)
      763.9 hit  11344 黑骑士#153 Death's Bite SPLASH(on paladin_prot:1151)
   damage in window: SPLASH 黑骑士 Death's Bite 18917 (100%)
   gap 10.8 yd at 756 s -> 10.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

