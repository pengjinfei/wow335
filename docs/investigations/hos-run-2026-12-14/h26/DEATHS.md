# 死亡表：docs/investigations/hos-run-2026-12-14/h26

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h26/realm4 | 902 s (15:02) | mage_fire:1144 | pack 620 10xCrystalline Shardling (36 yd) | damage in window: member shaman_elemental:1145 Shatter 7425 (45%); CAST 克莱斯塔卢斯 Ground Spike 6223 (38%); member paladin_prot:1141 Shatter 2869 (17%); CAST 克莱斯塔卢斯 Boulder Toss 0 (0%)<br>gap 18.6 yd at 888 s -> 18.0 at death; closed by the victim +0.6 yd, by the tank +0.0 yd | replay/h26-realm4.html#t=899 ([截图](replay/h26-realm4-899.png)) | 碎裂时法师离萨满 20.7 码、离坦克 18.8 码（采样位置；Playerbots.log 的 app_ms 是服务器时钟，比事件时间约快 5–6 s，先前"散开起步晚"是对错了时钟）。碎裂 30 码线性衰减，20 码仍吃 7.4k+2.9k，再被地刺 6.2k 打死；散开最后一步 ground_rejected=19、无更好点（被墙限制） | 本批不修：预散 25 码、15 码步长已试无效（记忆 hos-krystallus-shatter-2026-11-15），这次散到墙边仍在 30 码内；遗留。候选：碎裂前后治疗优先补被碎裂打到的人（牧师当时离法师 39 码） |
| 2 | h26/realm7 | 447 s (7:27) | mage_fire:1144 | pack 196 1xUnrelenting Construct (8 yd) | damage in window: SPLASH 黑暗符文施法者 Forked Lightning 14837 (73%); TARGETED 黑暗符文战士 melee 5386 (27%)<br>gap 17.2 yd at 436 s -> 6.0 at death; closed by the victim +0.0 yd, by the tank +11.2 yd | replay/h26-realm7.html#t=444 ([截图](replay/h26-realm7-444.png)) | 全队叠在 202 组集合点 (1060,667) 与坦克同处；施法者叉状闪电是 53° / 30 码正面锥形（spell_cone 59152=53，Spell.dbc 目标 24、半径 30 码），打坦克时把身后的牧师/法师/萨满一起打中，法师两发 14.8k；同时 204 组两只战士开打盗贼 | 第 31 项（HoS 层：非坦克远程/治疗在施法者锥形里就侧移出锥，30 码内留在坦克治疗距离）；h22–h26 非坦克每批吃 42–75 发 |

## 逐次倒推

### 1. h26/realm4 902 s (15:02) mage_fire:1144

```
== mage_fire:1144 died at 902.3 s; tank paladin_prot:1141; window 887.3-902.3 s
  887 hp 16473/16473 gap  18.3 | tank did: tank assist
  888 hp 16473/16473 gap  18.6 moved v 1.9 t 4.8 (gap +0.6)
  889 hp 16473/16473 gap  18.6 moved v 0.0 t 0.2 (gap -0.0)
      889.0 hit      0 克莱斯塔卢斯#92 Boulder Toss CAST(on him; meleeing 0)
  890 hp 16473/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
  891 hp 16473/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
  892 hp 16473/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
  893 hp 16473/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
  894 hp 16473/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
  895 hp 16473/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0) | tank did: drop target
  896 hp 16473/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
      896.9 hit   2869 paladin_prot:1141#141 Shatter member
      896.9 hit   7425 shaman_elemental:1145#145 Shatter member
  897 hp  6179/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
  898 hp  6179/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
  899 hp  6179/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
  900 hp  6179/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
  901 hp  6179/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
  902 hp     0/13453 gap  18.0 moved v 1.8 t 0.0 (gap -0.6)
      902.3 hit   6223 克莱斯塔卢斯#92 Ground Spike CAST(on him; meleeing paladin_prot:1141)
   damage in window: member shaman_elemental:1145 Shatter 7425 (45%); CAST 克莱斯塔卢斯 Ground Spike 6223 (38%); member paladin_prot:1141 Shatter 2869 (17%); CAST 克莱斯塔卢斯 Boulder Toss 0 (0%)
   gap 18.6 yd at 888 s -> 18.0 at death; closed by the victim +0.6 yd, by the tank +0.0 yd
```

