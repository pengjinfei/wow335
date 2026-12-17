# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/g1

8 场，7 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | g1/realm3 | 592 s (9:52) | paladin_prot:1131 | pack 247 1xWrathbone Laborer (16 yd) | damage in window: DOT 伊米亚唤天者 Glacial Strike 13474 (32%); DOT 怒骨苦工 Puncture Wound 8838 (21%); TARGETED 伊米亚唤天者 melee 5900 (14%); TARGETED 怒骨苦工 melee 5761 (14%); TARGETED 冰魂始祖龙 Frost Breath 4078 (10%); TARGETED 冰魂始祖龙 melee 2826 (7%); TARGETED 怒骨苦工 Shovelled! 815 (2%)<br>gap 0.0 yd at 577 s -> 0.0 at death; closed by the victim -1.1 yd, by the tank -1.1 yd | replay/g1-realm3.html#t=589 ([截图](replay/g1-realm3-589.png)) | 条目 12（冰魂始祖龙，巡逻）。第一次拉怪 15 秒没射出去（`pull end … reason=cap engaged_ms=0 dist=63.3`），领队回集合点后又到拉怪点 (606,73) 等它走近。557.5 秒始祖龙、伊米亚唤天者、怒骨苦工三只一起撞上他，没有经过拉怪，所以也没有回撤：坦克就在拉怪点打，离集合点 32 码。（更正，见 common/tank-fights-away-from-healer.md 2.3 节：此前写的“治疗多数 tick 是 IMPOSSIBLE”读错了，那是读条和公共冷却期间的 tick。）牧师在 32 码处一直在加，35 秒给坦克加了 59440，是 22 场矿坑同一场战斗里最高的；法师、萨满、盗贼输出正常。真正的差别是领队在拉怪点等待用完后独自朝巡逻怪走了 20 码，把下一组的怒骨苦工也引了过来：三只精英打坦克，35 秒承伤 9.9 万，是其余 21 场中位数（3.5 万）的 2.8 倍。坦克 564 秒起一直在 30–60%，563.2 圣佑术（矿坑专用规则），577.5 痛苦压制，588.5 炽热防御者，592.5 死亡。回放 589 秒截图已看：坦克和盗贼在右侧，牧师、萨满站在左边约 30 码外，旁边又来了一只读条的冰霜之刃。真人：巡逻怪撞上来就把怪带回队伍身边打，或者队伍跟上去站到看得见坦克的地方。 | 不在本批改。路线层：拉怪点的等待用完后领队不该独自朝巡逻怪走进下一组的仇恨范围。不经过拉怪禁火（这次没有拉怪）。减伤那项照设计错开了：圣佑术 563–575、痛苦压制 578–586；改前两者会在 568 秒前后叠用。证据: 矿坑 13 场里坦克战斗时牧师在 30 码外的时间占 5–17%，本场 24%（`merge1/healer-distance.txt`）；同一条目在 f5 realm2 也是先 `cap` 再等，随后正常拉回集合点。没有证明与合并无关：样本只有这一场。 |
| 2 | g1/realm3 | 611 s (10:11) | priest_disc:1132 | pack 196 1xDeathwhisper Shadowcaster, 2xHungering Ghoul, 1xDeathwhisper Torturer; walking up to it the mage got ahead of the tank, 18 yd from the ghouls, and all four killed it in 1.5 s (pos_drake r7, then a wipe one short at the second ambush): the group waits at node 177. Sheep pulled all four onto the mage before the tank engaged (pos-ambush a1 r3), so let the tank pull first. Hold the group back and fight at the pull spot: the shaman followed out and took a lethal Shadow Bolt while the tank ran back (i2 r5). (11 yd) | damage in window: TARGETED 怒骨苦工 melee 16372 (85%); TARGETED 怒骨苦工 Shovelled! 2865 (15%); SPLASH 冰魂始祖龙 Frost Breath 0 (0%)<br>gap 39.0 yd at 600 s -> 39.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/g1-realm3.html#t=608 ([截图](replay/g1-realm3-608.png)) | 团灭的后续：坦克 592.5 死后，怒骨苦工、冰霜之刃转向集合点一侧，牧师 611 秒死亡。截图没有单独看。 | 同第 1 行。 |
| 3 | g1/realm3 | 615 s (10:15) | shaman_elemental:1135 | pack 196 1xDeathwhisper Shadowcaster, 2xHungering Ghoul, 1xDeathwhisper Torturer; walking up to it the mage got ahead of the tank, 18 yd from the ghouls, and all four killed it in 1.5 s (pos_drake r7, then a wipe one short at the second ambush): the group waits at node 177. Sheep pulled all four onto the mage before the tank engaged (pos-ambush a1 r3), so let the tank pull first. Hold the group back and fight at the pull spot: the shaman followed out and took a lethal Shadow Bolt while the tank ran back (i2 r5). (15 yd) | damage in window: TARGETED 冰魂始祖龙 Frost Breath 15403 (47%); TARGETED 冰魂始祖龙 melee 9230 (28%); DOT 怒骨苦工 Puncture Wound 4802 (15%); TARGETED 怒骨苦工 melee 3048 (9%)<br>gap 35.5 yd at 600 s -> 35.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/g1-realm3.html#t=612 ([截图](replay/g1-realm3-612.png)) | 团灭的后续，萨满 615 秒。截图没有单独看。 | 同第 1 行。 |
| 4 | g1/realm3 | 621 s (10:21) | rogue_assassination:1133 | pack 194 6xSkeletal Slave, 1xDeathwhisper Necrolyte; the Necrolyte patrols (path 2022730) from (610.9,99.5) past the ghoul pack to (622.8,183.7): pulled first, at the south end, from node 193 (35 yd from the ghouls) (18 yd) | damage in window: TARGETED 冰魂始祖龙 melee 16638 (68%); TARGETED 怒骨苦工 melee 4527 (19%); TARGETED 怒骨苦工 Shovelled! 3302 (13%)<br>gap 31.5 yd at 606 s -> 31.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/g1-realm3.html#t=618 ([截图](replay/g1-realm3-618.png)) | 团灭的后续，盗贼 621 秒被始祖龙近战 16638。截图没有单独看。 | 同第 1 行。 |
| 5 | g1/realm3 | 625 s (10:25) | mage_fire:1134 | pack 196 1xDeathwhisper Shadowcaster, 2xHungering Ghoul, 1xDeathwhisper Torturer; walking up to it the mage got ahead of the tank, 18 yd from the ghouls, and all four killed it in 1.5 s (pos_drake r7, then a wipe one short at the second ambush): the group waits at node 177. Sheep pulled all four onto the mage before the tank engaged (pos-ambush a1 r3), so let the tank pull first. Hold the group back and fight at the pull spot: the shaman followed out and took a lethal Shadow Bolt while the tank ran back (i2 r5). (9 yd) | damage in window: TARGETED 冰魂始祖龙 Frost Breath 7786 (42%); TARGETED 怒骨苦工 melee 5410 (29%); TARGETED 冰魂始祖龙 melee 5390 (29%)<br>gap 44.1 yd at 610 s -> 44.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/g1-realm3.html#t=622 ([截图](replay/g1-realm3-622.png)) | 团灭的后续，法师 625 秒。截图没有单独看。 | 同第 1 行。 |
| 6 | g1/realm7 | 406 s (6:46) | rogue_assassination:1068 | pack 463 2xAlliance Berserker, 1xAlliance Ranger (8 yd) | damage in window: TARGETED 部落狂战士 melee 18011 (87%); TARGETED 部落狂战士 War Stomp 2602 (13%)<br>gap 20.5 yd at 396 s -> 8.6 at death; closed by the victim +17.0 yd, by the tank -4.2 yd | replay/g1-realm7.html#t=403 ([截图](replay/g1-realm7-403.png)) | 指挥官库鲁尔格一段。牧师 336 秒起停在入口一侧 (329.6,155.7,-25.2)，此后 50 秒坐标不变，而坦克一路打到 80–125 码外。她在战斗引擎里、没有目标、满蓝：日志里是 `drop target - USELESS`、`set facing - FAILED`、`shoot - USELESS`，没有跟随也没有治疗。队伍 50 秒没有治疗，萨满用治疗波顶着。盗贼被部落狂战士近战 18011，406 秒死亡。回放 403 秒截图已看：坦克、盗贼在平台西侧，法师、萨满在中间，牧师在地图最下方的入口处。真人：治疗跟着队伍走；队伍发现治疗没跟上会停下等。 | 不在本批改。属于共性“成员留在战斗引擎里、没有目标、不跟随”（common/SUMMARY.md ⑧ 同族）。证据: 魔枢 12 场里坦克战斗时牧师在 60 码外的秒数此前是 3–27 秒，本场 85 秒（`merge1/healer-distance.txt`），是同一现象里最重的一次。她 328–336 秒为什么往回走了 50 码没有查清。没有证明与合并或 fix3 无关。 |
| 7 | g1/realm7 | 411 s (6:51) | paladin_prot:1066 | pack 463 2xAlliance Berserker, 1xAlliance Ranger (10 yd) | damage in window: TARGETED 部落狂战士 melee 3684 (40%); TARGETED 指挥官库鲁尔格 melee 2309 (25%); TARGETED 部落狂战士 War Stomp 1841 (20%); TARGETED 部落游侠 Shoot 1237 (13%); TARGETED 部落游侠 Rapid Shot 190 (2%)<br>gap 0.0 yd at 396 s -> 0.0 at death; closed by the victim -11.3 yd, by the tank -11.3 yd | replay/g1-realm7.html#t=408 ([截图](replay/g1-realm7-408.png)) | 同一次事件：没有治疗的情况下坦克 384 秒起一直在 30% 以下，392.9 炽热防御者，411 秒死亡。整个过程没有圣佑术（盯着他的精英不到四只）、没有痛苦压制、没有圣疗。牧师 404 秒才开始往回走，408 秒离坦克还有 90 码。截图 408 没有单独看。 | 同第 6 行。 |

