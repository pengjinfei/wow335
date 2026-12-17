# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/../../wow335-data/investigations/heroic-unified-2026-12-16/f1

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | f1/realm6 | 542 s (9:02) | mage_fire:1179 | summoned 57 soldiers, east (29 yd) | damage in window: DOT 银色神官帕尔崔丝 Holy Fire 6998 (38%); CAST 德莉希亚的回忆 Shadows of the Past 6268 (34%); DOT 德莉希亚的回忆 Waking Nightmare 2872 (15%); CAST 银色神官帕尔崔丝 Holy Smite 1265 (7%); CAST 银色神官帕尔崔丝 Reflective Shield 1205 (6%)<br>gap 32.8 yd at 527 s -> 32.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/f1-realm6.html#t=539 ([截图](replay/f1-realm6-539.png)) | 帕尔崔丝回忆阶段（本场是德莉希亚的回忆）。539.2 清醒梦魇 67677（恐惧，4 秒）打中全队五人，牧师也在其中，事件里五人同时 `aura:on`。法师此前满血 16473。540.0–542.1 的 2.1 秒里：昔日阴影 6268 + 神圣之火 3002、3996 + 梦魇三跳 2872 + 反射盾 623，合计 16.8k，全队被恐惧无人能动。真人：萨满在回忆出现前放战栗图腾，或牧师给人上防护恐惧结界；按机制推断，无攻略出处。回放 539 秒截图已看：法师离坦克 33 码，站位符合该首领的远程站位规则。 | 与本批六项改动无关：致死的 2.1 秒里牧师被恐惧，上盾让路（F）和正义防御（A）都没有执行机会。属于冠军的试炼自身的遗留：回忆的群体恐惧没有任何预防。证据: Spell.dbc 67677 Mechanic=5（恐惧）、持续 4 秒；事件流 539.2 五人同时中该光环。候选：回忆阶段萨满预放战栗图腾（副本层，未做）。 |
| 2 | f1/realm7 | 520 s (8:40) | rogue_assassination:1183 | summoned 68 spirit waves (17 yd) | damage in window: DOT 法瑞克 Defiling Horror 11592 (100%)<br>gap 18.3 yd at 520 s -> 18.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/f1-realm7.html#t=517 ([截图](replay/f1-realm7-517.png)) | 法瑞克战，绝望光环削减治疗量。504 秒牧师自己 29%、盗贼 30%、坦克 55%。牧师 504.0 给自己上盾后，本批的修法 F 第二版把给盗贼的盾判成“最低者是牧师自己、盾不是给她”而挡掉：牧师日志里 `power word: shield on party - USELESS` 连续出现，转而连读 4 次治疗祷言（每次只加约 1k）。盗贼 13 秒没有盾，517.2 亵渎恐惧四跳 11592 把他从 10932 烧死。基线四场同一技能 14 次、无人死亡，那时牧师会立刻给盗贼上盾。回放 517 秒截图已看：全队在法瑞克周围，无走位问题。 | **这次死亡是修法 F 第二版造成的**，已改成第三版（fix2）：盾的目标自己也低于 45% 时照常上盾，只挡“有人低于 45% 时把盾给高于 45% 的另一人”。证据: f1 realm7 牧师动作日志 tick 1073 起该动作 USELESS、1076–1078 连续 `prayer of healing on party - OK`。第三版送独立审查后再编译，下一批带两场映像大厅复验。 |

## 逐次倒推

### 1. f1/realm6 542 s (9:02) mage_fire:1179

