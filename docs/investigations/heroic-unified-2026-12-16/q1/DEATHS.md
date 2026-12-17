# 死亡表：/Users/pengjinfei/IdeaProjects/github/wow335/../wow335-data/investigations/heroic-unified-2026-12-16/q1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | q1/realm5 | 723 s (12:03) | mage_fire:1094 | pack 560 1xAhn'kahar Web Winder, 1xAhn'kahar Slasher, 1xAhn'kahar Spell Flinger, 1xDeep Crawler (38 yd) | damage in window: TARGETED 安卡哈爆法者 melee 5814 (29%); TARGETED 安卡哈织网者 melee 5813 (29%); TARGETED 安卡哈切碎者 melee 4431 (22%); CAST 安卡哈织网者 Web Grab 4112 (20%)<br>gap 41.0 yd at 723 s -> 41.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/q1-realm5.html#t=720 ([截图](replay/q1-realm5-720.png)) | 安卡赫特 pack 560 附近，队伍脱战行进。713–717 秒领队往回走了约 35 码，718 秒起法师自己朝另一个方向走，离坦克 26–41 码，走上了东侧的桥。723.2 秒织网者的蛛网抓取把她拉到怪堆里，0.4 秒内爆法者、织网者、切碎者三下近战 16058，满血死亡。回放 720 秒截图已看：坦克、牧师、盗贼、萨满在西侧，法师独自在东边桥上，离右侧几组怪更近，轨迹线显示她走的是和队伍不同的路。真人：跟着坦克走，不独自走到队伍前面或侧面。 | 不在本批改。属于“行进中非坦克先被发现”，蛛网抓取是安卡赫特的已知遗留项（12-13 结项时列着）。不经过本轮四项改动：没有拉怪、没有控制、她不是治疗。证据: `creature_engage` 之前队伍 `team_stage:out_of_combat`，从抓取到死亡 0.4 秒。没查清：她为什么走了和队伍不同的路（跟随的寻路还是别的动作）。 |

## 逐次倒推

### 1. q1/realm5 723 s (12:03) mage_fire:1094

```
== mage_fire:1094 died at 723.6 s; tank paladin_prot:1091; window 708.6-723.6 s
  708 hp 16473/16473 gap   2.5 | near: 安卡哈群行蛛之卵#154@10->0
  709 hp 16473/16473 gap   2.5 moved v 0.0 t 0.0 (gap -0.0) | near: 安卡哈群行蛛之卵#154@10->0
  710 hp 16473/16473 gap   2.5 moved v 0.0 t 0.0 (gap -0.0) | near: 安卡哈群行蛛之卵#154@10->0
  711 hp 16473/16473 gap   2.5 moved v 0.0 t 0.0 (gap -0.0) | near: 安卡哈群行蛛之卵#154@10->0
  712 hp 16473/16473 gap   2.5 moved v 0.0 t 0.0 (gap -0.0) | near: 安卡哈群行蛛之卵#154@10->0
  713 hp 16473/16473 gap   6.3 moved v 0.0 t 7.6 (gap +3.8) | near: 安卡哈群行蛛之卵#154@10->0 | tank did: dungeon run advance
  714 hp 16473/16473 gap  14.2 moved v 0.0 t 8.1 (gap +7.9) | near: 安卡哈群行蛛之卵#154@10->0
  715 hp 16473/16473 gap  22.1 moved v 0.0 t 8.0 (gap +8.0) | near: 安卡哈群行蛛之卵#154@10->0
  716 hp 16473/16473 gap  29.7 moved v 0.0 t 8.0 (gap +7.6) | near: 安卡哈群行蛛之卵#154@10->0
  717 hp 16473/16473 gap  35.7 moved v 0.0 t 6.6 (gap +6.0) | near: 安卡哈群行蛛之卵#154@10->0
  718 hp 16473/16473 gap  28.8 moved v 7.5 t 4.6 (gap -7.2) | near: 安卡哈群行蛛之卵#154@5->0, 安卡哈守护者之卵#162@9->0 | tank did: dungeon run advance
  719 hp 16473/16473 gap  26.3 moved v 7.5 t 8.1 (gap -3.7) | near: 安卡哈群行蛛之卵#154@8->0
  720 hp 16473/16473 gap  28.0 moved v 7.5 t 7.9 (gap +0.6)
  721 hp 16473/16473 gap  30.1 moved v 7.4 t 6.1 (gap +1.7)
  722 hp 16473/16473 gap  31.0 moved v 5.1 t 2.4 (gap +0.8)
  723 hp 12361/16473 gap  41.0 moved v 6.5 t 5.4 (gap +10.1) | tank did: dungeon run advance
      723.2 hit   4112 安卡哈织网者#49 Web Grab CAST(on him; meleeing 0)
      723.5 hit   5814 安卡哈爆法者#65 melee TARGETED
      723.6 hit   5813 安卡哈织网者#49 melee TARGETED
      723.6 hit   4431 安卡哈切碎者#56 melee TARGETED
   damage in window: TARGETED 安卡哈爆法者 melee 5814 (29%); TARGETED 安卡哈织网者 melee 5813 (29%); TARGETED 安卡哈切碎者 melee 4431 (22%); CAST 安卡哈织网者 Web Grab 4112 (20%)
   gap 41.0 yd at 723 s -> 41.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

