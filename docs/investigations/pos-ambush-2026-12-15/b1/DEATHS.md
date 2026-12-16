# 死亡表：docs/investigations/pos-ambush-2026-12-15/b1

8 场，3 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | b1/realm8 | 1262 s (21:02) | shaman_elemental:1135 | pack 844 1xPlagueborn Horror (16 yd) | damage in window: SPLASH 爆裂之珠 Explosive Barrage 17460 (100%)<br>gap 33.9 yd at 1254 s -> 13.2 at death; closed by the victim +1.8 yd, by the tank +19.7 yd | replay/b1-realm8.html#t=1259 (数据目录截图 `replay/b1-realm8-1259.png`) | 1252.6 萨满朝 45° 躲球进入方楼，连续 3×5820 | C 全员优先选球外且距楼中心至少 7 码的落点 |
| 2 | b1/realm8 | 1264 s (21:04) | shaman_elemental:1135 | pack 844 1xPlagueborn Horror (16 yd) | damage in window: SPLASH 爆裂之珠 Explosive Barrage 23460 (100%)<br>gap 33.9 yd at 1254 s -> 15.7 at death; closed by the victim +1.8 yd, by the tank +17.2 yd | replay/b1-realm8.html#t=1261 (数据目录截图 `replay/b1-realm8-1261.png`) | 1263.736 原地复生，1264.598 仍在楼内，2829 血又吃 6000 | 同一入楼路径导致复死，C 从首次选点拦截，保留复生逻辑 |
| 3 | b1/realm8 | 2489 s (41:29) | rogue_assassination:1133 | pack 1376 2xFallen Warrior, 1xWrathbone Skeleton. The shaman followed past the tank on the second pull and both Warriors killed it (pos-ambush a1 r2). (15 yd) | damage in window: TARGETED 被打扰的冰川幽魂 melee 28209 (96%); SPLASH 被打扰的冰川幽魂 Avalanche 1084 (4%)<br>gap 30.2 yd at 2483 s -> 7.6 at death; closed by the victim +7.1 yd, by the tank +15.4 yd | replay/b1-realm8.html#t=2486 (数据目录截图 `replay/b1-realm8-2486.png`) | 2480.370 坦克引 201998 后回退到 1343，盗贼已接战，2484.370 仇恨反超后吃 28209 普攻和 1084 雪崩 | C 给 1397 的 fight 指定实测清算位置，避免回退 20 码 |

## 逐次倒推

### 1. b1/realm8 1262 s (21:02) shaman_elemental:1135

```
== shaman_elemental:1135 died at 1262.6 s; tank paladin_prot:1131; window 1247.6-1262.6 s
 1247 hp 16289/16289 gap  28.7 | near: 爆裂之珠#406@7->0 | tank did: ick and krick
 1248 hp 16289/16289 gap  28.7 moved v 0.0 t 0.0 (gap -0.0)
 1249 hp 16289/16289 gap  28.7 moved v 0.0 t 0.0 (gap -0.0)
 1250 hp 16289/16289 gap  28.7 moved v 0.0 t 0.0 (gap -0.0)
 1251 hp 16289/16289 gap  28.7 moved v 0.0 t 0.0 (gap -0.0)
 1252 hp 16289/16289 gap  28.7 moved v 0.0 t 0.0 (gap -0.0)
 1253 hp 16289/16289 gap  33.4 moved v 6.9 t 6.2 (gap +3.5) | near: 爆裂之珠#411@7->0
 1254 hp 16289/16289 gap  33.9 moved v 0.1 t 0.8 (gap +0.5) | near: 爆裂之珠#411@7->0
 1255 hp 16289/16289 gap  26.4 moved v 2.9 t 5.9 (gap -7.6) | near: 爆裂之珠#416@3->0, 爆裂之珠#411@6->0
 1256 hp 16289/16289 gap  25.5 moved v 2.9 t 1.1 (gap -1.0) | near: 爆裂之珠#416@5->0, 爆裂之珠#411@9->0
 1257 hp 16289/16289 gap  21.8 moved v 2.5 t 5.6 (gap -4.1) | near: 爆裂之珠#421@3->0, 爆裂之珠#416@3->0, 爆裂之珠#411@7->0
 1258 hp 16289/16289 gap  21.0 moved v 0.3 t 1.4 (gap -0.8) | near: 爆裂之珠#421@3->0, 爆裂之珠#416@3->0, 爆裂之珠#411@7->0
      1258.6 hit   5820 爆裂之珠#416 Explosive Barrage SPLASH(on 0)
 1259 hp 10469/16289 gap  17.5 moved v 2.0 t 7.0 (gap -2.9) | near: 爆裂之珠#421@1->0, 爆裂之珠#426@1->0, 爆裂之珠#416@5->0, 爆裂之珠#411@9->0
 1260 hp 10469/16289 gap  19.7 moved v 4.2 t 0.0 (gap +2.2) | near: 爆裂之珠#426@3->0, 爆裂之珠#416@3->0, 爆裂之珠#411@5->0, 爆裂之珠#421@5->0, 爆裂之珠#429@7->0
      1260.6 hit   5820 爆裂之珠#421 Explosive Barrage SPLASH(on 0)
 1261 hp  4649/16289 gap  10.9 moved v 6.1 t 6.8 (gap -9.6) | near: 爆裂之珠#421@1->0, 爆裂之珠#426@3->0, 爆裂之珠#431@5->0, 爆裂之珠#416@6->0, 爆裂之珠#433@8->0
 1262 hp  4649/16289 gap  13.2 moved v 6.7 t 0.2 (gap +2.3) | near: 爆裂之珠#431@1->0, 爆裂之珠#416@3->0, 爆裂之珠#426@4->0, 爆裂之珠#421@6->0, 爆裂之珠#429@7->0
      1262.6 hit   5820 爆裂之珠#426 Explosive Barrage SPLASH(on 0)
   damage in window: SPLASH 爆裂之珠 Explosive Barrage 17460 (100%)
   gap 33.9 yd at 1254 s -> 13.2 at death; closed by the victim +1.8 yd, by the tank +19.7 yd
```

