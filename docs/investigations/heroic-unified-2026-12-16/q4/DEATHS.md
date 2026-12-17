# 死亡表：/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/q4

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | q4/realm2 | 1002 s (16:42) | priest_disc:1052 | pack 881 1xDragonflayer Overseer (18 yd) | damage in window: TARGETED 掠龙战略家 melee 7013 (41%); SPLASH 掠龙符文法师 Bolthorn's Rune of Flame 5339 (31%); TARGETED 掠龙铁盔战士 melee 4721 (28%)<br>gap 33.6 yd at 987 s -> 17.2 at death; closed by the victim +76.6 yd, by the tank -46.8 yd | replay/q4-realm2.html#t=999 ([截图](replay/q4-realm2-999.png)) | 乌特加德城堡 pack 881（符文法师、战略家、铁盔战士）。坦克在路线前进中开到这组怪后转身往回跑（8 码/秒），牧师还在朝坦克原来的位置跑，三秒内两人间距从 8 码拉到 28 码，牧师迎面撞上追坦克的三只怪：1001.8 秒同一下挨了战略家两下和铁盔战士一下共 11734，加两次烈焰符文，从满血死亡。怪的目标一直是坦克。回放 999 秒截图已看：坦克在西南回撤，盗贼、牧师、萨满、法师排成一条线站在怪和坦克之间。真人：坦克去拉时其他人留在集合点，坦克把怪带回来。 | 不在本批改。和达克萨隆 p2 那次是同一个机制：队员跟着领队走到出手点，坦克带怪回撤时队员在怪的路线上（共性分析里已记）。两晚三次死亡（矿坑、达克萨隆、乌特加德城堡），列为下一轮第一项。和本轮的关系：没有证据有关。 |

## 逐次倒推

### 1. q4/realm2 1002 s (16:42) priest_disc:1052

```
== priest_disc:1052 died at 1003.0 s; tank paladin_prot:1051; window 988.0-1003.0 s
  987 hp 17050/17050 gap  33.6
  988 hp 17050/17050 gap  28.3 moved v 7.2 t 1.7 (gap -5.3) | tank did: dungeon run advance
  989 hp 17050/17050 gap  28.2 moved v 7.0 t 7.0 (gap -0.1)
  990 hp 17050/17050 gap  28.0 moved v 6.9 t 6.8 (gap -0.3) | tank did: apply stone
  991 hp 17050/17050 gap  29.0 moved v 6.9 t 8.1 (gap +1.1) | tank did: apply stone
  992 hp 17050/17050 gap  30.2 moved v 6.9 t 8.1 (gap +1.2)
  993 hp 17050/17050 gap  31.2 moved v 7.0 t 8.1 (gap +1.0)
  994 hp 17050/17050 gap  33.0 moved v 5.9 t 8.1 (gap +1.4) | tank did: dungeon run advance
  995 hp 17050/17050 gap  32.6 moved v 7.6 t 8.0 (gap -0.5)
  996 hp 17050/17050 gap  22.6 moved v 7.5 t 2.6 (gap -9.9)
  997 hp 17050/17050 gap   8.0 moved v 7.6 t 8.0 (gap -14.6)
  998 hp 17050/17050 gap   7.8 moved v 7.6 t 8.1 (gap -13.4)
  999 hp 17050/17050 gap  23.3 moved v 7.4 t 8.1 (gap +15.4) | near: 掠龙符文法师#147@8->paladin_prot:1051
 1000 hp 17050/17050 gap  28.5 moved v 3.2 t 2.2 (gap +5.2) | near: 掠龙符文法师#147@4->paladin_prot:1051, 掠龙铁盔战士#155@8->paladin_prot:1051, 掠龙战略家#140@8->paladin_prot:1051
      1001.0 hit   3264 掠龙符文法师#147 Bolthorn's Rune of Flame SPLASH(on paladin_prot:1051)
 1001 hp 13786/17050 gap  21.2 moved v 7.4 t 0.0 (gap -7.2) | near: 掠龙符文法师#147@4->paladin_prot:1051, 掠龙铁盔战士#155@6->paladin_prot:1051, 掠龙战略家#140@7->paladin_prot:1051
      1001.8 hit   4472 掠龙战略家#140 melee TARGETED
      1001.8 hit   4721 掠龙铁盔战士#155 melee TARGETED
      1001.8 hit   2541 掠龙战略家#140 melee TARGETED
 1002 hp  2052/17050 gap  17.2 moved v 3.5 t 0.6 (gap -4.0) | near: 掠龙符文法师#147@2->paladin_prot:1051, 掠龙铁盔战士#155@2->paladin_prot:1051, 掠龙战略家#140@3->paladin_prot:1051
      1003.0 hit   2075 掠龙符文法师#147 Bolthorn's Rune of Flame SPLASH(on paladin_prot:1051)
   damage in window: TARGETED 掠龙战略家 melee 7013 (41%); SPLASH 掠龙符文法师 Bolthorn's Rune of Flame 5339 (31%); TARGETED 掠龙铁盔战士 melee 4721 (28%)
   gap 33.6 yd at 987 s -> 17.2 at death; closed by the victim +76.6 yd, by the tank -46.8 yd
```

