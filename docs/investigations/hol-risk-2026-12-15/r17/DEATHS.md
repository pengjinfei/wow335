# 死亡表：../wow335-data/investigations/hol-risk-2026-12-15/r17

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r17/realm8 | 1351 s (22:31) | shaman_elemental:1075 | pack 1071 1xStorming Vortex, 2xStormfury Revenant (20 yd) | damage in window: SPLASH 艾欧纳尔的火花 Arcing Burn 18493 (100%)<br>gap 59.0 yd at 1351 s -> 59.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/r17-realm8.html#t=1348 (截图（本机 `replay/r17-realm8-1348.png`）) | 回放 1348 秒，法萨挤在侧廊，治疗在楼梯另一侧。1336–1337 秒两人间距从 4.6 降到 1.0 码，连续 14 帧小于 3 码。1349 秒萨满离治疗 53 码。柱侧无直通地面，近点也会被墙挡。 | 全阶段萨满首目标 8 次 8977，续跳 9 次 10574，死亡表仅计末段。近火花时同向躲进治疗不可见的侧廊，按实际地面复核安全步的治疗视线，并在原英雄艾欧纳检查点先验证。 |

## 逐次倒推

### 1. r17/realm8 1351 s (22:31) shaman_elemental:1075

```
== shaman_elemental:1075 died at 1351.8 s; tank paladin_prot:1071; window 1336.8-1351.8 s
 1336 hp 17239/17239 gap  31.4 | tank did: disperse position
 1337 hp 17239/17239 gap  37.8 moved v 7.6 t 7.3 (gap +7.6)
 1338 hp 17239/17239 gap  45.7 moved v 6.5 t 8.0 (gap +8.8)
 1339 hp 17239/17239 gap  50.5 moved v 3.6 t 2.4 (gap +4.8)
 1340 hp 17239/17239 gap  54.4 moved v 7.0 t 0.0 (gap +3.9) | near: 艾欧纳尔的火花#356@9->0
 1341 hp 16233/17239 gap  50.5 moved v 7.1 t 0.0 (gap -3.9) | near: 艾欧纳尔的火花#356@4->0
      1341.8 hit   1006 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1342 hp 15166/17239 gap  52.4 moved v 1.9 t 0.0 (gap +1.9) | near: 艾欧纳尔的火花#356@1->0
      1342.8 hit   1067 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1343 hp 14056/17239 gap  56.4 moved v 5.0 t 0.0 (gap +4.0) | near: 艾欧纳尔的火花#356@0->0
      1343.8 hit   1110 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1344 hp 13052/17239 gap  50.4 moved v 7.5 t 0.0 (gap -6.1) | near: 艾欧纳尔的火花#356@3->0
      1344.8 hit   1004 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1345 hp 11904/17239 gap  47.7 moved v 5.2 t 0.0 (gap -2.7) | near: 艾欧纳尔的火花#356@2->0, 艾欧纳尔的火花#352@8->0
      1345.8 hit   1148 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1346 hp  9688/17239 gap  45.8 moved v 3.3 t 0.0 (gap -1.9) | near: 艾欧纳尔的火花#356@1->0, 艾欧纳尔的火花#352@1->0
      1346.8 hit   1094 艾欧纳尔的火花#352 Arcing Burn SPLASH(on 0)
      1346.8 hit   1122 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1347 hp  7428/17239 gap  46.9 moved v 6.1 t 0.0 (gap +1.1) | near: 艾欧纳尔的火花#356@2->0, 艾欧纳尔的火花#352@3->0
      1347.8 hit   1087 艾欧纳尔的火花#352 Arcing Burn SPLASH(on 0)
      1347.8 hit   1173 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1348 hp  5034/17239 gap  52.1 moved v 6.1 t 0.0 (gap +5.3) | near: 艾欧纳尔的火花#356@3->0, 艾欧纳尔的火花#352@3->0, 艾欧纳尔的火花#353@10->0
      1348.8 hit   1204 艾欧纳尔的火花#352 Arcing Burn SPLASH(on 0)
      1348.8 hit   1190 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1349 hp  2602/17239 gap  54.0 moved v 1.3 t 1.4 (gap +1.9) | near: 艾欧纳尔的火花#356@0->0, 艾欧纳尔的火花#353@6->0, 艾欧纳尔的火花#352@7->0 | tank did: disperse position
      1349.8 hit   1243 艾欧纳尔的火花#353 Arcing Burn SPLASH(on 0)
      1349.8 hit   1189 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1350 hp  1088/17239 gap  52.5 moved v 7.4 t 8.1 (gap -1.1) | near: 艾欧纳尔的火花#356@3->0, 艾欧纳尔的火花#353@3->0, 艾欧纳尔的火花#352@10->0
      1350.8 hit   1316 艾欧纳尔的火花#353 Arcing Burn SPLASH(on 0)
      1350.8 hit   1231 艾欧纳尔的火花#356 Arcing Burn SPLASH(on 0)
 1351 hp     0/14149 gap  59.0 moved v 7.0 t 0.5 (gap +6.5) | near: 艾欧纳尔的火花#356@4->0, 艾欧纳尔的火花#353@4->0
      1351.8 hit   1309 艾欧纳尔的火花#353 Arcing Burn SPLASH(on 0)
   damage in window: SPLASH 艾欧纳尔的火花 Arcing Burn 18493 (100%)
   gap 59.0 yd at 1351 s -> 59.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```
