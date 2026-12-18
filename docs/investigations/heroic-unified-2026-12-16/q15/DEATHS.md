# 死亡表：/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/q15

8 场，5 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | q15/realm7 | 1753 s (29:13) | mage_fire:1074 | pack 1317 1xYmirjar Dusk Shaman, 2xYmirjar Berserker (7 yd) | damage in window: SPLASH 伊米隆国王 Bane 14432 (75%); TARGETED 伊米隆国王 melee 4910 (25%)<br>gap 19.6 yd at 1742 s -> 11.9 at death; closed by the victim +0.0 yd, by the tank +7.7 yd | replay/q15-realm7.html#t=1750 ([截图](replay/q15-realm7-1750.png)) | 之巅伊米隆，39% 血，灾祸期间。截图：五个人都挤在伊米隆 8 码内，四只复仇之魂在打盗贼和萨满。伊米隆走到法师 4.1 码处，法师的“退开”动作最后 16 拍全部被拒（日志 `up-step-out … refused: move move move move move`，五个候选点都卡在移动层），3 次灾祸溅射加一下普攻打死。第一偏离：伊米隆走近时法师没能退开。真人会在灾祸读条时离开 10 码。 | 不是本轮改动造成（本轮没碰伊米隆）。旧问题：非坦克 10 秒内吃 1 万以上灾祸的场次以前 13/109，本轮 2/15。移动层拒绝的具体原因日志里没有（拒绝原因只在岩石大厅诊断里打印），列为下一轮候选：先给这条诊断补上拒绝原因。 |
| 2 | q15/realm8 | 1408 s (23:28) | paladin_prot:1071 | pack 1194 1xYmirjar Dusk Shaman, 1xYmirjar Necromancer (24 yd) | damage in window: TARGETED 伊米亚狂战士 melee 33892 (68%); TARGETED 伊米亚通灵师 Shadow Bolt Volley 8905 (18%); TARGETED 伊米亚通灵师 Shadow Bolt 6920 (14%); TARGETED 伊米亚通灵师 melee 0 (0%); CAST 伊米亚通灵师 Shadow Bolt 0 (0%)<br>gap 0.0 yd at 1393 s -> 0.0 at death; closed by the victim -44.0 yd, by the tank -44.0 yd | replay/q15-realm8.html#t=1405 ([截图](replay/q15-realm8-1405.png)) | 之巅下层大厅。坦克在 (450,−455.6) 等着拉 pack 1158 时，巡逻的两只狂战士（pack 1160）走到 20 码内先开了怪，1158 一起来，共 3 狂战士 2 通灵师。1397.9 和 1400.9 两只狂战士先后放恐吓（49106），坦克 1398.8–1404.8 六秒没有执行任何动作，被恐惧着向西跑了 40 码，1402 撞进 pack 1194。7 只精英打坦克，1408 死。截图：坦克在西侧被围，三名远程还在 55 码外的集合点。第一偏离：两组一起来（巡逻走到拉怪点）；致命环节是坦克被恐惧跑进下一组。真人：等巡逻走远再拉，萨满放战栗图腾，牧师给坦克防护恐惧结界。 | 不是本轮改动造成（本轮没碰这一段）。同一形状一直在：1158 和 1160 一起来 以前 70/118，1194 在 45 秒内加入 32/118，之后 2 分钟内死人以前 1/118、本轮 1/15。全部存档里恐吓 339 次（2.5 次/场），萨满战栗图腾 0 次。列为下一轮候选，要用户确认。 |
| 3 | q15/realm8 | 1425 s (23:45) | priest_disc:1072 | pack 1014 1xYmirjar Berserker, 2xYmirjar Necromancer (28 yd) | damage in window: TARGETED 伊米亚狂战士 melee 19372 (100%); TARGETED 伊米亚通灵师 Shadow Bolt 0 (0%)<br>gap 53.9 yd at 1425 s -> 53.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/q15-realm8.html#t=1422 ([截图](replay/q15-realm8-1422.png)) | 同一场：坦克死后狂战士转向 54 码外集合点上的牧师。 | 同第 2 行。 |
| 4 | q15/realm8 | 1433 s (23:53) | rogue_assassination:1073 | pack 1194 1xYmirjar Dusk Shaman, 1xYmirjar Necromancer (14 yd) | damage in window: TARGETED 伊米亚通灵师 melee 18203 (100%)<br>gap 13.8 yd at 1420 s -> 13.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/q15-realm8.html#t=1430 ([截图](replay/q15-realm8-1430.png)) | 同一场：盗贼在通灵师旁边被打死。 | 同第 2 行。 |
| 5 | q15/realm8 | 1479 s (24:39) | paladin_prot:1071 | pack 1194 1xYmirjar Dusk Shaman, 1xYmirjar Necromancer (6 yd) | damage in window: TARGETED 伊米亚通灵师 Shadow Bolt 13760 (49%); TARGETED 伊米亚通灵师 melee 5470 (19%); TARGETED 伊米亚通灵师 Shadow Bolt Volley 5453 (19%); TARGETED 伊米亚黑暗萨满祭司 melee 3663 (13%)<br>gap 0.0 yd at 1464 s -> 0.0 at death; closed by the victim -38.8 yd, by the tank -38.8 yd | replay/q15-realm8.html#t=1476 ([截图](replay/q15-realm8-1476.png)) | 同一场：坦克被复活后回到同一堆怪里再死一次。 | 同第 2 行。 |

