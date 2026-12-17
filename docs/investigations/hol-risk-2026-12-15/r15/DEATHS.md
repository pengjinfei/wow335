# 死亡表：../wow335-data/investigations/hol-risk-2026-12-15/r15

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r15/realm1 | 852 s (14:12) | rogue_assassination:1073 | pack 549 1xUnbound Firestorm (18 yd) | damage in window: TARGETED 炙热的蒸汽 Steam Blast 13181 (65%); TARGETED 炙热的蒸汽 melee 4093 (20%); TARGETED 炙热的蒸汽 Scald 2962 (15%)<br>gap 23.9 yd at 852 s -> 23.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/r15-realm1.html#t=849 (截图（本机 `replay/r15-realm1-849.png`）) | 849 秒回放显示坦克、盗贼在坡上，两只火元素将死，126953 未接。849.205 秒坦克向原集合点回撤，盗贼脱战后成功执行 follow。850.393 到 851.393 秒坦克 y 从 -204.67 到 -211.49，盗贼从 -204.18 到 -199.84，走向巡逻。851.119 秒两只巡逻同时锁盗贼，早于坦克拾取与盗贼重新近战。 | 852.061 秒近战和滚烫 4093、2962，852.337 秒双蒸汽冲击 6602、6579，合计 20236 超过满血 18524。分批补拉返程队员仍在跟随，拟在已经走过、附近有巡逻的原集合点同步重聚。验收反向位移、巡逻非坦先接、混战和到位超时。 |

## 逐次倒推

### 1. r15/realm1 852 s (14:12) rogue_assassination:1073

```
== rogue_assassination:1073 died at 852.3 s; tank paladin_prot:1071; window 837.3-852.3 s
  837 hp 18524/18524 gap   3.8 | near: 自由的火焰风暴#134@2->paladin_prot:1071, 自由的火焰风暴#133@4->paladin_prot:1071, 炉渣#302@10->0
  838 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 自由的火焰风暴#133@4->paladin_prot:1071, 炉渣#302@8->0 | tank did: hammer of the righteous
  839 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 自由的火焰风暴#133@4->paladin_prot:1071, 炉渣#302@8->0
  840 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 自由的火焰风暴#133@4->paladin_prot:1071, 炉渣#302@8->0
  841 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 自由的火焰风暴#133@4->paladin_prot:1071, 炉渣#302@8->0
  842 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 自由的火焰风暴#133@4->paladin_prot:1071, 炉渣#302@8->0
  843 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 自由的火焰风暴#133@4->paladin_prot:1071, 炉渣#302@8->0 | tank did: hammer of wrath
  844 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 炉渣#302@8->0
  845 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 炉渣#302@8->0
  846 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 炉渣#302@9->0
  847 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 炉渣#302@9->0
  848 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#134@2->paladin_prot:1071, 炉渣#302@9->0
  849 hp 18524/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 炉渣#302@9->0 | tank did: dungeon run advance
  850 hp 18524/18524 gap   1.5 moved v 2.0 t 1.9 (gap -3.3) | near: 炉渣#302@7->0 | tank did: dungeon run advance
  851 hp 18524/18524 gap  11.7 moved v 4.3 t 7.1 (gap +9.4) | near: 炉渣#302@3->0 | tank did: loot
  852 hp     0/16384 gap  23.9 moved v 6.8 t 7.1 (gap +12.7) | near: 炉渣#302@4->0, 炙热的蒸汽#125@4->0, 炙热的蒸汽#124@6->0
      852.1 hit   4093 炙热的蒸汽#125 melee TARGETED
      852.1 hit   2962 炙热的蒸汽#125 Scald TARGETED
      852.3 hit   6602 炙热的蒸汽#125 Steam Blast TARGETED
      852.3 hit   6579 炙热的蒸汽#124 Steam Blast TARGETED
   damage in window: TARGETED 炙热的蒸汽 Steam Blast 13181 (65%); TARGETED 炙热的蒸汽 melee 4093 (20%); TARGETED 炙热的蒸汽 Scald 2962 (15%)
   gap 23.9 yd at 852 s -> 23.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```
