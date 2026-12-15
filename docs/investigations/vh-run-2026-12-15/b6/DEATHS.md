# 死亡表：../wow335-data/investigations/vh-run-2026-12-15/b6

6 场，7 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | b6/realm2 | 75 s (1:15) | rogue_assassination:1138 | summoned 90 Portal Guardian / Keepers (50 yd) | damage in window: TARGETED 30963 melee 5206 (51%); TARGETED 30664 melee 5101 (49%)<br>gap 4.2 yd at 72 s -> 4.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/b6-realm2.html#t=72 | 牧师停在楼梯下持续等候，盗贼半血未获治疗，第二波也未从门心撤开 | P11 开战即结束等待，P12 门心不按左右侧限制退路 |
| 2 | b6/realm3 | 1232 s (20:32) | paladin_prot:1136 | summoned 90 Portal Guardian / Keepers (48 yd) | damage in window: TARGETED 30695 melee 6339 (35%); TARGETED 30963 melee 3814 (21%); TARGETED 30961 melee 2796 (16%); TARGETED 30664 melee 2061 (11%); TARGETED 30961 Brutal Strike 1692 (9%); TARGETED 30663 melee 1261 (7%)<br>gap 0.0 yd at 1217 s -> 0.0 at death; closed by the victim -5.5 yd, by the tank -5.5 yd | replay/b6-realm3.html#t=1229 | 坦克在坡顶被守门和增援集火，牧师至 1230 秒仍在脱战等待 | P11 坦克接战后解除等待，允许牧师跟进 |
| 3 | b6/realm5 | 988 s (16:28) | paladin_prot:1136 | summoned 91 Xevozz (34 yd) | damage in window: TARGETED 30963 melee 14749 (78%); TARGETED 30695 melee 1243 (7%); TARGETED 30962 Cone of Cold 1229 (6%); TARGETED 30962 melee 1048 (6%); TARGETED 30695 Arcane Missiles 667 (4%)<br>gap 0.0 yd at 973 s -> 0.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/b6-realm5.html#t=985 | 964.759 秒坦克接战，牧师在下层等待至坦克死，第一波四只增援持续近战 | P11 随坦克进入战斗，放开等待 |
| 4 | b6/realm5 | 991 s (16:31) | mage_fire:1139 | summoned 91 Xevozz (19 yd) | damage in window: TARGETED 30961 melee 4717 (26%); TARGETED 30963 melee 4308 (23%); TARGETED 30918 melee 4055 (22%); TARGETED 30663 melee 3749 (20%); SPLASH 30962 Cone of Cold 1538 (8%)<br>gap 23.7 yd at 976 s -> 15.3 at death; closed by the victim +8.4 yd, by the tank +0.0 yd | replay/b6-realm5.html#t=988 | 坦克在牧师仍等候时死亡，第二波四只在 990.207 秒先选法师 | P11 先保证首波治疗，避免第二波失去坦克 |
| 5 | b6/realm5 | 998 s (16:38) | priest_disc:1137 | summoned 91 Xevozz (19 yd) | damage in window: TARGETED 30961 melee 7272 (40%); TARGETED 30961 Brutal Strike 6687 (37%); CAST 30662 Arcane Blast 1337 (7%); SPLASH 30663 Arcane Explosion 1199 (7%); CAST 30695 Deep Freeze 1097 (6%); SPLASH 30918 Frost Nova 433 (2%); TARGETED 30963 melee 0 (0%)<br>gap 25.9 yd at 992 s -> 25.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/b6-realm5.html#t=995 | 坦克未获治疗倒下，已转火的增援在法师死后继续攻击牧师 | P11 修首死，不单独改死亡后的目标选择 |
| 6 | b6/realm5 | 1001 s (16:41) | rogue_assassination:1138 | summoned 91 Xevozz (19 yd) | damage in window: TARGETED 30962 melee 11892 (37%); TARGETED 30963 melee 10716 (33%); TARGETED 30961 Brutal Strike 7283 (23%); TARGETED 30962 Cone of Cold 1399 (4%); TARGETED 30663 Arcane Explosion 630 (2%); TARGETED 30918 Frost Nova 236 (1%)<br>gap 25.9 yd at 988 s -> 21.7 at death; closed by the victim +4.2 yd, by the tank +0.0 yd | replay/b6-realm5.html#t=998 | 坦克失去治疗倒下后两波增援转火，992.179 秒起多人围攻盗贼 | P11 修首死，保留正常减伤行为 |
| 7 | b6/realm5 | 1003 s (16:43) | shaman_elemental:1140 | summoned 91 Xevozz (19 yd) | damage in window: TARGETED 30663 melee 5207 (19%); TARGETED 30918 melee 5028 (18%); TARGETED 30961 melee 3471 (13%); TARGETED 30962 melee 2960 (11%); TARGETED 30963 melee 2830 (10%); TARGETED 30662 melee 2610 (9%); SPLASH 30663 Arcane Explosion 1228 (4%); TARGETED 30663 Arcane Explosion 1147 (4%)<br>gap 25.9 yd at 988 s -> 25.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/b6-realm5.html#t=1000 | 此前坦克和治疗均已倒下，盗贼死后两波剩余怪集中攻击萨满 | P11 修首死，避免最后一人承受两波攻击 |