## 逐次倒推

### 1. q15/realm7 1753 s (29:13) mage_fire:1074

```
== mage_fire:1074 died at 1753.1 s; tank paladin_prot:1071; window 1738.1-1753.1 s
 1738 hp 16473/16473 gap  18.8
 1739 hp 16473/16473 gap  18.8 moved v 0.0 t 0.0 (gap -0.0)
 1740 hp 16473/16473 gap  17.9 moved v 0.0 t 3.1 (gap -1.0) | tank did: reach melee
 1741 hp 16473/16473 gap  17.8 moved v 0.0 t 8.1 (gap -0.1)
 1742 hp 16473/16473 gap  19.6 moved v 0.0 t 4.3 (gap +1.8)
 1743 hp 16473/16473 gap  19.6 moved v 0.0 t 0.0 (gap -0.0) | tank did: avenger's shield
 1744 hp 16473/16473 gap  18.2 moved v 0.0 t 1.8 (gap -1.4) | tank did: tank assist
 1745 hp 16473/16473 gap  14.1 moved v 0.0 t 6.5 (gap -4.1)
 1746 hp 16473/16473 gap  16.7 moved v 0.0 t 3.1 (gap +2.6) | tank did: shield of righteousness
 1747 hp 16473/16473 gap  16.7 moved v 0.0 t 0.0 (gap -0.0)
 1748 hp 16473/16473 gap  12.3 moved v 0.0 t 6.9 (gap -4.3) | tank did: reach melee
 1749 hp 16473/16473 gap  11.9 moved v 0.0 t 1.0 (gap -0.4)
 1750 hp 16473/16473 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米隆国王#119@9->paladin_prot:1071
 1751 hp 16473/16473 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米隆国王#119@4->paladin_prot:1071
 1752 hp  6299/16473 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米隆国王#119@4->paladin_prot:1071
      1752.3 hit   5264 伊米隆国王#119 Bane SPLASH(on paladin_prot:1071)
      1752.4 hit   4910 伊米隆国王#119 Bane SPLASH(on paladin_prot:1071)
 1753 hp     0/13453 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米隆国王#119@4->paladin_prot:1071
      1753.1 hit   4910 伊米隆国王#119 melee TARGETED
      1753.1 hit   4258 伊米隆国王#119 Bane SPLASH(on paladin_prot:1071)
   damage in window: SPLASH 伊米隆国王 Bane 14432 (75%); TARGETED 伊米隆国王 melee 4910 (25%)
   gap 19.6 yd at 1742 s -> 11.9 at death; closed by the victim +0.0 yd, by the tank +7.7 yd
```

### 2. q15/realm8 1408 s (23:28) paladin_prot:1071

