# 死亡表：docs/investigations/hos-run-2026-12-14/h27

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h27/realm6 | 1931 s (32:11) | mage_fire:1144 | gossip 1660 Brann: start the Tribunal of Ages (22 yd) | damage in window: SPLASH 黑暗符文保卫者 Cleave 14367 (89%); SPLASH 卡德拉克 Glare of the Tribunal 1774 (11%)<br>gap 36.2 yd at 1918 s -> 8.1 at death; closed by the victim +24.8 yd, by the tank +2.2 yd | replay/h27-realm6.html#t=1928 ([截图](replay/h27-realm6-1928.png)) | 黑暗物质两次落在远程点附近 (915.1,350.5)（≈房间集合点）；躲避按"离房间集合点最近"选点，第二次选到 (922.6,363.5)＝坦克楼梯脚点旁，三只护卫+魔像正在打坦克，两发顺劈连锁 14.4k（app_ms 比事件时间快约 11.5 s；tribunal-dark-matter 日志 app 1936292/1939163） | 第 32 项（非坦克躲黑暗物质改朝自己的站位点，并排除护卫顺劈连锁范围/守护者 10 码内的落点） |

## 逐次倒推

### 1. h27/realm6 1931 s (32:11) mage_fire:1144

```
== mage_fire:1144 died at 1931.3 s; tank paladin_prot:1141; window 1916.3-1931.3 s
 1916 hp 15593/15593 gap  31.9 | tank did: tank assist
      1916.9 hit    586 卡德拉克#282 Glare of the Tribunal SPLASH(on 0)
 1917 hp 15007/15593 gap  34.7 moved v 0.0 t 4.1 (gap +2.8) | near: 灼热凝视#377@9->0
 1918 hp 15007/15593 gap  36.2 moved v 0.0 t 1.6 (gap +1.5) | near: 灼热凝视#377@9->0 | tank did: tank assist
 1919 hp 15007/15593 gap  30.4 moved v 0.8 t 5.2 (gap -5.8) | near: 灼热凝视#377@9->0 | tank did: drop target
      1919.9 hit    568 卡德拉克#282 Glare of the Tribunal SPLASH(on 0)
 1920 hp 14439/15593 gap  30.0 moved v 1.1 t 1.0 (gap -0.4) | near: 灼热凝视#377@8->0 | tank did: reach melee
 1921 hp 13819/15593 gap  35.6 moved v 0.0 t 7.5 (gap +5.6) | near: 灼热凝视#377@8->0
      1921.4 hit    620 卡德拉克#282 Glare of the Tribunal SPLASH(on 0)
 1922 hp 13819/15593 gap  32.6 moved v 0.0 t 3.6 (gap -2.9) | near: 灼热凝视#377@8->0 | tank did: shield of righteousness
 1923 hp 13819/15593 gap  31.7 moved v 4.6 t 1.5 (gap -1.0) | tank did: set facing
 1924 hp 13819/15593 gap  31.6 moved v 1.1 t 0.6 (gap -0.2) | tank did: hammer of the righteous
 1925 hp 13819/15593 gap  30.4 moved v 1.9 t 1.3 (gap -1.2)
 1926 hp 13819/15593 gap  24.5 moved v 7.6 t 0.0 (gap -5.9)
 1927 hp 13819/15593 gap  19.7 moved v 7.6 t 0.0 (gap -4.8)
 1928 hp 13819/15593 gap  15.7 moved v 4.5 t 5.3 (gap -2.9)
 1929 hp 13819/15593 gap   7.0 moved v 7.6 t 3.8 (gap -8.3) | near: 黑暗符文保卫者#375@7->paladin_prot:1141, 黑暗符文保卫者#373@7->paladin_prot:1141, 黑暗符文保卫者#374@7->paladin_prot:1141, 铁魔像看守者#376@8->paladin_prot:1141 | tank did: holy shield
 1930 hp 13819/15593 gap   5.2 moved v 3.5 t 1.9 (gap -2.1) | near: 黑暗符文保卫者#375@4->paladin_prot:1141, 黑暗符文保卫者#373@4->paladin_prot:1141, 黑暗符文保卫者#374@4->paladin_prot:1141, 铁魔像看守者#376@5->paladin_prot:1141
 1931 hp     0/13453 gap   8.1 moved v 2.9 t 0.0 (gap +2.9) | near: 黑暗符文保卫者#375@7->paladin_prot:1141, 黑暗符文保卫者#373@7->paladin_prot:1141, 黑暗符文保卫者#374@7->paladin_prot:1141, 铁魔像看守者#376@8->paladin_prot:1141
      1931.0 hit   6104 黑暗符文保卫者#373 Cleave SPLASH(on paladin_prot:1141)
      1931.3 hit   8263 黑暗符文保卫者#375 Cleave SPLASH(on paladin_prot:1141)
   damage in window: SPLASH 黑暗符文保卫者 Cleave 14367 (89%); SPLASH 卡德拉克 Glare of the Tribunal 1774 (11%)
   gap 36.2 yd at 1918 s -> 8.1 at death; closed by the victim +24.8 yd, by the tank +2.2 yd
```