## 逐次倒推

### 1. b6/realm2 75 s (1:15) rogue_assassination:1138

```
== rogue_assassination:1138 died at 75.7 s; tank paladin_prot:1136; window 60.7-75.7 s
   60 hp  9575/18524 gap   3.7 | near: 30962#45@1->paladin_prot:1136, 30661#43@4->paladin_prot:1136, 30893#42@5->paladin_prot:1136, 30962#44@5->paladin_prot:1136 | tank did: tank assist
   61 hp  9575/18524 gap   4.1 moved v 5.0 t 0.0 (gap +0.3) | near: 30962#44@1->paladin_prot:1136, 30661#43@2->paladin_prot:1136, 30893#42@3->paladin_prot:1136, 30962#45@5->paladin_prot:1136 | tank did: stoneform
   62 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#44@1->paladin_prot:1136, 30661#43@2->paladin_prot:1136, 30893#42@3->paladin_prot:1136, 30962#45@5->paladin_prot:1136
   63 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#44@1->paladin_prot:1136, 30661#43@2->paladin_prot:1136, 30893#42@3->paladin_prot:1136, 30962#45@5->paladin_prot:1136 | tank did: cleanse
   64 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#44@1->paladin_prot:1136, 30661#43@2->paladin_prot:1136, 30893#42@3->paladin_prot:1136, 30962#45@5->paladin_prot:1136
   65 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#44@1->paladin_prot:1136, 30661#43@2->paladin_prot:1136, 30893#42@3->paladin_prot:1136, 30962#45@5->paladin_prot:1136
   66 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#44@1->paladin_prot:1136, 30661#43@2->paladin_prot:1136, 30893#42@3->paladin_prot:1136, 30962#45@5->paladin_prot:1136
   67 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#44@1->paladin_prot:1136, 30661#43@2->paladin_prot:1136, 30893#42@3->paladin_prot:1136, 30962#45@5->paladin_prot:1136
   68 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#44@1->paladin_prot:1136, 30661#43@2->paladin_prot:1136, 30893#42@3->paladin_prot:1136, 30962#45@5->paladin_prot:1136
   69 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#44@1->paladin_prot:1136, 30893#42@3->paladin_prot:1136, 30962#45@5->paladin_prot:1136 | tank did: hammer of wrath
   70 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30893#42@3->paladin_prot:1136
   71 hp  9575/18524 gap   4.1 moved v 0.0 t 0.0 (gap -0.0) | near: 30893#42@3->paladin_prot:1136
   72 hp  9575/18524 gap   4.2 moved v 0.0 t 0.5 (gap +0.1) | near: 30893#42@3->paladin_prot:1136 | tank did: tank face
   73 hp  9575/18524 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 30893#42@3->paladin_prot:1136
   74 hp  9575/18524 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 30893#42@3->paladin_prot:1136 | tank did: holy shield
   75 hp  9575/18524 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 30893#42@3->paladin_prot:1136
      75.7 hit   5206 30963#48 melee TARGETED
      75.7 hit   5101 30664#46 melee TARGETED
   damage in window: TARGETED 30963 melee 5206 (51%); TARGETED 30664 melee 5101 (49%)
   gap 4.2 yd at 72 s -> 4.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 2. b6/realm3 1232 s (20:32) paladin_prot:1136

```
== paladin_prot:1136 died at 1232.8 s; tank paladin_prot:1136; window 1217.8-1232.8 s
 1217 hp  7959/28894 gap   0.0 | near: 30963#312@1->paladin_prot:1136, 30961#311@2->paladin_prot:1136, 30664#314@2->paladin_prot:1136, 30961#313@3->paladin_prot:1136, 30695#310@4->paladin_prot:1136 | tank did: tank assist
 1218 hp  4070/28894 gap   0.0 moved v 0.7 t 0.7 (gap +1.3) | near: 30963#312@1->paladin_prot:1136, 30961#313@2->paladin_prot:1136, 30961#311@2->paladin_prot:1136, 30664#314@2->paladin_prot:1136, 30695#310@4->paladin_prot:1136 | tank did: tank assist
      1218.2 hit   2061 30664#314 melee TARGETED
      1218.3 hit   1828 30961#311 melee TARGETED
 1219 hp  3021/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#312@1->paladin_prot:1136, 30961#313@2->paladin_prot:1136, 30961#311@2->paladin_prot:1136, 30664#314@2->paladin_prot:1136, 30695#310@4->paladin_prot:1136 | tank did: tank assist
      1219.7 hit   1049 30695#310 melee TARGETED
 1220 hp  2789/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#313@2->paladin_prot:1136, 30963#312@2->paladin_prot:1136, 30664#314@2->paladin_prot:1136, 30695#310@4->paladin_prot:1136 | tank did: tank assist
      1220.1 hit    232 30961#311 Brutal Strike TARGETED
 1221 hp  1729/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#313@2->paladin_prot:1136, 30664#314@2->paladin_prot:1136, 30963#312@3->paladin_prot:1136, 30695#310@4->paladin_prot:1136
      1221.7 hit   1060 30695#310 melee TARGETED
 1222 hp  1729/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#313@2->paladin_prot:1136, 30664#314@2->paladin_prot:1136, 30963#312@3->paladin_prot:1136, 30695#310@4->paladin_prot:1136
 1223 hp  9949/28894 gap   0.0 moved v 2.0 t 2.0 (gap +4.0) | near: 30963#312@1->paladin_prot:1136, 30961#313@1->paladin_prot:1136, 30664#314@2->paladin_prot:1136, 30695#310@5->paladin_prot:1136
      1223.2 hit    968 30961#313 melee TARGETED
      1223.9 hit      0 30695#310 melee TARGETED
 1224 hp  9949/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#312@1->paladin_prot:1136, 30961#313@1->paladin_prot:1136, 30695#310@1->paladin_prot:1136, 30664#314@2->paladin_prot:1136
 1225 hp  8489/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#313@1->paladin_prot:1136, 30695#310@1->paladin_prot:1136, 30963#312@2->paladin_prot:1136, 30664#314@2->paladin_prot:1136 | tank did: judgement of wisdom
      1225.2 hit   1460 30961#313 Brutal Strike TARGETED
 1226 hp  8489/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#313@1->paladin_prot:1136, 30695#310@1->paladin_prot:1136, 30664#314@2->paladin_prot:1136, 30963#312@2->paladin_prot:1136
 1227 hp  8489/28894 gap   0.0 moved v 2.5 t 2.5 (gap +4.9) | near: 30963#312@1->paladin_prot:1136, 30664#314@1->paladin_prot:1136, 30961#313@2->paladin_prot:1136, 30695#310@2->paladin_prot:1136 | tank did: shield of righteousness
 1228 hp  7430/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#312@1->paladin_prot:1136, 30961#313@2->paladin_prot:1136, 30695#310@2->paladin_prot:1136
      1228.6 hit   1059 30963#312 melee TARGETED
 1229 hp  7430/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#312@1->paladin_prot:1136, 30695#310@2->paladin_prot:1136 | tank did: drop target
 1230 hp  4541/28894 gap   0.0 moved v 0.4 t 0.4 (gap +0.8) | near: 30963#312@1->paladin_prot:1136, 30695#310@3->paladin_prot:1136, 30663#324@5->paladin_prot:1136, 30663#322@5->paladin_prot:1136, 30963#323@7->paladin_prot:1136, 30663#325@7->paladin_prot:1136 | tank did: righteous defense on party
      1230.8 hit   2203 30695#310 melee TARGETED
      1230.9 hit    686 30663#322 melee TARGETED
      1231.0 hit   2130 30963#312 melee TARGETED
 1231 hp  2411/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30663#324@1->paladin_prot:1136, 30663#325@2->paladin_prot:1136, 30963#323@2->paladin_prot:1136, 30663#322@2->paladin_prot:1136, 30695#310@3->paladin_prot:1136 | tank did: tank assist
 1232 hp     0/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#323@2->shaman_elemental:1140, 30663#325@2->mage_fire:1139, 30663#324@3->mage_fire:1139, 30695#310@3->shaman_elemental:1140, 30663#322@3->mage_fire:1139
      1232.8 hit    575 30663#325 melee TARGETED
      1232.8 hit    625 30963#323 melee TARGETED
      1232.8 hit   2027 30695#310 melee TARGETED
   damage in window: TARGETED 30695 melee 6339 (35%); TARGETED 30963 melee 3814 (21%); TARGETED 30961 melee 2796 (16%); TARGETED 30664 melee 2061 (11%); TARGETED 30961 Brutal Strike 1692 (9%); TARGETED 30663 melee 1261 (7%)
   gap 0.0 yd at 1217 s -> 0.0 at death; closed by the victim -5.5 yd, by the tank -5.5 yd