```
== paladin_prot:1071 died at 1408.4 s; tank paladin_prot:1071; window 1393.4-1408.4 s
 1393 hp 21874/28894 gap   0.0 | near: 伊米亚狂战士#59@2->paladin_prot:1071, 伊米亚狂战士#60@2->paladin_prot:1071, 伊米亚狂战士#61@2->paladin_prot:1071
 1394 hp 23277/28894 gap   0.0 moved v 0.8 t 0.8 (gap +1.5) | near: 伊米亚狂战士#59@2->paladin_prot:1071, 伊米亚狂战士#60@3->paladin_prot:1071, 伊米亚狂战士#61@3->paladin_prot:1071
 1395 hp 19640/28894 gap   0.0 moved v 5.0 t 5.0 (gap +9.9) | near: 伊米亚狂战士#59@3->paladin_prot:1071, 伊米亚狂战士#60@4->paladin_prot:1071, 伊米亚狂战士#61@4->paladin_prot:1071, 伊米亚通灵师#114@9->paladin_prot:1071 | tank did: tank assist
      1395.6 hit   1912 伊米亚通灵师#114 Shadow Bolt TARGETED
      1395.6 hit   1149 伊米亚狂战士#59 melee TARGETED
      1395.6 hit    576 伊米亚狂战士#59 melee TARGETED
 1396 hp 18838/28894 gap   0.0 moved v 0.6 t 0.6 (gap +1.2) | near: 伊米亚狂战士#60@1->paladin_prot:1071, 伊米亚狂战士#59@2->paladin_prot:1071, 伊米亚狂战士#61@2->paladin_prot:1071 | tank did: consecration
      1396.5 hit   2140 伊米亚通灵师#115 Shadow Bolt TARGETED
 1397 hp 20264/28894 gap   0.0 moved v 7.1 t 7.1 (gap +14.2) | near: 伊米亚通灵师#114@3->paladin_prot:1071, 伊米亚狂战士#61@6->paladin_prot:1071, 伊米亚狂战士#59@7->paladin_prot:1071, 伊米亚狂战士#60@8->paladin_prot:1071, 伊米亚通灵师#115@8->paladin_prot:1071
      1397.1 hit      0 伊米亚狂战士#59 melee TARGETED
      1397.1 hit      0 伊米亚狂战士#59 melee TARGETED
 1398 hp 20264/28894 gap   0.0 moved v 4.0 t 4.0 (gap +8.0) | near: 伊米亚通灵师#114@2->paladin_prot:1071, 伊米亚通灵师#115@4->paladin_prot:1071, 伊米亚狂战士#61@6->paladin_prot:1071, 伊米亚狂战士#60@8->paladin_prot:1071
      1398.0 hit      0 伊米亚狂战士#61 melee TARGETED
 1399 hp 20264/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#114@2->paladin_prot:1071, 伊米亚狂战士#61@2->paladin_prot:1071, 伊米亚通灵师#115@4->paladin_prot:1071, 伊米亚狂战士#60@4->paladin_prot:1071
 1400 hp 21690/28894 gap   0.0 moved v 5.3 t 5.3 (gap +10.6) | near: 伊米亚狂战士#60@3->paladin_prot:1071, 伊米亚通灵师#115@3->paladin_prot:1071, 伊米亚通灵师#114@6->paladin_prot:1071, 伊米亚狂战士#61@7->paladin_prot:1071
      1400.4 hit      0 伊米亚通灵师#115 melee TARGETED
 1401 hp 19458/28894 gap   0.0 moved v 8.1 t 8.1 (gap +16.2) | near: 伊米亚狂战士#60@4->paladin_prot:1071, 伊米亚狂战士#61@7->paladin_prot:1071
      1401.1 hit   3546 伊米亚通灵师#114 Shadow Bolt Volley TARGETED
      1401.8 hit   3281 伊米亚狂战士#60 melee TARGETED
      1401.8 hit   1947 伊米亚狂战士#60 melee TARGETED
 1402 hp 19458/28894 gap   0.0 moved v 8.0 t 8.0 (gap +16.0) | near: 伊米亚狂战士#60@4->paladin_prot:1071, 伊米亚狂战士#61@8->paladin_prot:1071
 1403 hp  7755/28894 gap   0.0 moved v 2.6 t 2.6 (gap +5.2) | near: 伊米亚狂战士#60@2->paladin_prot:1071, 伊米亚狂战士#61@3->paladin_prot:1071
      1403.1 hit   5359 伊米亚通灵师#115 Shadow Bolt Volley TARGETED
      1403.3 hit   3173 伊米亚狂战士#60 melee TARGETED
      1403.3 hit   2460 伊米亚狂战士#60 melee TARGETED
      1403.7 hit   3567 伊米亚狂战士#61 melee TARGETED
      1403.7 hit   1985 伊米亚狂战士#61 melee TARGETED
 1404 hp  1940/28894 gap   0.0 moved v 1.1 t 1.1 (gap +2.1) | near: 伊米亚狂战士#60@1->paladin_prot:1071, 伊米亚狂战士#61@2->paladin_prot:1071, 伊米亚通灵师#115@8->paladin_prot:1071
      1404.4 hit   2868 伊米亚通灵师#114 Shadow Bolt TARGETED
      1404.8 hit   2947 伊米亚狂战士#60 melee TARGETED
 1405 hp 11128/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@1->paladin_prot:1071, 伊米亚狂战士#61@1->paladin_prot:1071, 伊米亚通灵师#115@3->paladin_prot:1071
      1405.0 hit      0 伊米亚通灵师#117 Shadow Bolt CAST(on him; meleeing priest_disc:1072)
 1406 hp 10053/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#61@1->paladin_prot:1071, 伊米亚狂战士#60@2->paladin_prot:1071, 伊米亚通灵师#115@3->paladin_prot:1071, 伊米亚黑暗萨满祭司#55@8->paladin_prot:1071
      1406.1 hit   1499 伊米亚狂战士#61 melee TARGETED
      1406.1 hit    578 伊米亚狂战士#61 melee TARGETED
      1406.3 hit    494 伊米亚狂战士#60 melee TARGETED
 1407 hp 10053/28894 gap   0.0 moved v 1.1 t 1.1 (gap +2.2) | near: 伊米亚黑暗萨满祭司#55@1->paladin_prot:1071, 伊米亚狂战士#61@2->paladin_prot:1071, 伊米亚狂战士#60@2->paladin_prot:1071, 伊米亚通灵师#115@3->paladin_prot:1071
 1408 hp     0/24524 gap   0.0 moved v 0.4 t 0.4 (gap +0.9) | near: 伊米亚通灵师#115@2->mage_fire:1074, 伊米亚黑暗萨满祭司#55@5->priest_disc:1072, 伊米亚狂战士#60@6->priest_disc:1072, 伊米亚狂战士#61@6->405
      1408.1 hit   3039 伊米亚狂战士#60 melee TARGETED
      1408.2 hit   2304 伊米亚狂战士#60 melee TARGETED
      1408.4 hit   2770 伊米亚狂战士#61 melee TARGETED
      1408.4 hit   2123 伊米亚狂战士#61 melee TARGETED
   damage in window: TARGETED 伊米亚狂战士 melee 33892 (68%); TARGETED 伊米亚通灵师 Shadow Bolt Volley 8905 (18%); TARGETED 伊米亚通灵师 Shadow Bolt 6920 (14%); TARGETED 伊米亚通灵师 melee 0 (0%); CAST 伊米亚通灵师 Shadow Bolt 0 (0%)
   gap 0.0 yd at 1393 s -> 0.0 at death; closed by the victim -44.0 yd, by the tank -44.0 yd
```

