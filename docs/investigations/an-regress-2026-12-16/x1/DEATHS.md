# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/../wow335-data/investigations/an-regress-2026-12-16/x1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | x1/realm4 | 2264 s (37:44) | rogue_assassination:1133 | pack 1376 2xFallen Warrior, 1xWrathbone Skeleton. The shaman followed past the tank on the second pull and both Warriors killed it (pos-ambush a1 r2). (13 yd) | damage in window: TARGETED 阵亡的战士 melee 18871 (100%)<br>gap 17.8 yd at 2256 s -> 12.4 at death; closed by the victim -1.6 yd, by the tank +7.1 yd | replay/x1-realm4.html#t=2261 ([截图](replay/x1-realm4-2261.png)) | 2254 秒坦克往回集合，盗贼 follow 冲向刚才的坦克位置。2255.356 两名战士都先盯盗贼，牧师至死亡都未进战，五刀合计 18871。 | 同组在 PoS d1/5 和最终批均有非坦首接。Playerbots 609493 行 item 46 moved=true，609528 行盗贼 follow 成功。本次只改 moved=false，未走该分支。保留矿坑 1376 转场和脱战救援问题，AN 不改矿坑。 |

## 逐次倒推

### 1. x1/realm4 2264 s (37:44) rogue_assassination:1133

```
== rogue_assassination:1133 died at 2264.6 s; tank paladin_prot:1131; window 2249.6-2264.6 s
 2249 hp 18524/18524 gap   4.9 | near: 怒骨骷髅#56@4->paladin_prot:1131
 2250 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨骷髅#56@4->paladin_prot:1131 | tank did: shield of righteousness
 2251 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨骷髅#56@4->paladin_prot:1131
 2252 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨骷髅#56@4->paladin_prot:1131
 2253 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: hammer of wrath
 2254 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
 2255 hp 18524/18524 gap   9.5 moved v 6.7 t 7.8 (gap -4.6) | tank did: dungeon run advance
 2256 hp 14911/18524 gap  17.8 moved v 5.1 t 3.4 (gap +8.4) | near: 阵亡的战士#72@4->rogue_assassination:1133, 塌落的冰锥#724@8->0, 阵亡的战士#47@8->rogue_assassination:1133 | tank did: drop target
      2256.3 hit   3613 阵亡的战士#72 melee TARGETED
      2256.5 hit   3465 阵亡的战士#47 melee TARGETED
 2257 hp 11446/18524 gap  16.2 moved v 3.2 t 3.4 (gap -1.8) | near: 阵亡的战士#72@1->rogue_assassination:1133, 阵亡的战士#47@3->rogue_assassination:1133 | tank did: holy shield
 2258 hp 11446/18524 gap  12.5 moved v 0.0 t 4.0 (gap -3.7) | near: 阵亡的战士#47@1->rogue_assassination:1133, 阵亡的战士#72@1->rogue_assassination:1133 | tank did: collapsing icicle
      2258.5 hit   4062 阵亡的战士#47 melee TARGETED
 2259 hp  7384/18524 gap  14.1 moved v 0.0 t 2.0 (gap +1.6) | near: 阵亡的战士#47@1->rogue_assassination:1133, 阵亡的战士#72@1->rogue_assassination:1133
 2260 hp  3392/18524 gap  13.7 moved v 0.0 t 0.5 (gap -0.4) | near: 阵亡的战士#47@1->rogue_assassination:1133, 阵亡的战士#72@1->rogue_assassination:1133 | tank did: tank assist
      2260.3 hit   3992 阵亡的战士#72 melee TARGETED
 2261 hp  3392/18524 gap  14.1 moved v 0.0 t 0.7 (gap +0.4) | near: 阵亡的战士#47@1->rogue_assassination:1133, 阵亡的战士#72@1->rogue_assassination:1133 | tank did: collapsing icicle
 2262 hp  3392/18524 gap  11.6 moved v 0.0 t 2.9 (gap -2.5) | near: 阵亡的战士#47@1->rogue_assassination:1133, 阵亡的战士#72@1->rogue_assassination:1133
 2263 hp  3392/18524 gap  12.4 moved v 0.0 t 0.7 (gap +0.7) | near: 阵亡的战士#47@1->rogue_assassination:1133, 阵亡的战士#72@1->rogue_assassination:1133 | tank did: collapsing icicle
 2264 hp  3392/18524 gap  12.4 moved v 0.0 t 0.2 (gap +0.1) | near: 阵亡的战士#47@1->rogue_assassination:1133, 阵亡的战士#72@1->rogue_assassination:1133
      2264.6 hit   3739 阵亡的战士#47 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 18871 (100%)
   gap 17.8 yd at 2256 s -> 12.4 at death; closed by the victim -1.6 yd, by the tank +7.1 yd
```

