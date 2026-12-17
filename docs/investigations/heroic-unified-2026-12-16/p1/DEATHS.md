# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/p1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | p1/realm4 | 106 s (1:46) | mage_fire:1094 | pack 199 1xDeep Crawler (12 yd) | damage in window: SPLASH 深渊爬行者 Glutinous Poison 25607 (100%)<br>gap 37.2 yd at 91 s -> 31.5 at death; closed by the victim +5.7 yd, by the tank +0.0 yd | replay/p1-realm4.html#t=103 ([截图](replay/p1-realm4-103.png)) | 安卡赫特开场的五只深渊爬行者（同一组，对照的四场也都是五只一起进战斗）。粘性毒药不是点名：Spell.dbc 59108 以施法者为中心、45 码内所有敌人各 3496，脚本每只 9–12 秒放一次。这场法师在开战后 10–12 秒吃到 4 下、18–22 秒吃到 5 下，从满血死亡；对照场同一段只吃到 1–7 下。这场爬行者战斗持续 45 秒（fix4 的另两场 22 秒，fix4 之前两场 29 秒），萨满开战 14 秒后才有伤害（对照 5 秒）。开战前领队给盗贼派了 48.6 码外的闷棍，盗贼还在走位时怪已经扑上坦克，坦克在怪堆里打。回放 103 秒截图已看：三个远程在 31 码外站在一起，法师满血、读暴风雪。真人：先控两三只再开，集火尽快减少施法的只数，牧师群刷。 | 部分在第三轮（fix5 第 3 项：盗贼离目标超过 45 码或看不见时不派闷棍，这场正是 48.6 码）。没查清的：同样五只怪，法师吃到的毒药次数为什么在 1 到 9 之间差这么多；萨满为什么晚 9 秒出手。站位不是偏离。证据: Spell.dbc 59108 targetA=22 targetB=15 半径索引 11=45 码；smart_scripts 30279 事件 0 每 9–12 秒。 |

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