### 3. q15/realm8 1425 s (23:45) priest_disc:1072

```
== priest_disc:1072 died at 1425.4 s; tank paladin_prot:1071; window 1410.4-1425.4 s
 1410 hp 17050/17050 gap  43.6
 1411 hp 17050/17050 gap  43.6 moved v 0.0 t 0.0 (gap -0.0)
 1412 hp 17050/17050 gap  43.6 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#61@8->405, 伊米亚狂战士#60@8->shaman_elemental:1075
 1413 hp 17050/17050 gap  43.6 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#61@0->405, 伊米亚狂战士#60@1->shaman_elemental:1075
 1414 hp 17050/17050 gap  43.6 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@7->shaman_elemental:1075, 伊米亚狂战士#61@7->405
 1415 hp 17050/17050 gap  43.6 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@7->shaman_elemental:1075, 伊米亚黑暗萨满祭司#55@9->mage_fire:1074, 伊米亚狂战士#61@10->406
 1416 hp 17050/17050 gap  43.6 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚黑暗萨满祭司#55@5->mage_fire:1074, 伊米亚狂战士#60@7->shaman_elemental:1075, 伊米亚狂战士#61@10->406
 1417 hp 17050/17050 gap  43.6 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚黑暗萨满祭司#55@5->mage_fire:1074, 伊米亚狂战士#60@7->shaman_elemental:1075, 伊米亚狂战士#61@10->406
 1418 hp 17050/17050 gap  48.6 moved v 5.0 t 0.0 (gap +5.0) | near: 伊米亚狂战士#60@2->shaman_elemental:1075, 伊米亚狂战士#61@5->406, 伊米亚黑暗萨满祭司#55@6->shaman_elemental:1075
      1418.6 hit      0 伊米亚通灵师#117 Shadow Bolt TARGETED
 1419 hp 17050/17050 gap  48.6 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@2->shaman_elemental:1075, 伊米亚狂战士#61@5->406, 伊米亚黑暗萨满祭司#55@6->shaman_elemental:1075
 1420 hp 17050/17050 gap  48.6 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#60@2->priest_disc:1072, 伊米亚狂战士#61@5->406, 伊米亚黑暗萨满祭司#55@6->shaman_elemental:1075
 1421 hp 17050/17050 gap  48.6 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚狂战士#61@1->406, 伊米亚狂战士#60@2->priest_disc:1072, 伊米亚黑暗萨满祭司#55@6->shaman_elemental:1075
      1421.4 hit   2497 伊米亚狂战士#60 melee TARGETED
 1422 hp 14553/17050 gap  48.2 moved v 0.7 t 0.0 (gap -0.5) | near: 伊米亚狂战士#60@0->priest_disc:1072, 伊米亚黑暗萨满祭司#55@5->shaman_elemental:1075, 伊米亚狂战士#61@6->407
 1423 hp 14553/17050 gap  50.4 moved v 2.2 t 0.0 (gap +2.2) | near: 伊米亚狂战士#60@2->priest_disc:1072, 伊米亚狂战士#61@7->407, 伊米亚黑暗萨满祭司#55@8->shaman_elemental:1075
      1423.4 hit      0 伊米亚狂战士#60 melee TARGETED
      1423.4 hit   1359 伊米亚狂战士#60 melee TARGETED
      1423.6 hit   9590 伊米亚狂战士#61 melee TARGETED
 1424 hp  4821/17050 gap  51.9 moved v 1.5 t 0.0 (gap +1.5) | near: 伊米亚狂战士#60@1->priest_disc:1072, 伊米亚狂战士#61@2->priest_disc:1072, 伊米亚黑暗萨满祭司#55@5->shaman_elemental:1075
      1424.2 hit   2845 伊米亚狂战士#61 melee TARGETED
 1425 hp  1976/17050 gap  53.9 moved v 2.0 t 0.0 (gap +1.9) | near: 伊米亚狂战士#61@1->mage_fire:1074, 伊米亚狂战士#60@2->priest_disc:1072
      1425.4 hit   3081 伊米亚狂战士#60 melee TARGETED
   damage in window: TARGETED 伊米亚狂战士 melee 19372 (100%); TARGETED 伊米亚通灵师 Shadow Bolt 0 (0%)
   gap 53.9 yd at 1425 s -> 53.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 4. q15/realm8 1433 s (23:53) rogue_assassination:1073

```
== rogue_assassination:1073 died at 1433.2 s; tank paladin_prot:1071; window 1418.2-1433.2 s
 1418 hp 16061/18524 gap  11.4 | near: 伊米亚通灵师#117@6->priest_disc:1072
 1419 hp 16061/18524 gap  11.4 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@6->priest_disc:1072
      1419.2 hit   3334 伊米亚通灵师#117 melee TARGETED
 1420 hp 12727/18524 gap  13.8 moved v 2.5 t 0.0 (gap +2.5) | near: 伊米亚通灵师#117@4->rogue_assassination:1073
 1421 hp 12727/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@4->rogue_assassination:1073
      1421.2 hit   4566 伊米亚通灵师#117 melee TARGETED
 1422 hp  8161/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@4->rogue_assassination:1073
 1423 hp  9451/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@4->rogue_assassination:1073
 1424 hp  9451/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@4->rogue_assassination:1073
 1425 hp  9451/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@4->rogue_assassination:1073
 1426 hp  9451/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@4->rogue_assassination:1073
 1427 hp  9451/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@3->rogue_assassination:1073
      1427.2 hit   2053 伊米亚通灵师#117 melee TARGETED
 1428 hp  7398/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@3->rogue_assassination:1073
 1429 hp  7398/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@3->rogue_assassination:1073
 1430 hp  7398/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@3->rogue_assassination:1073
 1431 hp  7398/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@3->rogue_assassination:1073
 1432 hp  7398/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@3->rogue_assassination:1073
 1433 hp  7398/18524 gap  13.8 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@3->rogue_assassination:1073
      1433.2 hit   8250 伊米亚通灵师#117 melee TARGETED
   damage in window: TARGETED 伊米亚通灵师 melee 18203 (100%)
   gap 13.8 yd at 1420 s -> 13.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 5. q15/realm8 1479 s (24:39) paladin_prot:1071