```

### 3. b6/realm5 988 s (16:28) paladin_prot:1136

```
== paladin_prot:1136 died at 988.3 s; tank paladin_prot:1136; window 973.3-988.3 s
  973 hp  4338/28894 gap   0.0 | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30695#250@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136
      973.5 hit    786 30962#253 Cone of Cold TARGETED
      973.5 hit    412 30962#253 melee TARGETED
      973.5 hit   1436 30963#252 melee TARGETED
      973.5 hit   1390 30963#251 melee TARGETED
      973.8 hit    636 30695#250 melee TARGETED
  974 hp  3035/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30695#250@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136 | tank did: tank assist
      974.0 hit    667 30695#250 Arcane Missiles TARGETED
  975 hp  3035/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30695#250@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136
      975.8 hit    607 30695#250 melee TARGETED
  976 hp  1860/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136
      976.5 hit    568 30963#252 melee TARGETED
      976.9 hit    636 30962#253 melee TARGETED
  977 hp  1224/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136 | tank did: tank assist
  978 hp  8619/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136 | tank did: tank assist
      978.5 hit    675 30963#254 melee TARGETED
      978.5 hit      0 30962#253 Cone of Cold TARGETED
      978.5 hit    529 30963#252 melee TARGETED
      978.5 hit    589 30963#251 melee TARGETED
  979 hp  8619/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136
  980 hp  7088/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136 | tank did: tank assist
      980.5 hit    751 30963#254 melee TARGETED
      980.5 hit    780 30963#251 melee TARGETED
  981 hp  7088/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136
  982 hp  7088/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136 | tank did: judgement of wisdom
  983 hp  6645/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136
      983.5 hit    443 30962#253 Cone of Cold TARGETED
  984 hp  6645/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136
  985 hp  5708/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136
      985.5 hit    937 30963#252 melee TARGETED
      985.9 hit   1852 30963#254 melee TARGETED
  986 hp  3856/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136
  987 hp   330/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@2->paladin_prot:1136, 30963#251@2->paladin_prot:1136, 30962#253@2->paladin_prot:1136, 30963#252@2->paladin_prot:1136, 30695#250@3->paladin_prot:1136
      987.5 hit   1762 30963#252 melee TARGETED
      987.5 hit   1764 30963#251 melee TARGETED
  988 hp     0/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#252@1->0, 30962#253@1->0, 30963#254@1->0, 30963#251@2->0, 30695#250@4->shaman_elemental:1140
      988.3 hit   1716 30963#254 melee TARGETED
   damage in window: TARGETED 30963 melee 14749 (78%); TARGETED 30695 melee 1243 (7%); TARGETED 30962 Cone of Cold 1229 (6%); TARGETED 30962 melee 1048 (6%); TARGETED 30695 Arcane Missiles 667 (4%)
   gap 0.0 yd at 973 s -> 0.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 4. b6/realm5 991 s (16:31) mage_fire:1139

