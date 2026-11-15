# E2 正义防御考虑未进 attackers 的护卫：原入口五槽结果（2026-11-15）

二进制 `ws-hos-rdunlisted-1115`（SHA 49d2a72e…fadd）= E1 + `SelectMeleeAggroedPartyMember` 把 40 码内在战斗的护卫也列为候选（地图 599 坦克）。
收尾：五场关闭、配置恢复、73 输入未漂移。

| realm / run | 结果 | 时长 s | 说明 |
|---|---|---:|---|
| 1 / 2521 | wipe | 174 | **入口段**：pack96 打到一半巡逻巨人 +16 s、pack146 再 +4 s，7 精英（见 ../front-giant-146-2026-11-15） |
| 2 / 2499 | kill | 2488 | Tribunal 后法师被护卫打死 1 次 |
| 3 / 2513 | kill | 2426 | |
| 4 / 2515 | kill | 2345 | |
| 5 / 2477 | kill | 2532 | Tribunal 前 4 人次死亡（未团灭） |

**整本 4/5；Tribunal 4/4**。交怪 89 关闭后累计 Tribunal 28/31。

- 护卫波 15 s 内非坦克死亡：E2 3/44 波（E1 5/43）；波到达时正义防御冷却 2/44。
- 新候选路径（`listed=false gate=eligible`）四场共 10 个采样 tick，命中少；Tribunal 内非坦克死亡 3 次均为法师。
- 样本小，E2 相对 E1 的改善不能单独归因于这次改动。
