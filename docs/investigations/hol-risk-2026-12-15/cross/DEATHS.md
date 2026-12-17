# 死亡表：../wow335-data/investigations/hol-risk-2026-12-15/cross

3 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | cross/realm3 | 2442 s (40:42) | rogue_assassination:1118 | pack 1397 1xDisturbed Glacial Revenant (15 yd) | damage in window: TARGETED 被打扰的冰川幽魂 melee 18081 (94%); SPLASH 被打扰的冰川幽魂 Avalanche 1169 (6%)<br>gap 17.7 yd at 2441 s -> 16.9 at death; closed by the victim +0.0 yd, by the tank +0.8 yd | replay/cross-realm3.html#t=2439 (截图（本机 `replay/cross-realm3-2439.png`）) | 回放 2439 秒，坦克执行 collapsing icicle 躲冰锥。2438.206→2439.207 秒盗贼 y 由 -109.46 前进至 -102.82，坦克由 -110.11 退至 -112.49。2439.408 秒 201998 距盗贼 15.19 码先锁盗贼，早于其 2440.262 秒出手。 | 雪崩 1169 加两次近战 8210、9871，合计 19250 超过满血 18524。坦克尚未接稳，二人间距接近 17 码。矿坑单独复核躲冰时近战越过坦克及脱险后重新集合，不能阻断躲冰。1397 单怪不适用新计时，1441、1586 尚未到，全场未重计。 |

## 逐次倒推

### 1. cross/realm3 2442 s (40:42) rogue_assassination:1118

```
== rogue_assassination:1118 died at 2442.6 s; tank paladin_prot:1116; window 2427.6-2442.6 s
 2427 hp 18524/18524 gap   2.6 | near: 阵亡的战士#72@2->paladin_prot:1116
 2428 hp 18524/18524 gap   3.0 moved v 1.7 t 0.0 (gap +0.3) | near: 阵亡的战士#72@1->paladin_prot:1116
 2429 hp 18524/18524 gap   3.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#72@1->paladin_prot:1116 | tank did: shield of righteousness
 2430 hp 18524/18524 gap   3.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#72@1->paladin_prot:1116
 2431 hp 18524/18524 gap   3.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#72@1->paladin_prot:1116
 2432 hp 18524/18524 gap   3.0 moved v 0.0 t 0.0 (gap -0.0)
 2433 hp 18524/18524 gap   3.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: collapsing icicle
 2434 hp 18524/18524 gap   1.0 moved v 6.0 t 3.0 (gap +3.3) | tank did: collapsing icicle, dungeon run advance
 2435 hp 18524/18524 gap   6.4 moved v 0.0 t 5.9 (gap +5.4) | tank did: collapsing icicle
 2436 hp 18524/18524 gap   9.1 moved v 5.4 t 7.8 (gap +2.2) | near: 塌落的冰锥#769@6->0 | tank did: dungeon run advance
 2437 hp 18524/18524 gap   6.6 moved v 6.6 t 4.6 (gap -2.6) | near: 塌落的冰锥#769@8->0 | tank did: collapsing icicle
 2438 hp 18524/18524 gap   4.7 moved v 5.1 t 3.3 (gap -2.5) | near: 塌落的冰锥#775@8->0 | tank did: collapsing icicle
 2439 hp 18524/18524 gap   9.7 moved v 7.0 t 3.5 (gap +2.0) | near: 塌落的冰锥#775@3->0 | tank did: drop target
      2439.4 hit   1169 被打扰的冰川幽魂#46 Avalanche SPLASH(on 0)
 2440 hp 17355/18524 gap  16.1 moved v 8.0 t 5.8 (gap +7.1) | near: 塌落的冰锥#775@9->0 | tank did: tank assist
      2440.6 hit   8210 被打扰的冰川幽魂#46 melee TARGETED
 2441 hp  9145/18524 gap  17.7 moved v 2.2 t 0.0 (gap +1.7) | near: 被打扰的冰川幽魂#46@2->rogue_assassination:1118, 塌落的冰锥#775@10->0
 2442 hp  9145/18524 gap  16.9 moved v 0.0 t 1.7 (gap -0.8) | near: 被打扰的冰川幽魂#46@3->rogue_assassination:1118, 塌落的冰锥#775@10->0
      2442.6 hit   9871 被打扰的冰川幽魂#46 melee TARGETED
   damage in window: TARGETED 被打扰的冰川幽魂 melee 18081 (94%); SPLASH 被打扰的冰川幽魂 Avalanche 1169 (6%)
   gap 17.7 yd at 2441 s -> 16.9 at death; closed by the victim +0.0 yd, by the tank +0.8 yd
```