```
== mage_fire:1139 died at 991.3 s; tank paladin_prot:1136; window 976.3-991.3 s
  976 hp 16473/16473 gap  23.7
  977 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
  978 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
  979 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0)
  980 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
  981 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0)
  982 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: judgement of wisdom
  983 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0)
  984 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0)
  985 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0)
  986 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0)
  987 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0)
  988 hp 16473/16473 gap  23.7 moved v 0.0 t 0.0 (gap -0.0)
  989 hp 16473/16473 gap  18.1 moved v 5.6 t 0.0 (gap -5.6)
  990 hp 14935/16473 gap  15.3 moved v 2.9 t 0.0 (gap -2.8) | near: 30963#251@5->mage_fire:1139, 30962#253@6->mage_fire:1139, 30918#259@8->mage_fire:1139, 30963#254@8->shaman_elemental:1140, 30963#252@9->priest_disc:1137, 30961#261@9->mage_fire:1139 ...
      990.2 hit   1538 30962#253 Cone of Cold SPLASH(on 0)
      990.8 hit   4308 30963#251 melee TARGETED
  991 hp     0/13453 gap  15.3 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#251@4->shaman_elemental:1140, 30962#253@4->priest_disc:1137, 30918#259@5->shaman_elemental:1140, 30961#261@7->0, 30663#262@7->0, 30963#252@8->priest_disc:1137 ...
      991.1 hit   4055 30918#259 melee TARGETED
      991.3 hit   4717 30961#261 melee TARGETED
      991.3 hit   3749 30663#262 melee TARGETED
   damage in window: TARGETED 30961 melee 4717 (26%); TARGETED 30963 melee 4308 (23%); TARGETED 30918 melee 4055 (22%); TARGETED 30663 melee 3749 (20%); SPLASH 30962 Cone of Cold 1538 (8%)
   gap 23.7 yd at 976 s -> 15.3 at death; closed by the victim +8.4 yd, by the tank +0.0 yd
```

