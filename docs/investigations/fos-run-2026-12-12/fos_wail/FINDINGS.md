# fos_wail（ws-fos-1212e：被点名者读条中不动、正面先绕侧面）2026-12-13

6/8 击杀，2 团灭（realm3 Bronjahm、realm7 Devourer），11 死（realm3 5、realm7 5、realm2 1）。

## Wailing Souls（本批改动段）
| realm | 被点名者 | 被点名者跳数 | 其他人跳数 | 结果 |
|---|---|---|---|---|
| 2 | 1143 | 2 | 0 | 存活 |
| 4 | 坦克 | 1 | 0 | 存活 |
| 6 | 坦克 | 7 | 5 | 存活 |
| 7 | 1143 | 5 | 13 | 团灭 |

没修好，两个原因（都在 Devourer 动作里，K 一并修）：
1. "背后"仍按 boss 当前朝向算。读条 3 秒里 boss 一直转向被点名者（68912 TRACK_TARGET），其他人追着一个移动的"背后"跑；开扫时 boss 朝向定在被点名者，追的人落在正面（realm6 1268 s：1123 +31°、1125 -4°；realm7 1236 s：全员 -8°..+24°）。
2. 移动用 MOVEMENT_COMBAT：开扫后 1142/1143/1144 在 +37..+112° 原地 5 秒不动。法师 trace 每 tick `A:devourer of souls - FAILED`（MoveTo 拒绝同级新移动直到上次预计时长走完，见记忆 move-waiting-for-last-move）。

## Bronjahm 风暴
realm3 团灭：风暴首跳时 3 个 DPS 在 24–35 码外（碎片规则让 DPS 留在圈外追碎片），被风暴+Magic's Bane 打死，连锁团灭。realm2 1144 同机制。DPS 未被恐惧时挨的风暴跳数 71（前四批 31/21/42/34）。→ J。

## 下一批 fos_jk（ws-fos-1212f）
- J：风暴阶段所有人进圈（不再因碎片留在圈外），近战只打已进 boss 10 码内的碎片，进圈移动用 FORCED。计数：stormnf.py 的 dps（未被恐惧）。
- K：读条期间"背后"= 被点名者的对面，被点名者自己不动；移动用 FORCED。计数：wailtgt.py 的 others_ticks 和 target_ticks。
两项不同段，计数互不影响。均在 FoS 层（src/Ai/Dungeon/FoS），不涉及共享层。