```
== paladin_prot:1071 died at 1479.7 s; tank paladin_prot:1071; window 1464.7-1479.7 s
 1464 hp  1839/24524 gap   0.0 | tank did: loot roll
 1465 hp  1878/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: righteous fury
 1466 hp  1878/24524 gap   0.0 moved v 6.8 t 6.8 (gap +13.5) | tank did: add all loot
 1467 hp  1917/24524 gap   0.0 moved v 8.1 t 8.1 (gap +16.1) | tank did: reach melee
 1468 hp 24524/24524 gap   0.0 moved v 6.7 t 6.7 (gap +13.4)
 1469 hp 24524/24524 gap   0.0 moved v 8.1 t 8.1 (gap +16.1) | near: 伊米亚通灵师#117@8->paladin_prot:1071
      1469.5 hit   4769 伊米亚通灵师#117 Shadow Bolt TARGETED
 1470 hp 19755/24524 gap   0.0 moved v 1.6 t 1.6 (gap +3.2) | near: 伊米亚通灵师#117@6->paladin_prot:1071 | tank did: holy shield
      1470.3 hit   1812 伊米亚黑暗萨满祭司#56 melee TARGETED
 1471 hp 17943/24524 gap   0.0 moved v 5.3 t 5.3 (gap +10.6) | near: 伊米亚黑暗萨满祭司#56@1->paladin_prot:1071, 伊米亚通灵师#117@2->paladin_prot:1071 | tank did: tank face
      1471.3 hit   2315 伊米亚通灵师#117 melee TARGETED
 1472 hp 15628/24524 gap   0.0 moved v 2.3 t 2.3 (gap +4.6) | near: 伊米亚黑暗萨满祭司#56@1->paladin_prot:1071, 伊米亚通灵师#117@3->paladin_prot:1071
      1472.3 hit   1187 伊米亚黑暗萨满祭司#56 melee TARGETED
      1472.7 hit   4555 伊米亚通灵师#116 Shadow Bolt TARGETED
 1473 hp  9886/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚黑暗萨满祭司#56@1->paladin_prot:1071, 伊米亚通灵师#117@3->paladin_prot:1071
      1473.3 hit   1651 伊米亚通灵师#117 melee TARGETED
 1474 hp  8235/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚黑暗萨满祭司#56@1->paladin_prot:1071, 伊米亚通灵师#117@2->paladin_prot:1071
 1475 hp  8235/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚黑暗萨满祭司#56@1->paladin_prot:1071, 伊米亚通灵师#117@2->paladin_prot:1071
      1475.3 hit   1504 伊米亚通灵师#117 melee TARGETED
 1476 hp  6731/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚黑暗萨满祭司#56@1->paladin_prot:1071, 伊米亚通灵师#117@2->paladin_prot:1071
 1477 hp  6731/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚黑暗萨满祭司#56@1->paladin_prot:1071, 伊米亚通灵师#117@2->paladin_prot:1071
 1478 hp  6731/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@2->paladin_prot:1071, 伊米亚黑暗萨满祭司#56@3->paladin_prot:1071 | tank did: holy shield
      1478.7 hit   5453 伊米亚通灵师#117 Shadow Bolt Volley TARGETED
      1478.9 hit    664 伊米亚黑暗萨满祭司#56 melee TARGETED
 1479 hp   614/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚通灵师#117@2->paladin_prot:1071, 伊米亚黑暗萨满祭司#56@3->paladin_prot:1071, World Trigger (Not Immune NPC)#197@10->0
      1479.7 hit   4436 伊米亚通灵师#116 Shadow Bolt TARGETED
   damage in window: TARGETED 伊米亚通灵师 Shadow Bolt 13760 (49%); TARGETED 伊米亚通灵师 melee 5470 (19%); TARGETED 伊米亚通灵师 Shadow Bolt Volley 5453 (19%); TARGETED 伊米亚黑暗萨满祭司 melee 3663 (13%)
   gap 0.0 yd at 1464 s -> 0.0 at death; closed by the victim -38.8 yd, by the tank -38.8 yd
```