### 5. b6/realm5 998 s (16:38) priest_disc:1137

```
== priest_disc:1137 died at 998.6 s; tank paladin_prot:1136; window 983.6-998.6 s
  983 hp 17050/17050 gap  24.7
  984 hp 17050/17050 gap  24.7 moved v 0.0 t 0.0 (gap -0.0)
  985 hp 17050/17050 gap  24.7 moved v 0.0 t 0.0 (gap -0.0)
  986 hp 17050/17050 gap  24.7 moved v 0.0 t 0.0 (gap -0.0)
  987 hp 17050/17050 gap  24.7 moved v 0.0 t 0.0 (gap -0.0)
  988 hp 17050/17050 gap  24.5 moved v 0.2 t 0.0 (gap -0.2)
  989 hp 17050/17050 gap  18.6 moved v 5.9 t 0.0 (gap -5.9)
  990 hp 17050/17050 gap  18.7 moved v 4.9 t 0.0 (gap +0.1) | near: 30963#251@10->mage_fire:1139, 30963#254@10->shaman_elemental:1140, 30962#253@10->mage_fire:1139
  991 hp 17050/17050 gap  23.6 moved v 7.5 t 0.0 (gap +5.0) | near: 30963#254@7->rogue_assassination:1138, 30963#252@9->priest_disc:1137
  992 hp 17050/17050 gap  25.9 moved v 2.9 t 0.0 (gap +2.3) | near: 30963#252@4->priest_disc:1137, 30963#254@6->rogue_assassination:1138, 30962#253@9->priest_disc:1137, 30963#251@10->shaman_elemental:1140
      992.5 hit      0 30963#252 melee TARGETED
  993 hp 17050/17050 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#252@2->priest_disc:1137, 30963#251@3->rogue_assassination:1138, 30962#253@4->rogue_assassination:1138, 30918#259@4->rogue_assassination:1138, 30963#254@6->rogue_assassination:1138
  994 hp 13859/17050 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#252@2->rogue_assassination:1138, 30963#251@3->rogue_assassination:1138, 30961#261@4->priest_disc:1137, 30962#253@4->rogue_assassination:1138, 30663#262@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138 ...
      994.5 hit   3191 30961#261 melee TARGETED
  995 hp 13426/17050 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#252@2->rogue_assassination:1138, 30963#251@3->rogue_assassination:1138, 30961#261@3->priest_disc:1137, 30962#253@3->rogue_assassination:1138, 30663#262@3->shaman_elemental:1140, 30662#260@4->shaman_elemental:1140 ...
      995.5 hit    433 30918#259 Frost Nova SPLASH(on rogue_assassination:1138)
  996 hp  1459/17050 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#253@2->rogue_assassination:1138, 30963#251@3->rogue_assassination:1138, 30961#261@3->priest_disc:1137, 30663#262@3->shaman_elemental:1140, 30662#260@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138
      996.1 hit   1199 30663#262 Arcane Explosion SPLASH(on shaman_elemental:1140)
      996.1 hit   6687 30961#261 Brutal Strike TARGETED
      996.5 hit   4081 30961#261 melee TARGETED
  997 hp  1459/17050 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#253@2->rogue_assassination:1138, 30961#261@3->rogue_assassination:1138, 30963#251@3->rogue_assassination:1138, 30663#262@3->rogue_assassination:1138, 30662#260@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138
      997.8 hit   1097 30695#250 Deep Freeze CAST(on him; meleeing shaman_elemental:1140)
  998 hp     0/13890 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30663#262@2->rogue_assassination:1138, 30962#253@2->rogue_assassination:1138, 30961#261@3->rogue_assassination:1138, 30662#260@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138
      998.6 hit   1337 30662#260 Arcane Blast CAST(on him; meleeing shaman_elemental:1140)
   damage in window: TARGETED 30961 melee 7272 (40%); TARGETED 30961 Brutal Strike 6687 (37%); CAST 30662 Arcane Blast 1337 (7%); SPLASH 30663 Arcane Explosion 1199 (7%); CAST 30695 Deep Freeze 1097 (6%); SPLASH 30918 Frost Nova 433 (2%); TARGETED 30963 melee 0 (0%)
   gap 25.9 yd at 992 s -> 25.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 6. b6/realm5 1001 s (16:41) rogue_assassination:1138

```
== rogue_assassination:1138 died at 1001.1 s; tank paladin_prot:1136; window 986.1-1001.1 s
  986 hp 18524/18524 gap  16.2
  987 hp 18524/18524 gap  24.2 moved v 8.1 t 0.0 (gap +8.0)
  988 hp 18524/18524 gap  25.9 moved v 1.8 t 0.0 (gap +1.8)
  989 hp 18524/18524 gap  25.9 moved v 0.0 t 0.0 (gap -0.0)
  990 hp 18524/18524 gap  25.9 moved v 0.0 t 0.0 (gap -0.0)
  991 hp 14414/18524 gap  23.5 moved v 2.4 t 0.0 (gap -2.4) | near: 30963#254@7->rogue_assassination:1138, 30963#252@9->priest_disc:1137
      991.7 hit   4110 30963#254 melee TARGETED
  992 hp 14414/18524 gap  21.7 moved v 1.8 t 0.0 (gap -1.8) | near: 30963#252@1->priest_disc:1137, 30963#254@2->rogue_assassination:1138, 30962#253@5->priest_disc:1137, 30963#251@6->shaman_elemental:1140, 30918#259@7->shaman_elemental:1140
  993 hp 14414/18524 gap  21.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30918#259@1->rogue_assassination:1138, 30962#253@1->rogue_assassination:1138, 30963#251@2->rogue_assassination:1138, 30963#254@2->rogue_assassination:1138, 30963#252@3->priest_disc:1137, 30961#261@7->priest_disc:1137 ...
  994 hp 12530/18524 gap  21.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30662#260@0->shaman_elemental:1140, 30663#262@0->shaman_elemental:1140, 30961#261@1->priest_disc:1137, 30918#259@1->rogue_assassination:1138, 30962#253@1->rogue_assassination:1138, 30963#251@2->rogue_assassination:1138 ...
      994.1 hit   4351 30963#254 melee TARGETED
      994.5 hit   2255 30963#252 melee TARGETED
  995 hp  6903/18524 gap  21.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30662#260@0->shaman_elemental:1140, 30663#262@1->shaman_elemental:1140, 30961#261@1->priest_disc:1137, 30962#253@1->rogue_assassination:1138, 30918#259@1->rogue_assassination:1138, 30963#251@2->rogue_assassination:1138 ...
      995.3 hit   1399 30962#253 Cone of Cold TARGETED
      995.3 hit   7424 30962#253 melee TARGETED
  996 hp  8329/18524 gap  21.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30662#260@0->shaman_elemental:1140, 30663#262@1->shaman_elemental:1140, 30961#261@1->priest_disc:1137, 30963#251@1->rogue_assassination:1138, 30918#259@1->rogue_assassination:1138, 30962#253@2->rogue_assassination:1138 ...
  997 hp  8329/18524 gap  21.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30662#260@0->shaman_elemental:1140, 30663#262@1->rogue_assassination:1138, 30961#261@1->rogue_assassination:1138, 30918#259@1->rogue_assassination:1138, 30963#251@2->rogue_assassination:1138, 30962#253@2->rogue_assassination:1138 ...
  998 hp  8329/18524 gap  21.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30662#260@0->shaman_elemental:1140, 30961#261@1->rogue_assassination:1138, 30918#259@1->rogue_assassination:1138, 30962#253@2->rogue_assassination:1138, 30663#262@3->rogue_assassination:1138, 30695#250@6->shaman_elemental:1140
  999 hp  5287/18524 gap  21.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30662#260@0->shaman_elemental:1140, 30961#261@1->rogue_assassination:1138, 30918#259@1->rogue_assassination:1138, 30663#262@2->rogue_assassination:1138, 30962#253@2->rogue_assassination:1138, 30695#250@6->shaman_elemental:1140
      999.3 hit   4468 30962#253 melee TARGETED
 1000 hp  5051/18524 gap  21.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30662#260@0->shaman_elemental:1140, 30918#259@1->rogue_assassination:1138, 30962#253@2->rogue_assassination:1138, 30961#261@3->rogue_assassination:1138, 30663#262@3->rogue_assassination:1138, 30695#250@6->shaman_elemental:1140
      1000.5 hit    236 30918#259 Frost Nova TARGETED
 1001 hp     0/16384 gap  21.7 moved v 0.0 t 0.0 (gap -0.0) | near: 30662#260@0->shaman_elemental:1140, 30962#253@1->shaman_elemental:1140, 30663#262@3->shaman_elemental:1140, 30961#261@3->shaman_elemental:1140, 30918#259@3->shaman_elemental:1140, 30695#250@6->shaman_elemental:1140
      1001.1 hit    630 30663#262 Arcane Explosion TARGETED
      1001.1 hit   7283 30961#261 Brutal Strike TARGETED
   damage in window: TARGETED 30962 melee 11892 (37%); TARGETED 30963 melee 10716 (33%); TARGETED 30961 Brutal Strike 7283 (23%); TARGETED 30962 Cone of Cold 1399 (4%); TARGETED 30663 Arcane Explosion 630 (2%); TARGETED 30918 Frost Nova 236 (1%)
   gap 25.9 yd at 988 s -> 21.7 at death; closed by the victim +4.2 yd, by the tank +0.0 yd