```
== mage_fire:1179 died at 542.1 s; tank paladin_prot:1176; window 527.1-542.1 s
  527 hp 11718/16473 gap  32.8
  528 hp 11718/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
      528.1 hit      0 银色神官帕尔崔丝#121 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
      528.1 hit      0 银色神官帕尔崔丝#121 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
  529 hp 11718/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
  530 hp 11718/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
      530.3 hit      0 银色神官帕尔崔丝#121 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
  531 hp 16473/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
      531.0 hit   1265 银色神官帕尔崔丝#121 Holy Smite CAST(on him; meleeing paladin_prot:1176)
  532 hp 16473/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
      532.5 hit    194 银色神官帕尔崔丝#121 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
  533 hp 16279/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: seal of vengeance
  534 hp 16473/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
  535 hp 16473/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
      535.5 hit    194 银色神官帕尔崔丝#121 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
  536 hp 16279/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: judgement of wisdom
  537 hp 16473/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
  538 hp 16473/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
      538.5 hit    194 银色神官帕尔崔丝#121 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
  539 hp 16279/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
  540 hp  6329/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
      540.0 hit    874 德莉希亚的回忆#144 Waking Nightmare DOT
      540.0 hit   6268 德莉希亚的回忆#144 Shadows of the Past CAST(on him; meleeing paladin_prot:1176)
      540.1 hit   3002 银色神官帕尔崔丝#121 Holy Fire DOT
  541 hp  5330/16473 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
      541.0 hit    999 德莉希亚的回忆#144 Waking Nightmare DOT
      541.5 hit    272 银色神官帕尔崔丝#121 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
      541.5 hit    351 银色神官帕尔崔丝#121 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
  542 hp     0/13453 gap  32.8 moved v 0.0 t 0.0 (gap -0.0)
      542.0 hit    999 德莉希亚的回忆#144 Waking Nightmare DOT
      542.1 hit   3996 银色神官帕尔崔丝#121 Holy Fire DOT
   damage in window: DOT 银色神官帕尔崔丝 Holy Fire 6998 (38%); CAST 德莉希亚的回忆 Shadows of the Past 6268 (34%); DOT 德莉希亚的回忆 Waking Nightmare 2872 (15%); CAST 银色神官帕尔崔丝 Holy Smite 1265 (7%); CAST 银色神官帕尔崔丝 Reflective Shield 1205 (6%)
   gap 32.8 yd at 527 s -> 32.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 2. f1/realm7 520 s (8:40) rogue_assassination:1183

```
== rogue_assassination:1183 died at 520.7 s; tank paladin_prot:1181; window 505.7-520.7 s
  505 hp  6369/21084 gap   3.1 | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@9->0 | tank did: divine sacrifice
  506 hp  6369/21084 gap   3.1 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@9->0
  507 hp  7263/21084 gap   4.2 moved v 1.5 t 0.0 (gap +1.1) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0
  508 hp  7263/21084 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0
  509 hp  7263/21084 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0
  510 hp  8181/21084 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0 | tank did: holy shield
  511 hp  8181/21084 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0
  512 hp  9549/21084 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0
  513 hp  9549/21084 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0
  514 hp  9549/21084 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0
  515 hp  9549/21084 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0
  516 hp 10932/21084 gap   4.2 moved v 0.0 t 0.0 (gap -0.0) | near: 法瑞克#6@2->paladin_prot:1181, 受尽折磨的火枪手#19@8->0 | tank did: melee
  517 hp 10932/21084 gap   6.3 moved v 4.2 t 4.2 (gap +4.7) | near: 法瑞克#6@6->paladin_prot:1181, 受尽折磨的火枪手#19@9->0
      517.7 hit   2668 法瑞克#6 Defiling Horror DOT
  518 hp  8264/21084 gap   9.6 moved v 8.1 t 3.8 (gap +6.7)
      518.7 hit   3104 法瑞克#6 Defiling Horror DOT
  519 hp  5160/21084 gap  10.3 moved v 0.5 t 1.0 (gap +0.7)
      519.7 hit   2716 法瑞克#6 Defiling Horror DOT
  520 hp  2444/21084 gap  18.3 moved v 5.8 t 7.0 (gap +9.5)
      520.7 hit   3104 法瑞克#6 Defiling Horror DOT
   damage in window: DOT 法瑞克 Defiling Horror 11592 (100%)
   gap 18.3 yd at 520 s -> 18.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

