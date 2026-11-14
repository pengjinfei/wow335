# 已授权：D2 停用交怪89，原入口五槽（2026-11-14）

用户授权：在 C1+D1 之上只注释掉 HoSStrategy.cpp 中 `tribunal protector handoff` 触发器（89 唯一入口），增量编译并跑原入口五槽 realm1–5 各一场，不补跑。

- 目的：A4 Tribunal 8/8 对 A4 之后 6/11（p≈0.04），4/5 次 Tribunal 团灭首死为远程；89 是 A4→B3 新增且直接作用于远程的项。
- 二进制 `ws-hos-no89-1114`，SHA-256 `12506abc7aa140c48381fef0e373e603e841c31a77713f88e422e85791fbc1cf`；SDKROOT=MacOSX26.sdk、CCACHE_DISABLE=1、MTHREADS=4，只重编 HoSStrategy.cpp。
- D1 的 HoSActions.cpp 改动仍在源码中但因入口关闭不执行。其余凝视/治疗/奉献/清算/门禁/路线不变。
- 判读：Tribunal 回到接近全过 → 89 是主因；否则下一步单独停凝视逃离。分母独立。
