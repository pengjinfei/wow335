# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/lfull1173

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | lfull1173/realm5 | 963 s (16:03) | rogue_assassination:1163 | pack 627 1xBlistering Steamrager, 2xUnbound Firestorm; HAND EDIT (hol-run-2026-12-12) (fight= V1: the tank fought wherever the pack met it on the top, partly out of sight of the hold 11 yd lower (.raidtest los hold->node 619 false); the priest walked up onto it and two Steam Blasts killed it, hol-run-2026-12-14 b6 realm 7; 28-73 Steam Blast hits on non-tanks a batch. Fought at 1355,-201 on the top, in sight of the hold 23 yd below, beyond the 15 yd of the cone) V2 (b9 realm 6): fight= moved down to node 602 and hold= to node 583 - on the top the melee stood within 19 yd of pack 655's patrol, which opened on them in 8 of 72 runs and killed a rogue left looting there; at 602 they stand 23 yd off it, and 583 sees 602 from 16 yd, beyond the cone. (20 yd) | damage in window: TARGETED 炙热的蒸汽 Steam Blast 12939 (58%); TARGETED 炙热的蒸汽 melee 8296 (37%); TARGETED 炙热的蒸汽 Scald 1041 (5%)<br>gap 11.9 yd at 956 s -> 11.4 at death; closed by the victim +2.9 yd, by the tank +6.0 yd | replay/lfull1173-realm5.html#t=960 ([截图](replay/lfull1173-realm5-960.png)) | 坦克打完往坡下集合点退，跟随规则仍按坦克在坡顶的旧位置算“站到他身后”，已在坡下的盗贼反而上坡，两人擦身而过，先被走近的蒸汽巡逻发现 | 必须修（H5-73，逻辑缺陷）。第 118 轮：坦克正朝队员走回来时，离怪更远的队员原地等他。证据: Playerbots 日志 `formation … behind the leader: next to Blistering Steamrager` 后 `follow - OK` |

## 逐次倒推

### 1. lfull1173/realm5 963 s (16:03) rogue_assassination:1163

```
== rogue_assassination:1163 died at 963.6 s; tank paladin_prot:1161; window 948.6-963.6 s
  948 hp 18524/18524 gap   4.9 | near: 自由的火焰风暴#134@3->paladin_prot:1161, 自由的火焰风暴#133@3->paladin_prot:1161 | tank did: tank assist
  949 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@3->paladin_prot:1161, 自由的火焰风暴#133@3->paladin_prot:1161 | tank did: tank assist
  950 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@3->paladin_prot:1161, 炉渣#298@9->0 | tank did: tank assist
  951 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@3->paladin_prot:1161, 炉渣#298@9->0
  952 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@3->paladin_prot:1161, 炉渣#298@9->0
  953 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@3->paladin_prot:1161, 炉渣#298@9->0
  954 hp 18524/18524 gap   4.9 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@3->paladin_prot:1161, 炉渣#298@9->0
  955 hp 18524/18524 gap   8.3 moved v 3.4 t 0.0 (gap +3.4) | near: 自由的火焰风暴#134@6->paladin_prot:1161
  956 hp 18524/18524 gap  11.9 moved v 3.6 t 0.0 (gap +3.6) | near: 自由的火焰风暴#134@10->paladin_prot:1161
  957 hp 18524/18524 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@10->paladin_prot:1161
  958 hp 18524/18524 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@10->paladin_prot:1161
  959 hp 18524/18524 gap  11.9 moved v 0.0 t 0.0 (gap -0.0)
  960 hp 18524/18524 gap   9.8 moved v 1.0 t 1.2 (gap -2.1)
  961 hp 18524/18524 gap   6.2 moved v 7.3 t 7.5 (gap -12.0) | near: 炉渣#298@7->0 | tank did: dungeon run advance
  962 hp 18524/18524 gap   8.2 moved v 2.4 t 0.0 (gap +2.0) | near: 炉渣#298@7->0
  963 hp 17131/18524 gap  11.4 moved v 4.6 t 0.0 (gap +3.3) | near: 炉渣#298@4->0, 炙热的蒸汽#125@7->rogue_assassination:1163, 炙热的蒸汽#124@8->rogue_assassination:1163
      963.4 hit   4280 炙热的蒸汽#125 melee TARGETED
      963.5 hit   4016 炙热的蒸汽#124 melee TARGETED
      963.5 hit   1041 炙热的蒸汽#124 Scald TARGETED
      963.6 hit   6222 炙热的蒸汽#125 Steam Blast TARGETED
      963.6 hit   6717 炙热的蒸汽#124 Steam Blast TARGETED
   damage in window: TARGETED 炙热的蒸汽 Steam Blast 12939 (58%); TARGETED 炙热的蒸汽 melee 8296 (37%); TARGETED 炙热的蒸汽 Scald 1041 (5%)
   gap 11.9 yd at 956 s -> 11.4 at death; closed by the victim +2.9 yd, by the tank +6.0 yd
```

