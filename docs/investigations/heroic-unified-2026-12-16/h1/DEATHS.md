# 死亡表：/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/h1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h1/realm6 | 1319 s (21:59) | mage_fire:1074 | pack 1158 1xYmirjar Berserker, 2xYmirjar Necromancer (27 yd) | damage in window: TARGETED 伊米亚狂战士 melee 16520 (100%)<br>gap 27.5 yd at 1305 s -> 0.0 at death; closed by the victim +27.5 yd, by the tank +0.0 yd | replay/h1-realm6.html#t=1316 ([截图](replay/h1-realm6-1316.png)) | 全队脱战，叠站在门洞口的集合点上，下面平台上的一组怪离他们 15–20 码。两只伊米亚狂战士是巡逻怪（更正：先前写成“起身”，实际 1305 秒起它们从 (405,-457) 一路走到 (430,-463)），1317.3 秒走进队伍的仇恨范围，第一目标都是法师；1319.3–1319.6 四下近战 16520（双持，每只 5.7k 加 2.7k），法师满血 0.3 秒内死亡。回放 1316 秒截图已看：五人叠在门洞口，六只怪在下方平台，事件栏是“第 41 组开怪：伊米亚狂战士×2 → 火法师”。真人：坦克先上前或先拉，其余人站在怪够不着的地方。 | 不在本批改。属于“怪的第一目标是非坦克”（集合点落在仇恨范围边上，脱战时全队叠站）。没有经过拉怪：坦克这几秒在做拾取。证据: 事件流 `creature_engage` 两条的 victim 都是法师，接战到死亡 2.3 秒，命中到死亡 0.3 秒，没有可反应的窗口。这个集合点此前有没有同样的接战没有统计。后续调查（common/first-contact-on-non-tank.md）：这个集合点离那对巡逻的路线 21 码，10 场里 9 场是它们自己走过来开打，6 场先打非坦克。记入路线层清单：pack 1158 的集合点后移，或领队在巡逻走近时主动接。 |

## 逐次倒推

### 1. h1/realm6 1319 s (21:59) mage_fire:1074

```
== mage_fire:1074 died at 1319.6 s; tank paladin_prot:1071; window 1304.6-1319.6 s
 1304 hp 16473/16473 gap  21.9
 1305 hp 16473/16473 gap  27.5 moved v 1.0 t 5.1 (gap +5.6)
 1306 hp 16473/16473 gap  27.5 moved v 0.0 t 0.0 (gap -0.0)
 1307 hp 16473/16473 gap  27.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: loot roll
 1308 hp 16473/16473 gap  21.5 moved v 6.0 t 0.0 (gap -6.0)
 1309 hp 16473/16473 gap  14.0 moved v 7.6 t 0.0 (gap -7.6)
 1310 hp 16473/16473 gap   6.4 moved v 7.6 t 0.0 (gap -7.6)
 1311 hp 16473/16473 gap   0.0 moved v 6.4 t 0.0 (gap -6.4)
 1312 hp 16473/16473 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1313 hp 16473/16473 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1314 hp 16473/16473 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1315 hp 16473/16473 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1316 hp 16473/16473 gap   0.0 moved v 0.0 t 0.0 (gap -0.0)
 1317 hp 16473/16473 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: add all loot
 1318 hp 16473/16473 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@8->mage_fire:1074 | tank did: drop target
 1319 hp     0/13453 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@3->paladin_prot:1071, 伊米亚狂战士#61@3->paladin_prot:1071
      1319.3 hit   5707 伊米亚狂战士#60 melee TARGETED
      1319.3 hit   2702 伊米亚狂战士#60 melee TARGETED
      1319.6 hit   5590 伊米亚狂战士#61 melee TARGETED
      1319.6 hit   2521 伊米亚狂战士#61 melee TARGETED
   damage in window: TARGETED 伊米亚狂战士 melee 16520 (100%)
   gap 27.5 yd at 1305 s -> 0.0 at death; closed by the victim +27.5 yd, by the tank +0.0 yd
```

