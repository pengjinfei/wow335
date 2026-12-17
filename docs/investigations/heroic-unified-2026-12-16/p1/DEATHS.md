# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/p1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | p1/realm4 | 106 s (1:46) | mage_fire:1094 | pack 199 1xDeep Crawler (12 yd) | damage in window: SPLASH 深渊爬行者 Glutinous Poison 25607 (100%)<br>gap 37.2 yd at 91 s -> 31.5 at death; closed by the victim +5.7 yd, by the tank +0.0 yd | replay/p1-realm4.html#t=103 ([截图](replay/p1-realm4-103.png)) | 安卡赫特开场的深渊爬行者。五只爬行者同时在战斗（路线上 pack 199 是单只一组），坦克和盗贼在西侧打，法师、萨满、牧师在 31 码外。五只各自对法师放粘性毒药，102.9–106.9 秒四秒内五下各 3496，加之前的两下共 25607，法师从满血死亡。她这段在读暴风雪。回放 103 秒截图已看：坦克目标是爬行者并在读条“粘性毒药”的怪中间，法师满血、身上有粘性毒药减益，正在读暴风雪。真人：单只一组的小怪一只一只拉；被五只远程点名时停手、让治疗抬血或驱毒。 | 不在本批改。没查清两件事：为什么五只爬行者一起进了战斗（是连带、巡逻汇合还是拉怪方式变了），以及粘性毒药选目标的规则（是否按仇恨、是否可驱散）。因此**不能排除与本轮改动有关**：领队停步更远、等控制时站住，可能改变了这一段的拉怪方式。证据: 事件流 102.9–106.9 五条伤害来自五个不同的爬行者（#10–#14），队伍此前 `team_stage` 一直是战斗中。记入待查。 |

## 逐次倒推

### 1. p1/realm4 106 s (1:46) mage_fire:1094

```
== mage_fire:1094 died at 106.9 s; tank paladin_prot:1091; window 91.9-106.9 s
   91 hp 16473/16473 gap  37.2
   92 hp 16473/16473 gap  33.5 moved v 3.7 t 0.0 (gap -3.7)
   93 hp 16473/16473 gap  32.5 moved v 1.0 t 0.0 (gap -1.0)
   94 hp 16473/16473 gap  31.5 moved v 1.0 t 0.0 (gap -1.0)
   95 hp 16473/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: consecration
      95.3 hit   3496 深渊爬行者#12 Glutinous Poison SPLASH(on paladin_prot:1091)
   96 hp 12977/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
      96.1 hit   3496 深渊爬行者#11 Glutinous Poison SPLASH(on paladin_prot:1091)
      96.5 hit      0 深渊爬行者#14 Glutinous Poison SPLASH(on paladin_prot:1091)
      96.6 hit   1135 深渊爬行者#10 Glutinous Poison SPLASH(on paladin_prot:1091)
   97 hp  9636/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0)
   98 hp  9636/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0)
   99 hp 14442/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
  100 hp 14442/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: cleanse poison on party
  101 hp 14442/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0)
  102 hp 16473/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0)
      102.9 hit   3496 深渊爬行者#13 Glutinous Poison SPLASH(on paladin_prot:1091)
  103 hp 12977/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0)
  104 hp 12977/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0)
  105 hp 12977/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: consecration
      105.9 hit   3496 深渊爬行者#12 Glutinous Poison SPLASH(on paladin_prot:1091)
  106 hp  9481/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
      106.4 hit   3496 深渊爬行者#10 Glutinous Poison SPLASH(on paladin_prot:1091)
      106.7 hit   3496 深渊爬行者#14 Glutinous Poison SPLASH(on 0)
      106.9 hit   3496 深渊爬行者#11 Glutinous Poison SPLASH(on paladin_prot:1091)
   damage in window: SPLASH 深渊爬行者 Glutinous Poison 25607 (100%)
   gap 37.2 yd at 91 s -> 31.5 at death; closed by the victim +5.7 yd, by the tank +0.0 yd
```