## 逐次倒推

### 1. g1/realm3 592 s (9:52) paladin_prot:1131

```
== paladin_prot:1131 died at 592.5 s; tank paladin_prot:1131; window 577.5-592.5 s
  577 hp  8724/28894 gap   0.0 | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
  578 hp  6204/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131 | tank did: tank assist
      578.5 hit   1131 伊米亚唤天者#194 melee TARGETED
  579 hp  6363/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
      579.0 hit      0 怒骨苦工#143 Puncture Wound DOT
  580 hp  6363/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
      580.0 hit      0 怒骨苦工#143 Puncture Wound DOT
      580.5 hit      0 伊米亚唤天者#194 Glacial Strike DOT
  581 hp  7800/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131 | tank did: shield of righteousness
      581.0 hit      0 冰魂始祖龙#193 melee TARGETED
      581.0 hit    686 怒骨苦工#143 Puncture Wound DOT
      581.1 hit   1128 怒骨苦工#143 melee TARGETED
  582 hp 17519/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
      582.0 hit   1204 怒骨苦工#143 Puncture Wound DOT
  583 hp 12171/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
      583.0 hit   4078 冰魂始祖龙#193 Frost Breath TARGETED
      583.0 hit   1270 怒骨苦工#143 Puncture Wound DOT
      583.4 hit    815 怒骨苦工#143 Shovelled! TARGETED
      583.5 hit   1136 怒骨苦工#143 melee TARGETED
      583.5 hit   3490 伊米亚唤天者#194 Glacial Strike DOT
      583.6 hit   1130 伊米亚唤天者#194 melee TARGETED
  584 hp  9981/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
  585 hp  8828/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
      585.0 hit   1153 冰魂始祖龙#193 melee TARGETED
      585.9 hit   1752 怒骨苦工#143 melee TARGETED
      586.0 hit   1885 伊米亚唤天者#194 melee TARGETED
  586 hp  5191/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
      586.5 hit   3328 伊米亚唤天者#194 Glacial Strike DOT
  587 hp  5039/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
      587.0 hit    255 冰魂始祖龙#193 melee TARGETED
      587.5 hit   1593 怒骨苦工#143 Puncture Wound DOT
  588 hp  1226/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@2->paladin_prot:1131, 冰魂始祖龙#193@3->paladin_prot:1131
      588.3 hit   1745 怒骨苦工#143 melee TARGETED
      588.4 hit    475 伊米亚唤天者#194 melee TARGETED
      588.5 hit      0 怒骨苦工#143 Puncture Wound DOT
  589 hp  8996/28894 gap   0.0 moved v 1.1 t 1.1 (gap +2.2) | near: 怒骨苦工#143@1->paladin_prot:1131, 伊米亚唤天者#194@2->paladin_prot:1131, 冰魂始祖龙#193@4->paladin_prot:1131 | tank did: tank face
      589.0 hit   1418 冰魂始祖龙#193 melee TARGETED
      589.5 hit   3328 伊米亚唤天者#194 Glacial Strike DOT
      589.5 hit   1593 怒骨苦工#143 Puncture Wound DOT
  590 hp  4075/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@1->paladin_prot:1131, 伊米亚唤天者#194@2->paladin_prot:1131, 冰魂始祖龙#193@4->paladin_prot:1131 | tank did: cancel divine sacrifice
      590.5 hit   1246 怒骨苦工#143 Puncture Wound DOT
      590.8 hit   1279 伊米亚唤天者#194 melee TARGETED
  591 hp  3055/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@3->paladin_prot:1131, 冰魂始祖龙#193@4->paladin_prot:1131
      591.5 hit   1246 怒骨苦工#143 Puncture Wound DOT
  592 hp  1809/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->paladin_prot:1131, 怒骨苦工#143@3->paladin_prot:1131, 冰魂始祖龙#193@4->paladin_prot:1131, 冰霜之刃#304@9->0
      592.5 hit   3328 伊米亚唤天者#194 Glacial Strike DOT
   damage in window: DOT 伊米亚唤天者 Glacial Strike 13474 (32%); DOT 怒骨苦工 Puncture Wound 8838 (21%); TARGETED 伊米亚唤天者 melee 5900 (14%); TARGETED 怒骨苦工 melee 5761 (14%); TARGETED 冰魂始祖龙 Frost Breath 4078 (10%); TARGETED 冰魂始祖龙 melee 2826 (7%); TARGETED 怒骨苦工 Shovelled! 815 (2%)
   gap 0.0 yd at 577 s -> 0.0 at death; closed by the victim -1.1 yd, by the tank -1.1 yd
```

