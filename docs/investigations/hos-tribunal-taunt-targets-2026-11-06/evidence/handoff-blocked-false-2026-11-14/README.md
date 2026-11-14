# 交怪89受阻分支改为放行（D1候选，2026-11-14）

**状态：已编译并跑完原入口五槽，整本 2/5，Tribunal 3 到 2 过，见 [FINDINGS](../hos-handoff-d1-full-2026-11-14/FINDINGS.md)。** 基点为C1工作树（`handover/2026-11-14-hos/playerbots-working-tree.diff`），单变量差异见 [c1-to-d1.diff](c1-to-d1.diff)，只动 `TribunalBringProtectorToTankAction::Execute`。

## 缺陷

C1 中该动作（EMERGENCY-1）进入后先 `AttackStop()` 并打断有害施法，随后在以下分支返回 true、不移动：
离坦克 >30 码 / 无视线 / 不同层 / 载具 / 不可移动、no_safe_path、重复目的地、spline 未启动。
Engine 记 OK 后结束本 tick，护卫追打期间 bot 每 tick 都停手、不移动，也压住了逃跑和输出。
对应证据：realm1 第10批萨满离坦克约40.48码，≥13条OK且无交怪路径；realm5 第8批法师≥14条OK，死前441ms才起路径（见 tribunal-first-contact-review-2026-11-13）。

## 改动

- 停手/打断只在真正提交时做：贴坦克等待分支、以及即将 MoveSplinePath 前。
- 受阻分支（上列）改为 return false，让正常动作接手；`state=blocked` 记 DEBUG。
- 等待上一次移动仍 return true；重复目的地返回 `bot->isMoving()`。
- 去掉 `IsMovementPreventedByCasting` 前置判据（施法会在移动前打断）及“已打断且危急血量则原地返回true”的分支（打断已推迟到移动前，该保护失去对象）。
- pending 列表、候选点、凝视避让、安全点判据均不变。

## 验收（待授权）

增量编译 worldserver（MTHREADS=4）→ 原入口整本五场。看：Tribunal 通过数、护卫追非坦克窗口里 `state=blocked`/`no_safe_path` 后 bot 是否恢复输出或逃跑、该类死亡是否消失；前段/Krystallus/后段分开记。与 C1 1/5、B3 3/5 分母独立。