### 2. b1/realm8 1264 s (21:04) shaman_elemental:1135

```
== shaman_elemental:1135 died at 1264.6 s; tank paladin_prot:1131; window 1249.6-1264.6 s
 1249 hp 16289/16289 gap  28.7
 1250 hp 16289/16289 gap  28.7 moved v 0.0 t 0.0 (gap -0.0)
 1251 hp 16289/16289 gap  28.7 moved v 0.0 t 0.0 (gap -0.0)
 1252 hp 16289/16289 gap  28.7 moved v 0.0 t 0.0 (gap -0.0)
 1253 hp 16289/16289 gap  33.4 moved v 6.9 t 6.2 (gap +3.5) | near: 爆裂之珠#411@7->0
 1254 hp 16289/16289 gap  33.9 moved v 0.1 t 0.8 (gap +0.5) | near: 爆裂之珠#411@7->0
 1255 hp 16289/16289 gap  26.4 moved v 2.9 t 5.9 (gap -7.6) | near: 爆裂之珠#416@3->0, 爆裂之珠#411@6->0
 1256 hp 16289/16289 gap  25.5 moved v 2.9 t 1.1 (gap -1.0) | near: 爆裂之珠#416@5->0, 爆裂之珠#411@9->0
 1257 hp 16289/16289 gap  21.8 moved v 2.5 t 5.6 (gap -4.1) | near: 爆裂之珠#421@3->0, 爆裂之珠#416@3->0, 爆裂之珠#411@7->0
 1258 hp 16289/16289 gap  21.0 moved v 0.3 t 1.4 (gap -0.8) | near: 爆裂之珠#421@3->0, 爆裂之珠#416@3->0, 爆裂之珠#411@7->0
      1258.6 hit   5820 爆裂之珠#416 Explosive Barrage SPLASH(on 0)
 1259 hp 10469/16289 gap  17.5 moved v 2.0 t 7.0 (gap -2.9) | near: 爆裂之珠#421@1->0, 爆裂之珠#426@1->0, 爆裂之珠#416@5->0, 爆裂之珠#411@9->0
 1260 hp 10469/16289 gap  19.7 moved v 4.2 t 0.0 (gap +2.2) | near: 爆裂之珠#426@3->0, 爆裂之珠#416@3->0, 爆裂之珠#411@5->0, 爆裂之珠#421@5->0, 爆裂之珠#429@7->0
      1260.6 hit   5820 爆裂之珠#421 Explosive Barrage SPLASH(on 0)
 1261 hp  4649/16289 gap  10.9 moved v 6.1 t 6.8 (gap -9.6) | near: 爆裂之珠#421@1->0, 爆裂之珠#426@3->0, 爆裂之珠#431@5->0, 爆裂之珠#416@6->0, 爆裂之珠#433@8->0
 1262 hp  4649/16289 gap  13.2 moved v 6.7 t 0.2 (gap +2.3) | near: 爆裂之珠#431@1->0, 爆裂之珠#416@3->0, 爆裂之珠#426@4->0, 爆裂之珠#421@6->0, 爆裂之珠#429@7->0
      1262.6 hit   5820 爆裂之珠#426 Explosive Barrage SPLASH(on 0)
 1263 hp     0/14149 gap  15.5 moved v 0.0 t 6.5 (gap +2.3) | near: 爆裂之珠#436@0->0, 爆裂之珠#431@1->0, 爆裂之珠#426@4->0, 爆裂之珠#421@6->0, 爆裂之珠#429@7->0
 1264 hp  2829/14149 gap  15.7 moved v 0.0 t 0.5 (gap +0.2) | near: 爆裂之珠#436@0->0, 爆裂之珠#431@1->0, 爆裂之珠#426@4->0, 爆裂之珠#421@6->0, 爆裂之珠#429@7->0
      1264.6 hit   6000 爆裂之珠#431 Explosive Barrage SPLASH(on 0)
   damage in window: SPLASH 爆裂之珠 Explosive Barrage 23460 (100%)
   gap 33.9 yd at 1254 s -> 15.7 at death; closed by the victim +1.8 yd, by the tank +17.2 yd
```

