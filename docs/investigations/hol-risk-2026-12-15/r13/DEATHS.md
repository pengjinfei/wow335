# 死亡表：../wow335-data/investigations/hol-risk-2026-12-15/r13

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r13/realm4 | 146 s (2:26) | shaman_elemental:1075 | pack 187 1xStormforged Tactician (15 yd) | damage in window: TARGETED 坚钢狂暴者 melee 18961 (100%)<br>gap 32.3 yd at 140 s -> 25.8 at death; closed by the victim +0.0 yd, by the tank +6.5 yd | replay/r13-realm4.html#t=143 (截图（本机 `replay/r13-realm4-143.png`）) | 回放 143 秒坦克在桥头打战术师，狂战士已追萨满。134.958 秒两只同时接坦克，坦克按进度 171 退到节点 138，139.071 秒萨满普攻和附伤 906，下一采样仇恨 694 对 54。坦克首个正伤要到 148.632 秒。 | 144.160–144.168 秒四击合计 16520，146.178 秒再中 2441。坦克首接后仍退穿队伍，白字改变目标后玩家输出限制已不生效。203、373 指定短返程接战点，复测首 6 秒后撤距离和非坦抢先伤害。 |

## 逐次倒推

### 1. r13/realm4 146 s (2:26) shaman_elemental:1075

```
== shaman_elemental:1075 died at 146.2 s; tank paladin_prot:1071; window 131.2-146.2 s
  131 hp 17239/17239 gap   9.2
  132 hp 17239/17239 gap   9.8 moved v 7.4 t 7.9 (gap -0.2)
  133 hp 17239/17239 gap  10.4 moved v 7.2 t 7.8 (gap +0.2) | tank did: drop target
  134 hp 17239/17239 gap  11.0 moved v 7.4 t 7.9 (gap +0.6) | tank did: pull start
  135 hp 17239/17239 gap   9.0 moved v 7.4 t 5.4 (gap -2.0)
  136 hp 17239/17239 gap   4.4 moved v 5.5 t 7.9 (gap -13.1)
  137 hp 17239/17239 gap  12.2 moved v 0.0 t 7.9 (gap +7.8) | near: 雷铸战术师#178@8->paladin_prot:1071, 坚钢狂暴者#170@9->paladin_prot:1071
  138 hp 17239/17239 gap  20.1 moved v 0.0 t 7.9 (gap +7.9) | near: 坚钢狂暴者#170@2->paladin_prot:1071, 雷铸战术师#178@2->paladin_prot:1071
  139 hp 17239/17239 gap  27.2 moved v 0.0 t 7.9 (gap +7.1) | near: 坚钢狂暴者#170@5->paladin_prot:1071, 雷铸战术师#178@5->paladin_prot:1071
  140 hp 17239/17239 gap  32.3 moved v 0.0 t 8.0 (gap +5.1)
  141 hp 17239/17239 gap  31.4 moved v 0.0 t 1.0 (gap -0.9)
  142 hp 17239/17239 gap  26.5 moved v 0.0 t 7.4 (gap -4.9)
  143 hp 17239/17239 gap  25.8 moved v 0.0 t 0.9 (gap -0.8) | near: 坚钢狂暴者#170@8->shaman_elemental:1075
  144 hp 17239/17239 gap  25.8 moved v 0.0 t 0.0 (gap -0.0) | near: 坚钢狂暴者#170@2->shaman_elemental:1075
      144.2 hit   3562 坚钢狂暴者#170 melee TARGETED
      144.2 hit   3287 坚钢狂暴者#170 melee TARGETED
      144.2 hit   7974 坚钢狂暴者#170 melee TARGETED
      144.2 hit   1697 坚钢狂暴者#170 melee TARGETED
  145 hp   719/17239 gap  25.8 moved v 0.0 t 0.0 (gap -0.0) | near: 坚钢狂暴者#170@2->shaman_elemental:1075
  146 hp  2009/17239 gap  25.8 moved v 0.0 t 0.0 (gap -0.0) | near: 坚钢狂暴者#170@2->shaman_elemental:1075
      146.2 hit      0 坚钢狂暴者#170 melee TARGETED
      146.2 hit      0 坚钢狂暴者#170 melee TARGETED
      146.2 hit   2441 坚钢狂暴者#170 melee TARGETED
   damage in window: TARGETED 坚钢狂暴者 melee 18961 (100%)
   gap 32.3 yd at 140 s -> 25.8 at death; closed by the victim +0.0 yd, by the tank +6.5 yd
```
