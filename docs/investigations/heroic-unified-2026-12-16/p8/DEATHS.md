# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/p8

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | p8/realm6 | 1323 s (22:03) | shaman_elemental:1160 | pack 1158 1xYmirjar Berserker, 2xYmirjar Necromancer (27 yd) | damage in window: TARGETED 伊米亚狂战士 melee 12898 (73%); CAST 伊米亚通灵师 Shadow Bolt 4800 (27%)<br>gap 3.0 yd at 1321 s -> 3.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/p8-realm6.html#t=1320 ([截图](replay/p8-realm6-1320.png)) | 和本轮改动无关，是 common/first-contact-on-non-tank.md 的机制二。全队五人叠在 pack 1158 的集合点 (450.0,-455.6,75.1) 上休整（回放 1320 秒截图已看：五人同一坐标）；巡逻的三只狂战士自己走过来，1317 秒开打，先打萨满，1319 秒两只各打两下打掉一半血，坦克 1320 秒才接走；牧师这 4 秒在给坦克上防护恐惧结界，没有治疗萨满；1322 秒通灵师暗影箭，1323 秒死亡。真人：休整点选在巡逻路线够不着的地方，坦克站最前面，巡逻走近就主动拉。 | 本轮不修，归入已列的下一轮候选“集合点在巡逻仇恨半径内”（路线数据：该集合点离巡逻路线 21 码，狂战士仇恨半径 20–21 码；共性分析统计 10 场里 9 场巡逻自己走过来、6 场先打非坦克）。需要用户确认方案后再改。 |

## 逐次倒推

### 1. p8/realm6 1323 s (22:03) shaman_elemental:1160

```
== shaman_elemental:1160 died at 1323.2 s; tank paladin_prot:1156; window 1308.2-1323.2 s
 1308 hp 17239/17239 gap   0.0
 1309 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: apply stone
 1310 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1311 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1312 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1313 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1314 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1315 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1316 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1317 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1318 hp 17239/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: drop target
 1319 hp  8867/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@3->paladin_prot:1156, 伊米亚狂战士#61@5->shaman_elemental:1160
      1319.3 hit   3533 伊米亚狂战士#60 melee TARGETED
      1319.3 hit   1656 伊米亚狂战士#60 melee TARGETED
      1319.6 hit   3183 伊米亚狂战士#61 melee TARGETED
      1319.6 hit   1812 伊米亚狂战士#61 melee TARGETED
 1320 hp  7055/17239 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@2->paladin_prot:1156, 伊米亚狂战士#61@3->paladin_prot:1156 | tank did: divine protection
 1321 hp  7055/17239 gap   3.0 moved v 0.0 t 3.0 (gap +3.0) | near: 伊米亚狂战士#60@2->paladin_prot:1156, 伊米亚狂战士#61@3->paladin_prot:1156, 伊米亚狂战士#59@9->paladin_prot:1156 | tank did: use trinket
 1322 hp  2255/17239 gap   3.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@2->paladin_prot:1156, 伊米亚狂战士#61@3->paladin_prot:1156, 伊米亚狂战士#59@7->paladin_prot:1156
      1322.3 hit   4800 伊米亚通灵师#114 Shadow Bolt CAST(on him; meleeing paladin_prot:1156)
 1323 hp     0/14149 gap   3.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@2->paladin_prot:1156, 伊米亚狂战士#61@3->paladin_prot:1156, 伊米亚狂战士#59@7->mage_fire:1159
      1323.2 hit   2714 伊米亚狂战士#61 melee TARGETED
   damage in window: TARGETED 伊米亚狂战士 melee 12898 (73%); CAST 伊米亚通灵师 Shadow Bolt 4800 (27%)
   gap 3.0 yd at 1321 s -> 3.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