### 3. b1/realm8 2489 s (41:29) rogue_assassination:1133

```
== rogue_assassination:1133 died at 2489.3 s; tank paladin_prot:1131; window 2474.3-2489.3 s
 2474 hp 18524/18524 gap   4.7 | near: 阵亡的战士#72@3->paladin_prot:1131, 阵亡的战士#47@4->paladin_prot:1131 | tank did: tank assist
 2475 hp 18524/18524 gap   4.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#72@3->paladin_prot:1131, 阵亡的战士#47@4->paladin_prot:1131
 2476 hp 18524/18524 gap   4.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#72@3->paladin_prot:1131 | tank did: drop target
 2477 hp 18524/18524 gap   4.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: collapsing icicle, dungeon run advance
 2478 hp 18524/18524 gap   4.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: drop target
 2479 hp 18524/18524 gap   4.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: pull start
 2480 hp 17440/18524 gap   4.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: return to pull position
      2480.3 hit   1084 被打扰的冰川幽魂#46 Avalanche SPLASH(on 0)
 2481 hp 17440/18524 gap   8.3 moved v 5.0 t 7.9 (gap -5.8)
 2482 hp 17440/18524 gap  23.0 moved v 6.8 t 7.9 (gap +14.7) | near: 被打扰的冰川幽魂#46@3->paladin_prot:1131
 2483 hp 17440/18524 gap  30.2 moved v 0.2 t 7.6 (gap +7.3) | near: 被打扰的冰川幽魂#46@6->paladin_prot:1131
 2484 hp 17440/18524 gap  23.6 moved v 6.9 t 0.3 (gap -6.6) | near: 被打扰的冰川幽魂#46@3->paladin_prot:1131, 塌落的冰锥#802@10->0 | tank did: holy shield
 2485 hp 11292/18524 gap  17.1 moved v 1.5 t 6.6 (gap -6.4) | near: 被打扰的冰川幽魂#46@5->rogue_assassination:1133
      2485.3 hit   9296 被打扰的冰川幽魂#46 melee TARGETED
 2486 hp 13227/18524 gap  12.9 moved v 0.6 t 4.1 (gap -4.3) | near: 被打扰的冰川幽魂#46@3->rogue_assassination:1133 | tank did: collapsing icicle
 2487 hp 15086/18524 gap  12.9 moved v 0.0 t 0.3 (gap +0.0) | near: 被打扰的冰川幽魂#46@3->rogue_assassination:1133 | tank did: collapsing icicle
      2487.3 hit   1289 被打扰的冰川幽魂#46 melee TARGETED
 2488 hp 15086/18524 gap  12.8 moved v 0.0 t 0.1 (gap -0.1) | near: 被打扰的冰川幽魂#46@3->rogue_assassination:1133
 2489 hp     0/16384 gap   7.6 moved v 0.0 t 7.1 (gap -5.2) | near: 被打扰的冰川幽魂#46@3->mage_fire:1134
      2489.3 hit  17624 被打扰的冰川幽魂#46 melee TARGETED
   damage in window: TARGETED 被打扰的冰川幽魂 melee 28209 (96%); SPLASH 被打扰的冰川幽魂 Avalanche 1084 (4%)
   gap 30.2 yd at 2483 s -> 7.6 at death; closed by the victim +7.1 yd, by the tank +15.4 yd
```
