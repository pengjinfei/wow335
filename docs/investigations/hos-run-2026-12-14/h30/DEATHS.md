# 死亡表：docs/investigations/hos-run-2026-12-14/h30

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h30/realm4 | 1759 s (29:19) | rogue_assassination:1143 | gossip 1660 Brann: start the Tribunal of Ages (9 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 17965 (94%); SPLASH 卡德拉克 Glare of the Tribunal 1116 (6%); SPLASH 灼热凝视 Searing Gaze 67 (0%)<br>gap 24.2 yd at 1750 s -> 16.6 at death; closed by the victim +7.6 yd, by the tank +0.0 yd | replay/h30-realm4.html#t=1756 ([截图](replay/h30-realm4-1756.png)) | 盗贼追唤雷者 #334/#335 上了楼梯：1752–1756 s 在 (930,378,z207.4)，离房间集合点约 28 码、离坦克 16.6 码；新一波三只护卫从楼梯下来正好落在它身上，1756–1759 三刀 13.5k+4.4k（与 h28 realm8 同一根因：近战目标是楼梯上的唤雷者） | 恢复第 33 项（h31 用 ws-hos-1215b 复跑）：h28 二进制 16 场 2 死都是这一根因 |

## 逐次倒推

### 1. h30/realm4 1759 s (29:19) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1759.4 s; tank paladin_prot:1141; window 1744.4-1759.4 s
 1744 hp 18457/18524 gap   6.3 | near: 灼热凝视#343@2->0, 黑暗符文保卫者#340@3->paladin_prot:1141, 铁魔像看守者#342@6->paladin_prot:1141 | tank did: tribunal flee searing gaze
      1744.6 hit     67 灼热凝视#343 Searing Gaze SPLASH(on -)
 1745 hp 18457/18524 gap  19.7 moved v 7.9 t 7.4 (gap +14.4) | near: 铁魔像看守者#342@9->paladin_prot:1141, 黑暗符文唤雷者#334@9->shaman_elemental:1145
 1746 hp 18457/18524 gap  16.7 moved v 3.5 t 0.7 (gap -3.1) | near: 灼热凝视#343@7->0, 黑暗符文唤雷者#335@9->shaman_elemental:1145, 黑暗符文唤雷者#334@9->shaman_elemental:1145 | tank did: tank face
 1747 hp 18457/18524 gap  19.9 moved v 3.4 t 0.0 (gap +3.3) | near: 黑暗符文唤雷者#334@7->shaman_elemental:1145, 黑暗符文唤雷者#335@9->shaman_elemental:1145
 1748 hp 17906/18524 gap  19.7 moved v 2.6 t 0.0 (gap -0.3) | near: 黑暗符文唤雷者#334@6->shaman_elemental:1145, 黑暗符文唤雷者#335@6->shaman_elemental:1145, 灼热凝视#343@9->0
      1748.4 hit    551 卡德拉克#282 Glare of the Tribunal SPLASH(on 0)
 1749 hp 17906/18524 gap  18.2 moved v 4.1 t 0.0 (gap -1.5) | near: 黑暗符文唤雷者#335@6->shaman_elemental:1145, 灼热凝视#343@7->0, 黑暗符文唤雷者#334@8->shaman_elemental:1145
 1750 hp 17906/18524 gap  24.2 moved v 6.1 t 0.0 (gap +6.0) | near: 黑暗符文唤雷者#335@1->shaman_elemental:1145, 黑暗符文唤雷者#334@5->priest_disc:1142
 1751 hp 17906/18524 gap  21.7 moved v 3.6 t 0.0 (gap -2.4) | near: 黑暗符文唤雷者#335@3->shaman_elemental:1145, 黑暗符文唤雷者#334@4->priest_disc:1142
 1752 hp 17906/18524 gap  14.5 moved v11.5 t 0.0 (gap -7.2) | near: 灼热凝视#343@8->0 | tank did: shield of righteousness
 1753 hp 17906/18524 gap  16.6 moved v 3.7 t 0.0 (gap +2.1)
 1754 hp 17906/18524 gap  12.8 moved v 5.6 t 0.0 (gap -3.9) | near: 灼热凝视#343@6->0
 1755 hp 17906/18524 gap  12.8 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#343@6->0
      1755.8 hit    565 卡德拉克#282 Glare of the Tribunal SPLASH(on 0)
 1756 hp 12806/18524 gap  16.6 moved v 4.5 t 0.0 (gap +3.8) | near: 黑暗符文保卫者#349@1->priest_disc:1142, 黑暗符文保卫者#351@1->priest_disc:1142, 黑暗符文保卫者#350@1->rogue_assassination:1143
      1756.0 hit   4535 黑暗符文保卫者#350 melee TARGETED
 1757 hp  3788/18524 gap  16.6 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#350@1->rogue_assassination:1143, 黑暗符文保卫者#349@3->rogue_assassination:1143, 黑暗符文保卫者#351@3->rogue_assassination:1143
      1757.3 hit   4089 黑暗符文保卫者#349 melee TARGETED
      1757.3 hit   4929 黑暗符文保卫者#351 melee TARGETED
 1758 hp  3788/18524 gap  16.6 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#350@1->rogue_assassination:1143, 黑暗符文保卫者#349@3->rogue_assassination:1143, 黑暗符文保卫者#351@3->rogue_assassination:1143 | tank did: holy shield
 1759 hp     0/16384 gap  16.6 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#350@0->priest_disc:1142, 黑暗符文保卫者#349@5->priest_disc:1142, 黑暗符文保卫者#351@5->priest_disc:1142
      1759.4 hit   4412 黑暗符文保卫者#349 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 17965 (94%); SPLASH 卡德拉克 Glare of the Tribunal 1116 (6%); SPLASH 灼热凝视 Searing Gaze 67 (0%)
   gap 24.2 yd at 1750 s -> 16.6 at death; closed by the victim +7.6 yd, by the tank +0.0 yd
```

