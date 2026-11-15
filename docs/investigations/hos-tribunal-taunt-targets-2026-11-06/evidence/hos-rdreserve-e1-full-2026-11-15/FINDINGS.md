# E1 Tribunal 保留正义防御：原入口五槽结果（2026-11-15）

二进制 `ws-hos-rdreserve-1115`（SHA 449419e8…68cb）= D5（已提交 1886347a）+ 删除交怪 89 代码 + `TribunalMultiplier`
（Tribunal IN_PROGRESS 时回退动作 `righteous defense` 置 0）。收尾：五场全部关闭。

| realm / run | 结果 | 时长 s | 说明 |
|---|---|---:|---|
| 1 / 2520 | kill | 2310 | |
| 2 / 2498 | kill | 2228 | 3 人次死亡 |
| 3 / 2512 | wipe | 128 | **入口段**：巡逻巨人 126735（pack146）在 along=96 撞进坦克，4 s 内 pack146 全组、7.5 s 内 pack96 全组进战，7 精英 |
| 4 / 2514 | wipe | 1669 | **Tribunal**：萨满 1528.7 s 被新一波护卫第一轮 12.5k + 第二轮打死，随后连锁 |
| 5 / 2476 | kill | 2400 | |

**整本 3/5；Tribunal 3/4 过**（r3 未到）。交怪 89 关闭后累计 Tribunal 24/27。

## 改动是否生效

- 乘数每场拦下回退正义防御 35–51 次（`Multiplier tribunal of ages made action righteous defense useless`）。
- 护卫波到达时正义防御在冷却：E1 1/43 波；D2–D5 23/165 波（14%）。`rdsrc.py`。
- 坦克日志里仍有 12–19 次 `righteous defense - OK`，均在 Tribunal 外（乘数只看 boss index 2 IN_PROGRESS）。

## 仍然死人的路径（E1 Tribunal 内非坦克死亡 5 次，4 次正义防御就绪）

- r4 萨满：护卫 296–298 刷出后 2.3 s 内一直以萨满为目标、距坦克 17 码、正义防御就绪，但候选判定全是
  `gate=not_in_attackers`（护卫还不在坦克的 attackers 列表里），所以从没被考虑；第一轮攻击 12.5k。
- r4 法师：风暴召唤者闪电 15k（59863）为主，非嘲讽问题。
- 其余（r4 盗贼、r5 法师）护卫已在列表里（`eligible`/`current_target`），未细查。

## 入口段 r3

巨人先撞进来在历史 45 场里常见（约 2/3），一般 pack146 其余成员 30–60 s 后才进战；r3 是唯一 4 s 内整组跟进、
再叠 pack96 的一次。乘数只在 Tribunal 期间起作用，与本次改动无关。

## 下一步候选

`not_in_attackers` 门：刷新的护卫已经锁定队友时，在进入 attackers 前就允许正义防御（只在 Tribunal）。
