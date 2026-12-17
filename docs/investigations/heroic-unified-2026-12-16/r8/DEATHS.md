# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/../../wow335-data/investigations/heroic-unified-2026-12-16/r8

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r8/realm5 | 576 s (9:36) | shaman_elemental:1180 | summoned 57 soldiers, east (23 yd) | damage in window: DOT 银色神官帕尔崔丝 Holy Fire 13587 (53%); CAST 银色神官帕尔崔丝 Holy Smite 5552 (22%); DOT 范克里夫的回忆 Waking Nightmare 3759 (15%); DOT 范克里夫的回忆 Old Wounds 1818 (7%); CAST 银色神官帕尔崔丝 Reflective Shield 808 (3%)<br>gap 7.2 yd at 561 s -> 7.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/r8-realm5.html#t=573 ([截图](replay/r8-realm5-573.png)) | 帕尔崔丝 569.3 给萨满上神圣之火 67676（Spell.dbc Dispel=1 魔法，8 秒，每 2 秒一跳，共 15.5k）。同场另外三次都在 0.3–0.5 秒内被牧师驱散，这一次 7 秒没驱掉：牧师动作日志里 `dispel magic on party`（相关性 40）连续 6 次 IMPOSSIBLE，失败码 67 = SPELL_FAILED_NOT_READY。原因是驱散触发器每 1000 毫秒才检查一次（`CureTriggers.h:19`），每次都落在公共冷却里；而每 tick 检查的治疗触发器在公共冷却一空出来就把它用掉（569.2 恢复自己、570.8 盾自己、572.5 盾盗贼、574.1 盾法师）。萨满 15854 → 7527，576.4–576.5 旧伤 1818 + 神圣惩击 5552 + 神圣之火 3880 同时落下死亡。真人牧师看到神圣之火下一个公共冷却就驱。回放 573 秒截图已看：牧师离萨满 27 码，在驱散射程内，站位无问题。 | 基线期间不改。候选修法 G（共享层，驱散触发器）：队友身上有可驱散减益时下一个 tick 继续检查，让驱散拿到第一个空出来的公共冷却。跨本计数 `dispellag.py`：基线 64 场里造成伤害的魔法减益滞留 3 秒以上共 163 次，去掉矿坑永冻 70336（90 次，从不驱散）后 73 次。正在独立审查。 |

## 逐次倒推

### 1. r8/realm5 576 s (9:36) shaman_elemental:1180

```
== shaman_elemental:1180 died at 576.5 s; tank paladin_prot:1176; window 561.5-576.5 s
  561 hp 12700/17239 gap   7.2 | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
      561.7 hit    970 范克里夫的回忆#147 Waking Nightmare DOT
  562 hp 13111/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
      562.7 hit    970 范克里夫的回忆#147 Waking Nightmare DOT
  563 hp 12141/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
      563.7 hit    970 范克里夫的回忆#147 Waking Nightmare DOT
  564 hp 11171/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
      564.7 hit    849 范克里夫的回忆#147 Waking Nightmare DOT
  565 hp 10322/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176 | tank did: consecration
  566 hp 14760/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
      566.1 hit      0 银色神官帕尔崔丝#124 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
  567 hp 14760/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
  568 hp 15854/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176 | tank did: holy shield
      568.5 hit      0 银色神官帕尔崔丝#124 Holy Fire DOT
  569 hp 15854/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
  570 hp 15854/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
      570.5 hit   1947 银色神官帕尔崔丝#124 Holy Fire DOT
      570.8 hit    518 银色神官帕尔崔丝#124 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
  571 hp 14193/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
      571.0 hit    290 银色神官帕尔崔丝#124 Reflective Shield CAST(on him; meleeing paladin_prot:1176)
  572 hp 14193/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
      572.5 hit   3880 银色神官帕尔崔丝#124 Holy Fire DOT
  573 hp 10313/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
  574 hp 11407/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176 | tank did: consecration
      574.5 hit   3880 银色神官帕尔崔丝#124 Holy Fire DOT
  575 hp  7527/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
  576 hp  7527/17239 gap   7.2 moved v 0.0 t 0.0 (gap -0.0) | near: 范克里夫的回忆#147@5->paladin_prot:1176, 银色神官帕尔崔丝#124@5->paladin_prot:1176
      576.4 hit   1818 范克里夫的回忆#147 Old Wounds DOT
      576.4 hit   5552 银色神官帕尔崔丝#124 Holy Smite CAST(on him; meleeing paladin_prot:1176)
      576.5 hit   3880 银色神官帕尔崔丝#124 Holy Fire DOT
   damage in window: DOT 银色神官帕尔崔丝 Holy Fire 13587 (53%); CAST 银色神官帕尔崔丝 Holy Smite 5552 (22%); DOT 范克里夫的回忆 Waking Nightmare 3759 (15%); DOT 范克里夫的回忆 Old Wounds 1818 (7%); CAST 银色神官帕尔崔丝 Reflective Shield 808 (3%)
   gap 7.2 yd at 561 s -> 7.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

