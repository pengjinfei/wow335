# 死亡表：../wow335-data/investigations/vh-run-2026-12-15/b2

6 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | b2/realm6 | 764 s (12:44) | rogue_assassination:1138 | summoned 91 Xevozz (9 yd) | damage in window: TARGETED 30663 melee 7664 (38%); TARGETED 30661 melee 4728 (24%); TARGETED 30664 melee 3776 (19%); TARGETED 30963 melee 3752 (19%)<br>gap 13.2 yd at 749 s -> 9.5 at death; closed by the victim +66.5 yd, by the tank -55.4 yd | replay/b2-realm6.html#t=761 | 坦克等喝水后走向高台，753 秒掉头回中场，守卫放出四只怪，坡道先选盗贼 | P4 缩短高台前折返，直达守门怪 |

## 逐次倒推

### 1. b2/realm6 764 s (12:44) rogue_assassination:1138

```
== rogue_assassination:1138 died at 764.5 s; tank paladin_prot:1136; window 749.5-764.5 s
  749 hp 18524/18524 gap  13.2
  750 hp 18524/18524 gap   4.0 moved v 8.1 t 2.0 (gap -9.0) | tank did: dungeon run advance
  751 hp 18524/18524 gap   5.3 moved v 2.8 t 6.5 (gap -1.9)
  752 hp 18524/18524 gap   5.6 moved v 5.1 t 5.1 (gap -1.5)
  753 hp 18524/18524 gap   8.6 moved v 1.8 t 5.9 (gap +2.1) | tank did: dungeon run advance
  754 hp 18524/18524 gap   2.6 moved v 3.9 t 6.2 (gap -4.3)
  755 hp 18524/18524 gap   5.5 moved v 1.2 t 6.7 (gap +1.6)
  756 hp 18524/18524 gap   9.1 moved v 5.0 t 8.1 (gap +4.3)
  757 hp 18524/18524 gap  12.7 moved v 4.7 t 8.1 (gap +3.6)
  758 hp 18524/18524 gap  12.6 moved v 8.1 t 8.0 (gap -0.1)
  759 hp 18524/18524 gap   3.3 moved v 8.0 t 1.3 (gap -9.3) | tank did: dungeon run advance
  760 hp 18524/18524 gap   5.8 moved v 1.1 t 8.0 (gap +0.4)
  761 hp 18524/18524 gap   8.0 moved v 6.0 t 8.1 (gap +2.6)
  762 hp 18524/18524 gap  10.5 moved v 5.5 t 8.0 (gap +2.5)
  763 hp 18524/18524 gap   8.9 moved v 8.0 t 6.4 (gap -1.7)
  764 hp 18524/18524 gap   9.5 moved v 4.9 t 5.9 (gap -0.4) | near: 30664#161@8->rogue_assassination:1138, 30661#160@8->rogue_assassination:1138, 30663#159@8->rogue_assassination:1138, 30963#158@8->rogue_assassination:1138 | tank did: apply stone
      764.4 hit   7664 30663#159 melee TARGETED
      764.5 hit   3776 30664#161 melee TARGETED
      764.5 hit   4728 30661#160 melee TARGETED
      764.5 hit   3752 30963#158 melee TARGETED
   damage in window: TARGETED 30663 melee 7664 (38%); TARGETED 30661 melee 4728 (24%); TARGETED 30664 melee 3776 (19%); TARGETED 30963 melee 3752 (19%)
   gap 13.2 yd at 749 s -> 9.5 at death; closed by the victim +66.5 yd, by the tank -55.4 yd
```

