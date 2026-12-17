# 死亡表：../wow335-data/investigations/hol-risk-2026-12-15/r23

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r23/realm4 | 907 s (15:07) | rogue_assassination:1073 | pack 627 1xBlistering Steamrager, 2xUnbound Firestorm; HAND EDIT (hol-run-2026-12-12) (fight= V1: the tank fought wherever the pack met it on the top, partly out of sight of the hold 11 yd lower (.raidtest los hold->node 619 false); the priest walked up onto it and two Steam Blasts killed it, hol-run-2026-12-14 b6 realm 7; 28-73 Steam Blast hits on non-tanks a batch. Fought at 1355,-201 on the top, in sight of the hold 23 yd below, beyond the 15 yd of the cone) V2 (b9 realm 6): fight= moved down to node 602 and hold= to node 583 - on the top the melee stood within 19 yd of pack 655's patrol, which opened on them in 8 of 72 runs and killed a rogue left looting there; at 602 they stand 23 yd off it, and 583 sees 602 from 16 yd, beyond the cone. (17 yd) | damage in window: TARGETED 炙热的蒸汽 Steam Blast 13944 (74%); TARGETED 炙热的蒸汽 melee 4848 (26%)<br>gap 14.3 yd at 895 s -> 10.5 at death; closed by the victim +4.2 yd, by the tank -0.6 yd | replay/r23-realm4.html#t=904 (截图（本机 `replay/r23-realm4-904.png`）) | 904 秒回放中盗贼满血，近战全在坡顶。第二拉火元素读 59182，接战 4427 ms 时距离 14.3 就按 not-coming 结束。坦克六次 reach melee，接战处从 y=-210 上到 -193。脱战转 655，领队先走，盗贼在 -197 拾取，两只巡逻 906.447 秒同时锁盗贼。 | 907.593–907.666 秒 4848+7606+6338=18792，满血 18524。第一次返程已触发同步集合，死亡发生在第二拉结束换组时。核对坡沿视线，让施法怪被迫走下坡，复测近战结束位置和巡逻接敌，保留拾取规则。 |
| 2 | r23/realm5 | 1651 s (27:31) | shaman_elemental:1075 | pack 1143 1xStormforged Construct; V5 (hol-run-2026-12-14 b14 realms 5 and 7): fought where it stands, 7-11 yd from the pull spot of 1160, the group then drank there, inside the aggro of the 1160 Vanguard patrol's south end; both Vanguards opened with Poison Tipped Spear on a member, dead in 1 s. Pulled from 1072,-232 back to the 1160 hold (.raidtest los from->both Constructs true, hold->from true), the fight and the rest are 48 yd off the patrol. (8 yd) | damage in window: DOT 泰坦神铁先锋 Poison Tipped Spear 21409 (100%)<br>gap 29.1 yd at 1636 s -> 1.7 at death; closed by the victim +27.4 yd, by the tank -1.0 yd | replay/r23-realm5.html#t=1648 (截图（本机 `replay/r23-realm5-1648.png`）) | 1648 秒回放坦克原地 pull start，队友已 follow。实际是 1160。坦克在 (1070,-216) 等先锋，萨满从 1646 秒集合点 (1072,-245) 跑向坦克。1650.389 和 1651.238 秒两只先锋都先锁萨满，pull end 为 other-victim。 | 59178 两次双段，746 ms 内共 21409，超过 17239。当前 1160 没有 stay，发起 Pull 即解除集合。验证原集合点视线后沿用已有留队命令，观察首次目标、治疗距离和坦克回程。 |

## 逐次倒推

### 1. r23/realm4 907 s (15:07) rogue_assassination:1073