### 2. g1/realm3 611 s (10:11) priest_disc:1132

```
== priest_disc:1132 died at 611.2 s; tank paladin_prot:1131; window 596.2-611.2 s
  596 hp 17050/17050 gap  36.3 | near: 冰魂始祖龙#193@7->305, 伊米亚唤天者#194@8->shaman_elemental:1135
  597 hp 17050/17050 gap  36.3 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@3->shaman_elemental:1135, 冰魂始祖龙#193@6->306, 怒骨苦工#143@7->306
  598 hp 17050/17050 gap  36.3 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚唤天者#194@2->shaman_elemental:1135, 怒骨苦工#143@5->306, 冰魂始祖龙#193@5->306
  599 hp 17050/17050 gap  38.5 moved v 4.1 t 0.0 (gap +2.2) | near: 伊米亚唤天者#194@5->shaman_elemental:1135, 怒骨苦工#143@9->306, 冰魂始祖龙#193@9->306
  600 hp 17050/17050 gap  39.0 moved v 0.9 t 0.0 (gap +0.5) | near: 伊米亚唤天者#194@6->shaman_elemental:1135, 怒骨苦工#143@9->307, 冰魂始祖龙#193@10->307
  601 hp 17050/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@9->307, 冰魂始祖龙#193@10->307
  602 hp 17050/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->priest_disc:1132, 冰魂始祖龙#193@10->shaman_elemental:1135
  603 hp 17050/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->priest_disc:1132, 冰魂始祖龙#193@8->shaman_elemental:1135
      603.0 hit      0 冰魂始祖龙#193 Frost Breath SPLASH(on shaman_elemental:1135)
      604.0 hit   3536 怒骨苦工#143 melee TARGETED
  604 hp 13514/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->priest_disc:1132, 冰魂始祖龙#193@8->shaman_elemental:1135
  605 hp 13514/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->priest_disc:1132, 冰魂始祖龙#193@8->shaman_elemental:1135
  606 hp 13514/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->priest_disc:1132, 冰魂始祖龙#193@8->shaman_elemental:1135
  607 hp 13514/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->priest_disc:1132, 冰魂始祖龙#193@8->shaman_elemental:1135
  608 hp 13514/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->priest_disc:1132, 冰魂始祖龙#193@8->shaman_elemental:1135
      608.6 hit   2865 怒骨苦工#143 Shovelled! TARGETED
      608.8 hit   4284 怒骨苦工#143 melee TARGETED
  609 hp  6365/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->priest_disc:1132, 冰魂始祖龙#193@8->shaman_elemental:1135
  610 hp  6365/17050 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->priest_disc:1132, 冰魂始祖龙#193@8->shaman_elemental:1135
  611 hp     0/13890 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->shaman_elemental:1135, 冰魂始祖龙#193@8->shaman_elemental:1135
      611.2 hit   8552 怒骨苦工#143 melee TARGETED
   damage in window: TARGETED 怒骨苦工 melee 16372 (85%); TARGETED 怒骨苦工 Shovelled! 2865 (15%); SPLASH 冰魂始祖龙 Frost Breath 0 (0%)
   gap 39.0 yd at 600 s -> 39.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 3. g1/realm3 615 s (10:15) shaman_elemental:1135

```
== shaman_elemental:1135 died at 615.0 s; tank paladin_prot:1131; window 600.0-615.0 s
  600 hp 15461/17239 gap  35.5 | near: 伊米亚唤天者#194@1->shaman_elemental:1135, 怒骨苦工#143@5->307, 冰魂始祖龙#193@5->307
  601 hp 15461/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@5->307, 冰魂始祖龙#193@5->307
  602 hp 15461/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->priest_disc:1132, 冰魂始祖龙#193@5->shaman_elemental:1135
  603 hp 12261/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->priest_disc:1132, 冰魂始祖龙#193@4->shaman_elemental:1135
      603.0 hit   7603 冰魂始祖龙#193 Frost Breath TARGETED
  604 hp 12261/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->priest_disc:1132, 冰魂始祖龙#193@4->shaman_elemental:1135
  605 hp  9401/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->priest_disc:1132, 冰魂始祖龙#193@4->shaman_elemental:1135
      605.0 hit   2860 冰魂始祖龙#193 melee TARGETED
  606 hp 11963/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->priest_disc:1132, 冰魂始祖龙#193@4->shaman_elemental:1135
  607 hp 10581/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->priest_disc:1132, 冰魂始祖龙#193@4->shaman_elemental:1135
      607.0 hit   2720 冰魂始祖龙#193 melee TARGETED
  608 hp 10581/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->priest_disc:1132, 冰魂始祖龙#193@4->shaman_elemental:1135
  609 hp 15186/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->priest_disc:1132, 冰魂始祖龙#193@4->shaman_elemental:1135
      609.0 hit      0 冰魂始祖龙#193 melee TARGETED
  610 hp 15186/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->priest_disc:1132, 冰魂始祖龙#193@4->shaman_elemental:1135
  611 hp 14972/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->shaman_elemental:1135, 冰魂始祖龙#193@4->shaman_elemental:1135
      611.0 hit    214 冰魂始祖龙#193 melee TARGETED
  612 hp 16465/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->shaman_elemental:1135, 冰魂始祖龙#193@4->shaman_elemental:1135
  613 hp  3216/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->shaman_elemental:1135, 冰魂始祖龙#193@4->shaman_elemental:1135
      613.0 hit   7800 冰魂始祖龙#193 Frost Breath TARGETED
      613.1 hit   2401 怒骨苦工#143 Puncture Wound DOT
      613.2 hit   3048 怒骨苦工#143 melee TARGETED
  614 hp   815/17239 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@3->shaman_elemental:1135, 冰魂始祖龙#193@4->shaman_elemental:1135
      614.1 hit   2401 怒骨苦工#143 Puncture Wound DOT
  615 hp     0/14149 gap  35.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@2->rogue_assassination:1133, 冰魂始祖龙#193@4->rogue_assassination:1133
      615.0 hit   3436 冰魂始祖龙#193 melee TARGETED
   damage in window: TARGETED 冰魂始祖龙 Frost Breath 15403 (47%); TARGETED 冰魂始祖龙 melee 9230 (28%); DOT 怒骨苦工 Puncture Wound 4802 (15%); TARGETED 怒骨苦工 melee 3048 (9%)
   gap 35.5 yd at 600 s -> 35.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 4. g1/realm3 621 s (10:21) rogue_assassination:1133

