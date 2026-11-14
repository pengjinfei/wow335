# 已授权：D1 交怪89受阻放行，原入口五槽（2026-11-14）

用户本轮授权：增量编译含 [c1-to-d1.diff](../handoff-blocked-false-2026-11-14/c1-to-d1.diff) 的 worldserver，并跑一批原入口五槽（realm1–5 各一场）。不补跑、不中途改策略。

- 二进制 `ws-hos-handoff-1114`，SHA-256 `484e00a1ea0d0c7acba7b500651954cb4b36642cbe7e4bc50e6529bff2f92b01`；SDKROOT=MacOSX26.sdk、CCACHE_DISABLE=1、MTHREADS=4，只重编 HoSActions.cpp。
- 与 C1 唯一源码差异：TribunalBringProtectorToTankAction::Execute。73 冻结输入除该文件外与 C1 相同；core/raidtest diff 与 C1 逐字节相同。
- 场景、装备、天赋、cheat0、路线、4500 秒时限、logger 与 C1 批次相同（控制器即 C1 run.py 仅改二进制/指纹/私有目录）。
- 结果按 k/5 单列，不与 A4/B3/C1 合并分母；前段、Krystallus、Tribunal、后段分开记。
