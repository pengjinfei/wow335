# 已授权：M1 Krystallus 100 码内不放召唤，原入口五槽（2026-11-15）

离线（`../krystallus-shatter-2026-11-15/STALL-AND-ELEMENTAL.md`）：75 场里 3 次大火元素 Shatter，都是在前一组小怪 27966 上放的火元素图腾（`boss_found=false` 放行），27–43 s 后 Krystallus 开打时元素仍在。

改动：`KrystallusMultiplier` 召唤拦截加 `FindNearestCreature(NPC_KRYSTALLUS, 100)`；trace 加 `nearby=`。K1 已撤回（HoSActions.cpp 与 G1 指纹一致）。二进制 `ws-hos-summongate-1115`。

判读：27966 那组上 `fire elemental totem` 的 gate 行 `nearby=true multiplier=0`；Krystallus 段 15438 的 Shatter 为 0；其它段的火元素是否照常放（输出不受影响）。