```
== rogue_assassination:1133 died at 621.8 s; tank paladin_prot:1131; window 606.8-621.8 s
  606 hp 18524/18524 gap  31.5 | near: 冰魂始祖龙#193@5->shaman_elemental:1135, 怒骨苦工#143@10->priest_disc:1132
  607 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@5->shaman_elemental:1135, 怒骨苦工#143@10->priest_disc:1132
  608 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@5->shaman_elemental:1135, 怒骨苦工#143@10->priest_disc:1132
  609 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@5->shaman_elemental:1135, 怒骨苦工#143@10->priest_disc:1132
  610 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@5->shaman_elemental:1135, 怒骨苦工#143@10->priest_disc:1132
  611 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@5->shaman_elemental:1135, 怒骨苦工#143@10->shaman_elemental:1135
  612 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@5->shaman_elemental:1135, 怒骨苦工#143@10->shaman_elemental:1135
  613 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@5->shaman_elemental:1135
  614 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@5->shaman_elemental:1135
  615 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@5->rogue_assassination:1133, 怒骨苦工#143@8->rogue_assassination:1133
  616 hp 18524/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@3->rogue_assassination:1133, 冰魂始祖龙#193@5->rogue_assassination:1133
      617.0 hit   3302 怒骨苦工#143 Shovelled! TARGETED
  617 hp 14788/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->rogue_assassination:1133, 冰魂始祖龙#193@5->rogue_assassination:1133
      617.0 hit   3736 冰魂始祖龙#193 melee TARGETED
  618 hp 14788/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->rogue_assassination:1133, 冰魂始祖龙#193@5->rogue_assassination:1133
  619 hp  9614/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->rogue_assassination:1133, 冰魂始祖龙#193@5->rogue_assassination:1133
      619.0 hit   5174 冰魂始祖龙#193 melee TARGETED
  620 hp  9614/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->rogue_assassination:1133, 冰魂始祖龙#193@5->rogue_assassination:1133
  621 hp  1886/18524 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@4->rogue_assassination:1133, 冰魂始祖龙#193@5->rogue_assassination:1133
      621.1 hit   7728 冰魂始祖龙#193 melee TARGETED
      621.8 hit   4527 怒骨苦工#143 melee TARGETED
   damage in window: TARGETED 冰魂始祖龙 melee 16638 (68%); TARGETED 怒骨苦工 melee 4527 (19%); TARGETED 怒骨苦工 Shovelled! 3302 (13%)
   gap 31.5 yd at 606 s -> 31.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 5. g1/realm3 625 s (10:25) mage_fire:1134

```
== mage_fire:1134 died at 625.0 s; tank paladin_prot:1131; window 610.0-625.0 s
  610 hp 16473/16473 gap  44.1 | near: 怒骨苦工#143@7->priest_disc:1132, 冰魂始祖龙#193@10->shaman_elemental:1135
  611 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@7->shaman_elemental:1135, 冰魂始祖龙#193@10->shaman_elemental:1135
  612 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@7->shaman_elemental:1135, 冰魂始祖龙#193@10->shaman_elemental:1135
  613 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@7->shaman_elemental:1135, 冰魂始祖龙#193@10->shaman_elemental:1135
  614 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@7->shaman_elemental:1135, 冰魂始祖龙#193@10->shaman_elemental:1135
  615 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@8->rogue_assassination:1133, 冰魂始祖龙#193@10->rogue_assassination:1133
  616 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@10->rogue_assassination:1133
  617 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@10->rogue_assassination:1133
  618 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@10->rogue_assassination:1133
  619 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@10->rogue_assassination:1133
  620 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@10->rogue_assassination:1133
  621 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@10->rogue_assassination:1133
  622 hp 16473/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@8->mage_fire:1134, 冰魂始祖龙#193@10->mage_fire:1134
  623 hp  8687/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨苦工#143@8->mage_fire:1134, 冰魂始祖龙#193@10->mage_fire:1134
      623.0 hit   7786 冰魂始祖龙#193 Frost Breath TARGETED
  624 hp  8687/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@6->mage_fire:1134, 怒骨苦工#143@8->mage_fire:1134
      624.9 hit   5410 怒骨苦工#143 melee TARGETED
  625 hp  8687/16473 gap  44.1 moved v 0.0 t 0.0 (gap -0.0) | near: 冰魂始祖龙#193@6->mage_fire:1134, 怒骨苦工#143@8->mage_fire:1134
      625.0 hit   5390 冰魂始祖龙#193 melee TARGETED
   damage in window: TARGETED 冰魂始祖龙 Frost Breath 7786 (42%); TARGETED 怒骨苦工 melee 5410 (29%); TARGETED 冰魂始祖龙 melee 5390 (29%)
   gap 44.1 yd at 610 s -> 44.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 6. g1/realm7 406 s (6:46) rogue_assassination:1068

