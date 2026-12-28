# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/lfull1193

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | lfull1193/realm7 | 1832 s (30:32) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (25 yd) | damage in window: SPLASH 黑暗符文保卫者 Cleave 9060 (40%); TARGETED 黑暗符文唤雷者 Lightning Bolt 9054 (40%); CAST 黑暗符文保卫者 Charge 2842 (13%); SPLASH 卡德拉克 Glare of the Tribunal 1779 (8%)<br>gap 27.9 yd at 1821 s -> 6.0 at death; closed by the victim +1.5 yd, by the tank +20.1 yd | replay/lfull1193-realm7.html#t=1829 ([截图](replay/lfull1193-realm7-1829.png)) | 法师的火球反超坦克仇恨，护卫者 #334 转打站在萨满旁边 4 码的法师；坦克两个嘲讽都在冷却（约 6 秒），走过去救，另两只护卫者跟着来，萨满同时在三只的顺劈范围里 | 只记账（H5-72 同类，法庭怪潮）。12 秒里吃两发闪电箭 9054、一次冲锋 2842、两记顺劈 9060；牧师每个公共冷却都在用，先救了 12056 血的盗贼和坦克。躲顺劈规则当拍就触发，16 个够得着的落点只有正东 14 码一个是干净的，原地不动三只也都够得着他。证据: events.tsv 1829.6–1832.6 秒怪的位置、朝向和目标，HoSActions.cpp TribunalStepOutOfCleaveAction 的选点条件逐点重算 |

## 逐次倒推

### 1. lfull1193/realm7 1832 s (30:32) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1832.9 s; tank paladin_prot:1141; window 1817.9-1832.9 s
 1817 hp 17239/17239 gap  26.4
 1818 hp 17239/17239 gap  26.4 moved v 0.0 t 0.0 (gap -0.0)
 1819 hp 17239/17239 gap  26.4 moved v 0.0 t 0.0 (gap -0.0)
 1820 hp 17239/17239 gap  26.4 moved v 0.0 t 2.2 (gap -0.0) | tank did: tribunal flee searing gaze
 1821 hp 16642/17239 gap  27.9 moved v 0.0 t 8.1 (gap +1.5)
      1821.1 hit    597 卡德拉克#278 Glare of the Tribunal SPLASH(on 0)
 1822 hp 16642/17239 gap  25.9 moved v 0.0 t 3.3 (gap -1.9)
 1823 hp 16642/17239 gap  25.0 moved v 2.1 t 2.9 (gap -1.2) | tank did: tribunal return to hold
 1824 hp 16642/17239 gap  21.1 moved v 4.9 t 1.0 (gap -3.9)
 1825 hp 16642/17239 gap  16.7 moved v 2.7 t 5.7 (gap -4.3) | near: 黑暗符文保卫者#334@5->rogue_assassination:1143
      1825.6 hit    573 卡德拉克#278 Glare of the Tribunal SPLASH(on 0)
      1825.7 hit   2842 黑暗符文保卫者#334 Charge CAST(on him; meleeing rogue_assassination:1143)
 1826 hp 13227/17239 gap  17.0 moved v 3.3 t 1.7 (gap +0.2) | near: 黑暗符文保卫者#334@9->paladin_prot:1141 | tank did: hand of reckoning
 1827 hp 13227/17239 gap  17.9 moved v 0.0 t 2.8 (gap +0.9) | near: 黑暗符文保卫者#334@9->paladin_prot:1141 | tank did: reach melee
 1828 hp 11842/17239 gap  18.6 moved v 0.0 t 1.4 (gap +0.6) | near: 黑暗符文保卫者#334@9->paladin_prot:1141 | tank did: tribunal flee searing gaze
      1828.4 hit   4533 黑暗符文唤雷者#329 Lightning Bolt TARGETED
 1829 hp 11842/17239 gap  18.2 moved v 0.0 t 2.0 (gap -0.4) | near: 黑暗符文保卫者#334@9->paladin_prot:1141 | tank did: tank face
 1830 hp 11233/17239 gap  17.4 moved v 0.0 t 0.8 (gap -0.8) | near: 黑暗符文保卫者#334@7->mage_fire:1144 | tank did: tank assist
      1830.2 hit    609 卡德拉克#278 Glare of the Tribunal SPLASH(on 0)
 1831 hp  6712/17239 gap   9.9 moved v 0.1 t 8.1 (gap -7.4) | near: 黑暗符文保卫者#334@5->mage_fire:1144 | tank did: hammer of the righteous
      1831.5 hit   4521 黑暗符文唤雷者#329 Lightning Bolt TARGETED
      1832.0 hit   3790 黑暗符文保卫者#333 Cleave SPLASH(on paladin_prot:1141)
 1832 hp  2922/17239 gap   6.0 moved v 7.5 t 4.2 (gap -3.4) | near: 黑暗符文保卫者#334@3->mage_fire:1144
      1832.9 hit   5270 黑暗符文保卫者#334 Cleave SPLASH(on mage_fire:1144)
   damage in window: SPLASH 黑暗符文保卫者 Cleave 9060 (40%); TARGETED 黑暗符文唤雷者 Lightning Bolt 9054 (40%); CAST 黑暗符文保卫者 Charge 2842 (13%); SPLASH 卡德拉克 Glare of the Tribunal 1779 (8%)
   gap 27.9 yd at 1821 s -> 6.0 at death; closed by the victim +1.5 yd, by the tank +20.1 yd
```

