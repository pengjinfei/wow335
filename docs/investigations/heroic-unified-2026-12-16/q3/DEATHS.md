# 死亡表：/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/q3

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | q3/realm8 | 714 s (11:54) | priest_disc:1112 | summoned 90 Portal Guardian / Keepers (52 yd) | damage in window: TARGETED 碧蓝袭击者 melee 7332 (43%); TARGETED 碧蓝追猎者 melee 5422 (32%); TARGETED 碧蓝上尉 melee 4218 (25%)<br>gap 18.7 yd at 710 s -> 11.6 at death; closed by the victim +7.2 yd, by the tank -0.1 yd | replay/q3-realm8.html#t=711 ([截图](replay/q3-realm8-711.png)) | 紫罗兰监狱第 90 条（传送门守卫/看守者波次）。坦克执行路线前进走向新传送门（7 秒走了约 50 码），队伍跟在后面 13–18 码。碧蓝上尉、追猎者、袭击者三只小队到场后第一下全打在牧师身上，0.1 秒内 15755，牧师从 16561 掉到 806，下一下死亡。这三秒坦克在执行“拾取”和“上磨刀石”，没有迎上去。回放 711 秒截图已看：全队脱战，五人挤在一起朝门口走，牧师在队伍中间。真人：坦克先到门前站住等小队刷出来接住，其他人在坦克身后。 | 不在本批改；紫罗兰监狱是补位副本，不在本轮验证范围。属于共性分析里“怪先找上非坦克”的同一机制（波次型遭遇里坦克没有先接怪）。和本轮五项的关系：这一段没有拉怪、闷棍或控制等待，没有发现关联。记入下一轮清单。 |

## 逐次倒推

### 1. q3/realm8 714 s (11:54) priest_disc:1112

```
== priest_disc:1112 died at 714.2 s; tank paladin_prot:1111; window 699.2-714.2 s
  699 hp 15917/17050 gap   0.0
  700 hp 16009/17050 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
  701 hp 16009/17050 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
  702 hp 16101/17050 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
  703 hp 16101/17050 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
  704 hp 16193/17050 gap   6.2 moved v 0.0 t 6.2 (gap +6.2) | tank did: dungeon run advance
  705 hp 16193/17050 gap  14.3 moved v 0.0 t 8.1 (gap +8.1)
  706 hp 16285/17050 gap  18.4 moved v 4.0 t 8.1 (gap +4.1)
  707 hp 16285/17050 gap  18.6 moved v 7.6 t 7.8 (gap +0.2)
  708 hp 16377/17050 gap  17.9 moved v 7.6 t 6.8 (gap -0.7)
  709 hp 16377/17050 gap  17.4 moved v 7.6 t 7.1 (gap -0.4) | tank did: dungeon run advance
  710 hp 16469/17050 gap  18.7 moved v 6.8 t 8.0 (gap +1.2)
  711 hp 16469/17050 gap  13.1 moved v 6.4 t 0.1 (gap -5.6)
  712 hp 16561/17050 gap   8.1 moved v 7.1 t 0.0 (gap -5.0) | tank did: add all loot
  713 hp   806/17050 gap   8.5 moved v 6.3 t 0.0 (gap +0.4) | near: 碧蓝追猎者#157@6->priest_disc:1112, 碧蓝上尉#158@7->priest_disc:1112, 碧蓝袭击者#159@7->priest_disc:1112 | tank did: apply stone
      713.2 hit   4218 碧蓝上尉#158 melee TARGETED
      713.2 hit   4205 碧蓝追猎者#157 melee TARGETED
      713.3 hit   7332 碧蓝袭击者#159 melee TARGETED
  714 hp     0/13890 gap  11.6 moved v 3.1 t 0.0 (gap +3.1) | near: 碧蓝追猎者#157@4->paladin_prot:1111, 碧蓝上尉#158@5->paladin_prot:1111, 碧蓝袭击者#159@5->paladin_prot:1111 | tank did: holy light on party
      714.2 hit   1217 碧蓝追猎者#157 melee TARGETED
   damage in window: TARGETED 碧蓝袭击者 melee 7332 (43%); TARGETED 碧蓝追猎者 melee 5422 (32%); TARGETED 碧蓝上尉 melee 4218 (25%)
   gap 18.7 yd at 710 s -> 11.6 at death; closed by the victim +7.2 yd, by the tank -0.1 yd
```