### 2. h26/realm7 447 s (7:27) mage_fire:1144

```
== mage_fire:1144 died at 447.5 s; tank paladin_prot:1141; window 432.5-447.5 s
  432 hp 16473/16473 gap  11.8 | tank did: pull start
  433 hp 16473/16473 gap   4.3 moved v 7.6 t 0.0 (gap -7.5)
  434 hp 16473/16473 gap   4.1 moved v 4.0 t 4.3 (gap -7.5)
  435 hp 16473/16473 gap  12.1 moved v 0.0 t 8.1 (gap +8.0)
  436 hp 16473/16473 gap  17.2 moved v 0.0 t 5.1 (gap +5.1)
  437 hp 16473/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0) | tank did: pull end
  438 hp 16473/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文战士#25@7->paladin_prot:1141
  439 hp 16473/16473 gap  11.8 moved v 0.0 t 5.6 (gap -5.5) | near: 黑暗符文战士#25@7->paladin_prot:1141 | tank did: righteous defense
  440 hp 16473/16473 gap   4.5 moved v 0.0 t 8.0 (gap -7.3) | near: 黑暗符文战士#25@7->paladin_prot:1141
  441 hp 16473/16473 gap   7.3 moved v 0.0 t 8.0 (gap +2.8) | near: 黑暗符文战士#25@7->paladin_prot:1141 | tank did: hand of reckoning
  442 hp 16473/16473 gap   7.6 moved v 0.0 t 0.4 (gap +0.3) | near: 黑暗符文战士#25@7->paladin_prot:1141 | tank did: set facing
  443 hp 16473/16473 gap  10.6 moved v 0.0 t 3.1 (gap +3.1) | near: 黑暗符文战士#25@8->paladin_prot:1141, 黑暗符文战士#23@8->shaman_elemental:1145, 黑暗符文施法者#30@10->paladin_prot:1141 | tank did: judgement of wisdom
  444 hp 16473/16473 gap   6.0 moved v 0.0 t 5.0 (gap -4.6) | near: 黑暗符文战士#23@5->shaman_elemental:1145, 黑暗符文战士#25@8->paladin_prot:1141, 黑暗符文战士#24@9->paladin_prot:1141, 黑暗符文施法者#30@10->paladin_prot:1141
  445 hp 16473/16473 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文战士#23@5->shaman_elemental:1145, 黑暗符文战士#24@6->mage_fire:1144, 黑暗符文战士#25@8->paladin_prot:1141, 黑暗符文施法者#30@10->paladin_prot:1141 | tank did: tank assist
      445.3 hit   5386 黑暗符文战士#24 melee TARGETED
      445.9 hit   7142 黑暗符文施法者#30 Forked Lightning SPLASH(on paladin_prot:1141)
  446 hp  3945/16473 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文战士#24@3->mage_fire:1144, 黑暗符文战士#23@5->paladin_prot:1141, 黑暗符文战士#25@8->paladin_prot:1141, 黑暗符文施法者#30@9->paladin_prot:1141
  447 hp  3945/16473 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文战士#24@3->mage_fire:1144, 黑暗符文战士#23@5->paladin_prot:1141, 黑暗符文战士#25@8->paladin_prot:1141, 黑暗符文施法者#30@9->paladin_prot:1141
      447.5 hit   7695 黑暗符文施法者#29 Forked Lightning SPLASH(on shaman_elemental:1145)
   damage in window: SPLASH 黑暗符文施法者 Forked Lightning 14837 (73%); TARGETED 黑暗符文战士 melee 5386 (27%)
   gap 17.2 yd at 436 s -> 6.0 at death; closed by the victim +0.0 yd, by the tank +11.2 yd
```

