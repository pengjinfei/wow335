# 已授权：D4 拉怪点不拉正在走远的目标，原入口五槽（2026-11-14 晚）

用户授权方案 2：DungeonRunAdvanceAction 在拉怪点每跳记录目标距离；目标在拉怪距离内但比上一跳更远（正在走远）且未进战时，不发起拉怪、留在原地等。二进制 `ws-hos-spotwait-1114`（SHA `99d2ce72…394d`），基于 D2（89 关闭），路线已还原。HoS 原入口五槽后，再抽 1–2 个其他副本回归。

- 依据：[FRONT-DOUBLE-PULL](../hos-no89-d2-full-2026-11-14/FRONT-DOUBLE-PULL.md)、[D3 FINDINGS](../hos-pull200-d3-full-2026-11-14/FINDINGS.md)。成功场次复仇者之盾在拉怪点直接命中；失败场次在巡逻怪掉头时发起，出射程后 reach pull 追进 202/204。
- 判读：pack200 是否不再出现 reach pull 追击；202/204 是否在 pack200 后 2 秒内连带进战；新日志 `walking off the spot ... : wait` 次数；Tribunal 与 D2/D3 对照。
