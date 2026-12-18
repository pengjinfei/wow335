# 死亡表：/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/q10

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | q10/realm7 | 1023 s (17:03) | shaman_elemental:1075 | boss 777 1xGortok Palehoof (29 yd) | damage in window: DOT 戈托克·苍蹄 Impale 10565 (74%); SPLASH 戈托克·苍蹄 Withering Roar 3766 (26%)<br>gap 20.6 yd at 1008 s -> 20.6 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/q10-realm7.html#t=1020 ([截图](replay/q10-realm7-1020.png)) | 戈托克·苍蹄。**本轮新加的规则 E 造成的。**979–984 秒萨满被“远程走出戈托克范围”从 (320,-453) 推到 (313,-481)，离首领 24 码，站进了平台东侧的门洞（回放 1020 秒截图已看：萨满在门洞里，牧师和法师在平台南端）。离线视线：从牧师的位置、从坦克的位置到它都被建筑挡住。此后 39 秒牧师给盗贼、坦克、法师都加过血，一次没加过萨满；萨满先被咆哮和穿刺打到 75%，再吃一轮穿刺（每 3 秒 2910）死亡。规则把退开距离算成“10 码 + 首领体型 9 码 + 自身体型”，共 20.5 码，再加 2 码余量；而核心里怪物的范围技能只按 10 码中心距算（Spell.cpp WorldObjectSpellAreaTargetCheck，体型只对玩家施放的技能加）。真人：远程站在平台上离首领十几码、治疗看得见的地方。 | PLAN 第 E 项修正（playerbots 4ad7df12，批次 p8 q11 x11）：退开距离改为 10 码 + 自身体型 + 1 码（12.5 码，落点 14.5 码）；落点必须看得见首领，否则换方向；牧师在同一条规则下来回 22–32 次的三场（q10/realm7、x10/realm1、x10/realm3）同因。穿刺本身是随机点名，躲不掉，证据: boss_palehoof.cpp:299 SelectTarget(Random)。 |

## 逐次倒推

### 1. q10/realm7 1023 s (17:03) shaman_elemental:1075

```
== shaman_elemental:1075 died at 1023.1 s; tank paladin_prot:1071; window 1008.1-1023.1 s
 1008 hp 11356/15239 gap  20.6
 1009 hp 11356/15239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
 1010 hp 11621/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
      1010.3 hit   1883 戈托克·苍蹄#51 Withering Roar SPLASH(on paladin_prot:1071)
 1011 hp 11621/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
 1012 hp 11621/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0) | tank did: judgement of wisdom
 1013 hp 11621/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
 1014 hp  9786/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
      1014.1 hit   1835 戈托克·苍蹄#51 Impale DOT
 1015 hp  9786/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
 1016 hp  9786/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
 1017 hp  6876/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
      1017.1 hit   2910 戈托克·苍蹄#51 Impale DOT
 1018 hp  6876/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
 1019 hp  6876/14239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
 1020 hp  1083/13239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0) | tank did: hammer of the righteous
      1020.1 hit   2910 戈托克·苍蹄#51 Impale DOT
      1020.2 hit   1883 戈托克·苍蹄#51 Withering Roar SPLASH(on paladin_prot:1071)
 1021 hp  2177/13239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
 1022 hp  2177/13239 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
 1023 hp     0/14149 gap  20.6 moved v 0.0 t 0.0 (gap -0.0)
      1023.1 hit   2910 戈托克·苍蹄#51 Impale DOT
   damage in window: DOT 戈托克·苍蹄 Impale 10565 (74%); SPLASH 戈托克·苍蹄 Withering Roar 3766 (26%)
   gap 20.6 yd at 1008 s -> 20.6 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