```

### 7. b6/realm5 1003 s (16:43) shaman_elemental:1140

```
== shaman_elemental:1140 died at 1003.1 s; tank paladin_prot:1136; window 988.1-1003.1 s
  988 hp 17239/17239 gap  25.9
  989 hp 17239/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0)
  990 hp 17239/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0)
  991 hp 17239/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#254@9->rogue_assassination:1138
  992 hp 17239/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#252@4->priest_disc:1137, 30963#254@6->rogue_assassination:1138, 30962#253@9->priest_disc:1137, 30963#251@10->shaman_elemental:1140
  993 hp 11525/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#252@2->priest_disc:1137, 30963#251@3->rogue_assassination:1138, 30962#253@4->rogue_assassination:1138, 30918#259@4->rogue_assassination:1138, 30963#254@6->rogue_assassination:1138
      993.3 hit   2830 30963#251 melee TARGETED
      993.4 hit   2884 30918#259 melee TARGETED
  994 hp  9789/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#252@2->rogue_assassination:1138, 30963#251@3->rogue_assassination:1138, 30961#261@4->priest_disc:1137, 30962#253@4->rogue_assassination:1138, 30663#262@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138 ...
      994.5 hit   2274 30663#262 melee TARGETED
      994.6 hit   2610 30662#260 melee TARGETED
  995 hp  8248/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#252@2->rogue_assassination:1138, 30963#251@3->rogue_assassination:1138, 30961#261@3->priest_disc:1137, 30962#253@3->rogue_assassination:1138, 30663#262@3->shaman_elemental:1140, 30662#260@4->shaman_elemental:1140 ...
      995.4 hit   1079 30663#262 Arcane Barrage TARGETED
      995.5 hit    462 30918#259 Frost Nova SPLASH(on rogue_assassination:1138)
  996 hp  7101/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#253@2->rogue_assassination:1138, 30963#251@3->rogue_assassination:1138, 30961#261@3->priest_disc:1137, 30663#262@3->shaman_elemental:1140, 30662#260@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138
      996.1 hit   1147 30663#262 Arcane Explosion TARGETED
  997 hp  8504/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#253@2->rogue_assassination:1138, 30961#261@3->rogue_assassination:1138, 30963#251@3->rogue_assassination:1138, 30663#262@3->rogue_assassination:1138, 30662#260@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138
  998 hp  9825/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30663#262@2->rogue_assassination:1138, 30962#253@2->rogue_assassination:1138, 30961#261@3->rogue_assassination:1138, 30662#260@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138
  999 hp  9825/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30962#253@2->rogue_assassination:1138, 30663#262@2->rogue_assassination:1138, 30961#261@3->rogue_assassination:1138, 30662#260@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138
 1000 hp 10772/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30961#261@2->rogue_assassination:1138, 30962#253@2->rogue_assassination:1138, 30663#262@3->rogue_assassination:1138, 30662#260@4->shaman_elemental:1140, 30918#259@4->rogue_assassination:1138
      1000.5 hit    456 30918#259 Frost Nova SPLASH(on rogue_assassination:1138)
 1001 hp  6807/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30918#259@2->shaman_elemental:1140, 30961#261@2->shaman_elemental:1140, 30663#262@3->shaman_elemental:1140, 30962#253@4->shaman_elemental:1140, 30662#260@4->shaman_elemental:1140
      1001.1 hit   1228 30663#262 Arcane Explosion SPLASH(on rogue_assassination:1138)
      1001.4 hit   1098 30663#262 Arcane Barrage CAST(on him; meleeing rogue_assassination:1138)
      1001.6 hit   2960 30962#253 melee TARGETED
 1002 hp  1192/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30918#259@2->shaman_elemental:1140, 30961#261@2->shaman_elemental:1140, 30663#262@3->shaman_elemental:1140, 30662#260@4->shaman_elemental:1140
      1002.5 hit   2144 30918#259 melee TARGETED
      1002.5 hit   3471 30961#261 melee TARGETED
 1003 hp  1192/17239 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 30918#259@2->shaman_elemental:1140, 30961#261@2->shaman_elemental:1140, 30663#262@3->shaman_elemental:1140, 30662#260@4->shaman_elemental:1140
      1003.1 hit   2933 30663#262 melee TARGETED
   damage in window: TARGETED 30663 melee 5207 (19%); TARGETED 30918 melee 5028 (18%); TARGETED 30961 melee 3471 (13%); TARGETED 30962 melee 2960 (11%); TARGETED 30963 melee 2830 (10%); TARGETED 30662 melee 2610 (9%); SPLASH 30663 Arcane Explosion 1228 (4%); TARGETED 30663 Arcane Explosion 1147 (4%)
   gap 25.9 yd at 988 s -> 25.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