```
== rogue_assassination:1073 died at 907.7 s; tank paladin_prot:1071; window 892.7-907.7 s
  892 hp 18524/18524 gap   5.8 | near: 自由的火焰风暴#133@3->paladin_prot:1071, 炙热的蒸汽#123@3->paladin_prot:1071, 炉渣#312@5->0
  893 hp 18524/18524 gap   5.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#133@3->paladin_prot:1071, 炙热的蒸汽#123@3->paladin_prot:1071, 炉渣#312@8->0
  894 hp 18524/18524 gap   5.8 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#133@3->paladin_prot:1071, 炙热的蒸汽#123@3->paladin_prot:1071, 炉渣#312@8->0
  895 hp 18524/18524 gap  14.3 moved v 0.0 t 8.5 (gap +8.5) | near: 自由的火焰风暴#133@3->paladin_prot:1071, 炉渣#312@6->0, 炙热的蒸汽#123@8->paladin_prot:1071
  896 hp 18524/18524 gap  10.7 moved v 0.0 t 3.5 (gap -3.5) | near: 自由的火焰风暴#133@3->paladin_prot:1071, 炉渣#312@7->0
  897 hp 18524/18524 gap  10.7 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#133@3->paladin_prot:1071, 炉渣#312@8->0, 炙热的蒸汽#123@10->paladin_prot:1071
  898 hp 18524/18524 gap  10.7 moved v 0.0 t 0.0 (gap -0.0) | near: 自由的火焰风暴#133@3->paladin_prot:1071, 炙热的蒸汽#123@8->paladin_prot:1071, 炉渣#312@10->0
  899 hp 18524/18524 gap   8.0 moved v 2.7 t 0.0 (gap -2.7) | near: 自由的火焰风暴#133@3->paladin_prot:1071, 炙热的蒸汽#123@6->paladin_prot:1071
  900 hp 18524/18524 gap   4.6 moved v 2.7 t 0.7 (gap -3.4) | near: 自由的火焰风暴#133@2->paladin_prot:1071, 炙热的蒸汽#123@3->paladin_prot:1071
  901 hp 18524/18524 gap   4.6 moved v 0.0 t 0.0 (gap -0.0) | near: 炙热的蒸汽#123@3->paladin_prot:1071
  902 hp 18524/18524 gap   4.6 moved v 0.0 t 0.0 (gap -0.0) | near: 炙热的蒸汽#123@3->paladin_prot:1071
  903 hp 18524/18524 gap   4.6 moved v 0.0 t 0.0 (gap -0.0) | near: 炙热的蒸汽#123@3->paladin_prot:1071 | tank did: shield of righteousness
  904 hp 18524/18524 gap   4.6 moved v 0.0 t 0.0 (gap -0.0) | near: 炉渣#312@10->0 | tank did: dungeon run release group
  905 hp 18524/18524 gap   0.8 moved v 0.0 t 3.9 (gap -3.8) | tank did: dungeon run advance
  906 hp 18524/18524 gap   7.4 moved v 0.0 t 8.1 (gap +6.6) | tank did: loot
  907 hp 18524/18524 gap  10.5 moved v 4.5 t 2.0 (gap +3.2) | near: 炙热的蒸汽#125@9->rogue_assassination:1073, 炉渣#312@10->0 | tank did: drop target
      907.6 hit   4848 炙热的蒸汽#125 melee TARGETED
      907.7 hit   7606 炙热的蒸汽#124 Steam Blast TARGETED
      907.7 hit   6338 炙热的蒸汽#125 Steam Blast TARGETED
   damage in window: TARGETED 炙热的蒸汽 Steam Blast 13944 (74%); TARGETED 炙热的蒸汽 melee 4848 (26%)
   gap 14.3 yd at 895 s -> 10.5 at death; closed by the victim +4.2 yd, by the tank -0.6 yd
```

### 2. r23/realm5 1651 s (27:31) shaman_elemental:1075

```
== shaman_elemental:1075 died at 1651.9 s; tank paladin_prot:1071; window 1636.9-1651.9 s
 1636 hp 17239/17239 gap  29.1
 1637 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0)
 1638 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0)
 1639 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0)
 1640 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0)
 1641 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0)
 1642 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0)
 1643 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0)
 1644 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0)
 1645 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0)
 1646 hp 17239/17239 gap  29.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: drop target
 1647 hp 17239/17239 gap  24.6 moved v 4.5 t 0.0 (gap -4.4) | tank did: pull start
 1648 hp 17239/17239 gap  17.2 moved v 7.6 t 0.0 (gap -7.4)
 1649 hp 17239/17239 gap  10.0 moved v 7.6 t 0.0 (gap -7.2)
 1650 hp 17239/17239 gap   3.3 moved v 7.4 t 0.0 (gap -6.7)
 1651 hp 17239/17239 gap   1.7 moved v 3.0 t 1.4 (gap -0.7) | tank did: reach melee
      1651.2 hit   5640 泰坦神铁先锋#111 Poison Tipped Spear DOT
      1651.2 hit   5187 泰坦神铁先锋#111 Poison Tipped Spear DOT
      1651.9 hit   5247 泰坦神铁先锋#110 Poison Tipped Spear DOT
      1651.9 hit   5335 泰坦神铁先锋#110 Poison Tipped Spear DOT
   damage in window: DOT 泰坦神铁先锋 Poison Tipped Spear 21409 (100%)
   gap 29.1 yd at 1636 s -> 1.7 at death; closed by the victim +27.4 yd, by the tank -1.0 yd
```
