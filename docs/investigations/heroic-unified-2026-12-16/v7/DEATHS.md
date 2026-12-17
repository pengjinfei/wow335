# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/../../wow335-data/investigations/heroic-unified-2026-12-16/v7

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | v7/realm6 | 1917 s (31:57) | shaman_elemental:1145 | gossip 1660 Brann: start the Tribunal of Ages (28 yd) | damage in window: SPLASH 黑暗符文保卫者 Cleave 8910 (54%); TARGETED 铁魔像看守者 melee 7522 (46%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)<br>gap 16.5 yd at 1906 s -> 4.1 at death; closed by the victim +1.0 yd, by the tank +11.4 yd | replay/v7-realm6.html#t=1914 ([截图](replay/v7-realm6-1914.png)) | 审判庭后段，场上同时有 3 只黑暗符文唤雷者站在楼梯上对坦克读闪电箭（坦克 1907–1914 跌到 12.2%，其中唤雷者的 59863 一段 14538）、2 只保卫者在坦克身上、1 只铁魔像看守者。看守者从 1906.9 起一直近战萨满，10.7 秒里三下 7522；坦克 1910.1 对萨满放了正义防御，看守者没有离开萨满。1916.6、1916.9 坦克身上两只保卫者的顺劈各溅到萨满一次（4307、4603），萨满当时离坦克 4.1 码，1917.6 看守者补死。萨满最后 12 秒没有收到任何治疗，牧师在全力抬 12% 的坦克（回放面板在读苦修，坦克 8029/28894，两个嘲讽各剩 4–5 秒）。真人：先打断或击杀楼梯上的唤雷者；非坦克不站在保卫者正面。回放 1914 秒截图已看：三只唤雷者在西北楼梯上同时读闪电箭，红线指向坦克，萨满贴在坦克旁边。 | 验收期间不改。与本轮六项改动无关。证据: 事件流 1910.1 的正义防御目标就是萨满，走的是改前就有的“队友被近战”分支；修法 F 只在有人低于 45% 时挡给高血者的盾，这里低血的是坦克，牧师一直在治疗坦克。这是岩石大厅审判庭本轮第二次死人（v1 盗贼、v7 萨满），两次都有“非坦克站在保卫者正面吃顺劈”。列为岩石大厅首要待修：唤雷者自由读条、看守者接不走、顺劈溅射。 |

## 逐次倒推

### 1. v7/realm6 1917 s (31:57) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1917.6 s; tank paladin_prot:1141; window 1902.6-1917.6 s
 1902 hp 16264/17239 gap   8.8 | near: 黑暗符文保卫者#376@7->priest_disc:1142, 黑暗符文保卫者#375@8->priest_disc:1142 | tank did: tank assist
 1903 hp 16264/17239 gap   5.7 moved v 5.6 t 6.1 (gap -8.5) | near: 黑暗符文保卫者#377@4->paladin_prot:1141 | tank did: judgement of wisdom
 1904 hp 16264/17239 gap  10.4 moved v 0.0 t 5.4 (gap +4.7) | near: 黑暗符文保卫者#377@8->paladin_prot:1141 | tank did: tank assist
      1904.0 hit      0 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
 1905 hp 16264/17239 gap  13.2 moved v 0.0 t 3.0 (gap +2.8)
 1906 hp 16264/17239 gap  16.5 moved v 0.0 t 3.6 (gap +3.3) | near: 铁魔像看守者#378@6->priest_disc:1142
      1906.9 hit      0 铁魔像看守者#378 melee TARGETED
 1907 hp 16264/17239 gap  15.9 moved v 0.0 t 3.4 (gap -0.6) | near: 铁魔像看守者#378@3->shaman_elemental:1145 | tank did: tribunal flee dark matter
 1908 hp 16264/17239 gap  14.8 moved v 0.0 t 6.6 (gap -1.1) | near: 铁魔像看守者#378@3->shaman_elemental:1145
      1908.9 hit   1553 铁魔像看守者#378 melee TARGETED
 1909 hp 14711/17239 gap  14.9 moved v 0.0 t 0.7 (gap +0.1) | near: 铁魔像看守者#378@3->shaman_elemental:1145
 1910 hp 14711/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#378@4->paladin_prot:1141 | tank did: tank assist
 1911 hp 14711/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: consecration
 1912 hp 14711/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0)
 1913 hp 14711/17239 gap  14.9 moved v 0.0 t 0.0 (gap -0.0)
 1914 hp 14711/17239 gap  11.7 moved v 0.0 t 3.2 (gap -3.2) | near: 铁魔像看守者#378@8->shaman_elemental:1145
 1915 hp 11781/17239 gap   8.4 moved v 0.0 t 3.3 (gap -3.3) | near: 铁魔像看守者#378@5->shaman_elemental:1145, 黑暗符文保卫者#375@10->paladin_prot:1141
      1915.6 hit   2930 铁魔像看守者#378 melee TARGETED
 1916 hp  7474/17239 gap   4.6 moved v 0.6 t 3.3 (gap -3.8) | near: 铁魔像看守者#378@2->shaman_elemental:1145, 黑暗符文保卫者#375@6->paladin_prot:1141, 黑暗符文保卫者#376@9->paladin_prot:1141 | tank did: holy shield
      1916.6 hit   4307 黑暗符文保卫者#376 Cleave SPLASH(on paladin_prot:1141)
      1916.9 hit   4603 黑暗符文保卫者#375 Cleave SPLASH(on paladin_prot:1141)
 1917 hp     0/14149 gap   4.1 moved v 7.1 t 0.0 (gap -0.5) | near: 铁魔像看守者#378@4->paladin_prot:1141
      1917.6 hit   3039 铁魔像看守者#378 melee TARGETED
   damage in window: SPLASH 黑暗符文保卫者 Cleave 8910 (54%); TARGETED 铁魔像看守者 melee 7522 (46%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)
   gap 16.5 yd at 1906 s -> 4.1 at death; closed by the victim +1.0 yd, by the tank +11.4 yd
```

