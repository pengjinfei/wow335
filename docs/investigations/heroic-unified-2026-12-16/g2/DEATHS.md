# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/g2

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | g2/realm6 | 568 s (9:28) | priest_disc:1067 | pack 598 1xMage Hunter Ascendant, 1xMage Hunter Initiate, 1xSteward (27 yd) | damage in window: TARGETED 管家 melee 6643 (38%); TARGETED 法师猎手军官 melee 4358 (25%); TARGETED 管家 Spellbreaker 3659 (21%); SPLASH 法师猎手军官 Frostbolt 2807 (16%)<br>gap 10.9 yd at 553 s -> 8.3 at death; closed by the victim +7.3 yd, by the tank -4.8 yd | replay/g2-realm6.html#t=565 ([截图](replay/g2-realm6-565.png)) | pack 598（管家加两只法师猎手）。队伍走近、领队在打控制标记时，三只怪的第一目标都是牧师（`creature_engage` 554.8、556.9 两次 victim 都是她）。坦克 557.1 清算之手、558.1 正义防御把怪接走，随后 559.2 中了 47779（4 秒）；8 秒后嘲讽效果过去，566 秒管家和军官同时回到牧师身上，2 秒 14.7k，568.7 死亡。牧师这段在用魔杖打新兵。回放 565 秒截图已看：五人挤在平台边上一个点，三只怪贴在人堆里，全队身上都有寒冰箭减速。真人：坦克先上、其余人站在怪够不着的地方；怪第一下落在治疗身上时坦克要一直压住仇恨。 | 不在本批改。属于“怪的第一目标是非坦克”，没有经过拉怪（这组走的是控制链接近，没有 `pull item`）。证据: 事件流三条接战的 victim 都是牧师；坦克两个嘲讽都用了，仇恨没建立起来。主分支 12-17 19:24 的魔枢提交把这一组改成了 `cc=0`（不再走控制链接近），本场用的是改之前的路线。 |

## 逐次倒推

### 1. g2/realm6 568 s (9:28) priest_disc:1067

```
== priest_disc:1067 died at 568.7 s; tank paladin_prot:1066; window 553.7-568.7 s
  553 hp 17050/17050 gap  10.9 | tank did: trash cc mark
  554 hp 17050/17050 gap   3.5 moved v 7.4 t 0.0 (gap -7.4) | tank did: dungeon run advance
  555 hp 17050/17050 gap   0.6 moved v 3.9 t 0.0 (gap -2.9) | tank did: trash cc mark
  556 hp 17050/17050 gap   0.6 moved v 0.0 t 0.0 (gap -0.0) | near: 管家#254@9->priest_disc:1067 | tank did: tank assist
      556.7 hit      0 管家#254 melee TARGETED
  557 hp 17050/17050 gap   0.6 moved v 0.0 t 0.0 (gap -0.0) | near: 管家#254@3->paladin_prot:1066 | tank did: tank assist
  558 hp 17050/17050 gap   3.6 moved v 0.0 t 3.6 (gap +3.0) | near: 管家#254@3->paladin_prot:1066 | tank did: tank face
  559 hp 17050/17050 gap   5.4 moved v 0.0 t 1.9 (gap +1.8) | near: 管家#254@3->paladin_prot:1066, 法师猎手军官#245@5->paladin_prot:1066
  560 hp 17050/17050 gap   5.4 moved v 0.0 t 0.0 (gap -0.0) | near: 管家#254@3->paladin_prot:1066, 法师猎手军官#245@5->paladin_prot:1066, 法师猎手新兵#250@8->paladin_prot:1066
  561 hp 17050/17050 gap   5.4 moved v 0.0 t 0.0 (gap -0.0) | near: 管家#254@3->paladin_prot:1066, 法师猎手军官#245@5->paladin_prot:1066, 法师猎手新兵#250@8->paladin_prot:1066
  562 hp 17050/17050 gap   5.4 moved v 0.0 t 0.0 (gap -0.0) | near: 管家#254@3->paladin_prot:1066, 法师猎手军官#245@5->paladin_prot:1066, 法师猎手新兵#250@8->paladin_prot:1066
  563 hp 17050/17050 gap   5.4 moved v 0.0 t 0.0 (gap -0.0) | near: 管家#254@3->paladin_prot:1066, 法师猎手军官#245@5->paladin_prot:1066, 法师猎手新兵#250@8->paladin_prot:1066 | tank did: shield of righteousness
      564.0 hit   2807 法师猎手军官#245 Frostbolt SPLASH(on paladin_prot:1066)
  564 hp 14243/17050 gap   5.4 moved v 0.0 t 0.0 (gap -0.0) | near: 管家#254@3->paladin_prot:1066, 法师猎手军官#245@5->paladin_prot:1066, 法师猎手新兵#250@8->paladin_prot:1066
  565 hp 14243/17050 gap   5.4 moved v 0.0 t 0.0 (gap -0.0) | near: 管家#254@3->paladin_prot:1066, 法师猎手军官#245@5->paladin_prot:1066, 法师猎手新兵#250@8->paladin_prot:1066
  566 hp 14243/17050 gap   5.4 moved v 0.0 t 0.0 (gap -0.0) | near: 管家#254@3->priest_disc:1067, 法师猎手军官#245@5->priest_disc:1067, 法师猎手新兵#250@8->shaman_elemental:1070
      566.7 hit   4149 管家#254 melee TARGETED
      566.9 hit   3659 管家#254 Spellbreaker TARGETED
  567 hp  6435/17050 gap   5.8 moved v 0.4 t 0.0 (gap +0.4) | near: 管家#254@3->priest_disc:1067, 法师猎手新兵#250@4->shaman_elemental:1070, 法师猎手军官#245@5->priest_disc:1067
      567.7 hit   4358 法师猎手军官#245 melee TARGETED
  568 hp  2077/17050 gap   8.3 moved v 2.7 t 0.0 (gap +2.6) | near: 法师猎手军官#245@3->priest_disc:1067, 管家#254@3->priest_disc:1067, 法师猎手新兵#250@6->mage_fire:1069
      568.7 hit   2494 管家#254 melee TARGETED
   damage in window: TARGETED 管家 melee 6643 (38%); TARGETED 法师猎手军官 melee 4358 (25%); TARGETED 管家 Spellbreaker 3659 (21%); SPLASH 法师猎手军官 Frostbolt 2807 (16%)
   gap 10.9 yd at 553 s -> 8.3 at death; closed by the victim +7.3 yd, by the tank -4.8 yd
```

