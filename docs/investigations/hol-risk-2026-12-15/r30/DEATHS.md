# 死亡表：../wow335-data/investigations/hol-risk-2026-12-15/r30

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r30/realm3 | 1278 s (21:18) | rogue_assassination:1073 | pack 1071 1xStorming Vortex, 2xStormfury Revenant (7 yd) | damage in window: TARGETED 雷怒亡魂 melee 8013 (37%); DOT 雷怒亡魂 Electro Shock 4905 (23%); TARGETED 咆哮的漩涡 melee 4758 (22%); TARGETED 咆哮的漩涡 Lightning Bolt 3798 (18%)<br>gap 15.3 yd at 1276 s -> 7.3 at death; closed by the victim -2.3 yd, by the tank +10.3 yd | replay/r30-realm3.html#t=1275 (截图（本机 `replay/r30-realm3-1275.png`）) | 1273.7 秒坦克停在斜坡喝水，牧师仍在后方拾取，距坦克 44.6 码。盗贼继续前进，1274.198 秒先接 126874，另两只也先锁盗贼。1276 秒前后两次掉 7704，1278.208 到 1278.280 又吃三次 13770。 | 1071 入场失序。队员在坡脚等候，坦克独自探到视线边缘，避免跟随越过警戒线。复核首接、治疗间距与近战伤害。 |

## 逐次倒推

### 1. r30/realm3 1278 s (21:18) rogue_assassination:1073

```
== rogue_assassination:1073 died at 1278.3 s; tank paladin_prot:1071; window 1263.3-1278.3 s
 1263 hp 18524/18524 gap   6.1 | near: 旋风#57@3->paladin_prot:1071, 旋风#58@9->paladin_prot:1071
 1264 hp 18524/18524 gap   5.1 moved v 2.7 t 1.7 (gap -1.0) | tank did: set facing
 1265 hp 18524/18524 gap   3.8 moved v 1.5 t 0.4 (gap -1.4) | tank did: dungeon run advance
 1266 hp 18524/18524 gap  10.4 moved v 0.0 t 8.1 (gap +6.7) | tank did: dungeon run advance
 1267 hp 18524/18524 gap  10.5 moved v 7.8 t 8.1 (gap +0.6) | tank did: cast blessing
 1268 hp 18524/18524 gap   3.5 moved v 8.1 t 0.7 (gap -6.8) | tank did: add all loot
 1269 hp 18524/18524 gap   6.2 moved v 4.0 t 6.8 (gap +5.3) | tank did: dungeon run advance
 1270 hp 18524/18524 gap   4.2 moved v 5.0 t 1.7 (gap -1.9) | tank did: apply stone
 1271 hp 18524/18524 gap   6.9 moved v 2.9 t 5.7 (gap +2.9) | tank did: apply stone, dungeon run advance
 1272 hp 18524/18524 gap   7.1 moved v 5.1 t 5.3 (gap +0.4) | tank did: dungeon run advance
 1273 hp 18524/18524 gap   3.3 moved v 7.0 t 3.0 (gap -3.1) | tank did: drink
 1274 hp 18524/18524 gap   1.9 moved v 4.7 t 0.0 (gap -1.4) | tank did: apply stone
 1275 hp 18524/18524 gap   9.1 moved v 7.5 t 0.0 (gap +7.2)
 1276 hp 10820/18524 gap  15.3 moved v 6.3 t 0.0 (gap +6.2) | near: 雷怒亡魂#88@3->rogue_assassination:1073, 咆哮的漩涡#85@4->rogue_assassination:1073, 雷怒亡魂#87@8->rogue_assassination:1073 | tank did: drop target
      1276.3 hit   3906 雷怒亡魂#88 melee TARGETED
      1276.4 hit   3798 咆哮的漩涡#85 Lightning Bolt TARGETED
 1277 hp 10820/18524 gap  15.2 moved v 3.0 t 2.4 (gap -0.1) | near: 雷怒亡魂#87@1->rogue_assassination:1073, 雷怒亡魂#88@2->rogue_assassination:1073, 咆哮的漩涡#85@4->rogue_assassination:1073 | tank did: holy shield
 1278 hp     0/16384 gap   7.3 moved v 0.0 t 7.9 (gap -7.9) | near: 咆哮的漩涡#85@2->0, 雷怒亡魂#88@3->0, 雷怒亡魂#87@5->0
      1278.2 hit   4758 咆哮的漩涡#85 melee TARGETED
      1278.2 hit   4905 雷怒亡魂#87 Electro Shock DOT
      1278.3 hit   4107 雷怒亡魂#88 melee TARGETED
   damage in window: TARGETED 雷怒亡魂 melee 8013 (37%); DOT 雷怒亡魂 Electro Shock 4905 (23%); TARGETED 咆哮的漩涡 melee 4758 (22%); TARGETED 咆哮的漩涡 Lightning Bolt 3798 (18%)
   gap 15.3 yd at 1276 s -> 7.3 at death; closed by the victim -2.3 yd, by the tank +10.3 yd
```