```
== rogue_assassination:1068 died at 407.0 s; tank paladin_prot:1066; window 392.0-407.0 s
  391 hp  7246/18524 gap  19.8 | near: 部落祭司#87@4->paladin_prot:1066
  392 hp  7246/18524 gap  17.5 moved v 0.0 t 4.0 (gap -2.3) | near: 部落祭司#87@4->paladin_prot:1066
  393 hp  7246/18524 gap  17.5 moved v 0.0 t 0.0 (gap -0.0) | near: 部落祭司#87@4->paladin_prot:1066
  394 hp  7246/18524 gap  17.0 moved v 0.0 t 6.9 (gap -0.6) | near: 部落祭司#87@4->paladin_prot:1066 | tank did: set facing
  395 hp  7246/18524 gap  17.5 moved v 0.0 t 2.4 (gap +0.6) | near: 部落祭司#87@4->paladin_prot:1066
  396 hp  7246/18524 gap  20.5 moved v 0.0 t 6.3 (gap +3.0)
  397 hp  7246/18524 gap  19.7 moved v 0.9 t 0.0 (gap -0.8)
  398 hp  7246/18524 gap  11.7 moved v 8.1 t 0.0 (gap -8.0)
  399 hp 13730/18524 gap   4.1 moved v 8.1 t 0.0 (gap -7.6) | near: 部落狂战士#82@5->paladin_prot:1066, 指挥官库鲁尔格#81@5->paladin_prot:1066, 部落狂战士#83@8->rogue_assassination:1068
  400 hp 13730/18524 gap   7.9 moved v 4.1 t 0.0 (gap +3.7) | near: 部落狂战士#83@5->shaman_elemental:1070, 部落狂战士#82@9->paladin_prot:1066, 指挥官库鲁尔格#81@9->paladin_prot:1066
  401 hp  5620/18524 gap   9.8 moved v 2.1 t 0.0 (gap +2.0) | near: 部落狂战士#83@2->rogue_assassination:1068
      401.1 hit   8110 部落狂战士#83 melee TARGETED
  402 hp  5620/18524 gap   9.8 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#83@2->rogue_assassination:1068
  403 hp   479/18524 gap   9.8 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#83@2->rogue_assassination:1068
      403.1 hit   5141 部落狂战士#83 melee TARGETED
  404 hp   479/18524 gap  10.9 moved v 0.0 t 5.9 (gap +1.0) | near: 部落狂战士#83@2->rogue_assassination:1068, 指挥官库鲁尔格#81@10->paladin_prot:1066, 部落狂战士#82@10->paladin_prot:1066 | tank did: tank assist
  405 hp  2278/18524 gap  11.3 moved v 4.2 t 5.3 (gap -0.5) | near: 部落狂战士#83@4->rogue_assassination:1068, 部落狂战士#82@6->paladin_prot:1066, 指挥官库鲁尔格#81@8->paladin_prot:1066 | tank did: tank assist
      405.1 hit   4760 部落狂战士#83 melee TARGETED
  406 hp  2278/18524 gap   8.6 moved v 2.9 t 0.0 (gap -2.7) | near: 部落狂战士#83@4->rogue_assassination:1068, 指挥官库鲁尔格#81@5->paladin_prot:1066, 部落狂战士#82@5->paladin_prot:1066
      407.0 hit   2602 部落狂战士#83 War Stomp TARGETED
   damage in window: TARGETED 部落狂战士 melee 18011 (87%); TARGETED 部落狂战士 War Stomp 2602 (13%)
   gap 20.5 yd at 396 s -> 8.6 at death; closed by the victim +17.0 yd, by the tank -4.2 yd
```

