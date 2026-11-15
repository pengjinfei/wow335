# 已授权：E1 Tribunal 保留正义防御，原入口五槽（2026-11-15）

离线分析（`../tribunal-rd-drain-2026-11-15/FINDINGS.md`）：89 关闭后两次 Tribunal 团灭，正义防御都在护卫波到达前 0.5–7 s
被 `hand of reckoning` 节点失败后的回退 `righteous defense` 用在了傀儡/风暴召唤者上。

改动：`HoSMultipliers` 新增 `TribunalMultiplier`，Tribunal（boss index 2）IN_PROGRESS 时把 `righteous defense`
（回退动作）置 0；`righteous defense on party` 与审判之手不变。同时删除交怪 89 代码（行为与 D5 相同，触发器原本已注释）。
二进制 `ws-hos-rdreserve-1115`。

判读：Tribunal 通过数与 D2–D5（21/23）对照；每波护卫到达时正义防御就绪比例（D2–D5 142/165）；坦克日志
`righteous defense - OK`（回退）在 Tribunal 期间应为 0；前段 pack200 保持单独进战。
