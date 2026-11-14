# 已授权：D5 拉怪不追正在走远的目标，原入口五槽（2026-11-15）

D4（拉怪点 walking-off 等待）只触发 1 次、仍有 reach pull，已撤回。离线确认：失败场次在拉怪动作执行时目标已出复仇者之盾射程（D2 r3 日志 `enemy out of spell range`），圣骑士拉怪退回 10 码审判，`ReachPullAction` 走上去追。

改动：`PullActions.cpp` `ReachPullAction::isUseful`——拉怪目标未进战、正在移动、且移动终点比当前位置离坦克更远时不追；拉怪 15 秒超时结束后路线回到原地重新等。二进制 `ws-hos-nochase-1115`（SHA `fb8f25fd…ab94e`），基于 D2，DungeonRunActions 与 C1 一致。

判读：pack200 不再出现 reach pull 追击（或追击被拦后改为原地再拉）；202/204 是否在 pack200 后 2 秒内连带；Tribunal 与 D2–D4 对照。然后用同二进制回归 GD、DTK 各 5 场。