### 7. g1/realm7 411 s (6:51) paladin_prot:1066

```
== paladin_prot:1066 died at 411.3 s; tank paladin_prot:1066; window 396.3-411.3 s
  396 hp  8373/28894 gap   0.0 | near: 部落狂战士#82@3->paladin_prot:1066, 指挥官库鲁尔格#81@10->paladin_prot:1066
      396.7 hit    190 部落游侠#84 Rapid Shot TARGETED
  397 hp  8183/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@2->paladin_prot:1066, 指挥官库鲁尔格#81@8->paladin_prot:1066
  398 hp  8183/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@2->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066
      398.9 hit    312 部落狂战士#82 melee TARGETED
  399 hp  7871/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@2->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066, 部落狂战士#83@10->rogue_assassination:1068
      399.7 hit      0 部落游侠#84 Shoot TARGETED
  400 hp  7871/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@2->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066
  401 hp  7871/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@2->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066
      401.2 hit    596 指挥官库鲁尔格#81 melee TARGETED
      401.7 hit      0 部落游侠#84 Shoot TARGETED
  402 hp  7275/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@2->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066
  403 hp  7275/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@2->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066
      403.2 hit      8 指挥官库鲁尔格#81 melee TARGETED
      403.5 hit   1841 部落狂战士#82 War Stomp TARGETED
      403.7 hit      0 部落游侠#84 Shoot TARGETED
  404 hp  5426/28894 gap   0.0 moved v 5.9 t 5.9 (gap +11.7) | near: 指挥官库鲁尔格#81@5->paladin_prot:1066, 部落狂战士#82@6->paladin_prot:1066 | tank did: tank assist
  405 hp  5426/28894 gap   0.0 moved v 5.3 t 5.3 (gap +10.7) | near: 指挥官库鲁尔格#81@4->paladin_prot:1066, 部落狂战士#82@8->paladin_prot:1066 | tank did: tank assist
      406.0 hit   1237 部落游侠#84 Shoot TARGETED
  406 hp  4189/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@4->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066
  407 hp  4189/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@4->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066
      407.2 hit   1705 指挥官库鲁尔格#81 melee TARGETED
      407.6 hit   1916 部落狂战士#82 melee TARGETED
      408.0 hit      0 部落游侠#84 Shoot TARGETED
  408 hp   568/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@4->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066
  409 hp   568/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 部落狂战士#82@4->paladin_prot:1066, 指挥官库鲁尔格#81@4->paladin_prot:1066
      410.0 hit      0 部落游侠#84 Shoot TARGETED
  410 hp   568/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 指挥官库鲁尔格#81@3->paladin_prot:1066, 部落狂战士#82@4->paladin_prot:1066 | tank did: move from whirlwind
  411 hp   568/28894 gap   0.0 moved v 0.1 t 0.1 (gap +0.2) | near: 指挥官库鲁尔格#81@1->paladin_prot:1066, 部落狂战士#82@2->paladin_prot:1066
      411.3 hit   1456 部落狂战士#82 melee TARGETED
   damage in window: TARGETED 部落狂战士 melee 3684 (40%); TARGETED 指挥官库鲁尔格 melee 2309 (25%); TARGETED 部落狂战士 War Stomp 1841 (20%); TARGETED 部落游侠 Shoot 1237 (13%); TARGETED 部落游侠 Rapid Shot 190 (2%)
   gap 0.0 yd at 396 s -> 0.0 at death; closed by the victim -11.3 yd, by the tank -11.3 yd
```

