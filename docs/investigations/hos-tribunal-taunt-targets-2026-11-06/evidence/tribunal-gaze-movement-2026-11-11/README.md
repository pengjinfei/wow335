# Tribunal 凝视移动补充观测候选

2026-11-11。用户已授权四线程增量编译与单场。构建成功，冻结`ws-hos-gaze-move-observe-1111`，SHA-256 `138a7a92b6d5bb2c4418798259038d4be9225c640751646181482692d7d71706`。realm1/run2502（attempt1788429725）于17:42:17启动，已于1,045.186秒自然wipe；Tribunal零死亡通过并正常离场，后续怪包失败。三项观测窗口均已闭合，[完整实测](brann-checkpoint/FINDINGS.md)。17:59:54八库和32份配置恢复已核验。上一场run2501的自然团灭与固定五场4/5口径不变。诊断解决的问题来自[牧师离线复核](../tribunal-facing-handoff-2026-11-11/brann-checkpoint/healer-gaze-review/README.md)：区分治疗靠近后的逃离被拒、引导阻挡启动、实际末点仍在凝视内，以及后续移动覆盖。

## 本轮范围

| 位置 | 观测内容 |
|---|---|
| playerbots `TribunalFleeSearingGazeAction::Execute` | begin/end/no_gaze、同钟app_ms、bot/gaze完整GUID、初始二维距离及MoveAway返回。 |
| playerbots `MovementAction::MoveAway` | 候选序号、目标GUID/位置、原始请求点、碰撞处理后的候选、collision_valid/exact。保持原候选顺序与返回规则。 |
| playerbots 坐标 `MoveTo` | begin及所有实际拒绝/接受出口，记录输入或提交点、当前坐标、移动generator、普通施法/引导ID及剩余时间、是否由施法阻挡移动、spline编号/初始化/完成标志/终点/剩余时间，以及last issuer/intent/priority/等待/末点。接受仍只表示原调用返回true。 |
| raidtest `OnDamage` 的凝视分支 | 活跃attempt内HoS队员每次实际凝视命中的同钟GUID、伤害、位置、普通施法/引导、移动阻挡、generator和spline状态。只写TRACE，不增加伤害事件、不改变原事件detail。 |

`playerbots.tribunaltaunt` TRACE下记录map599战斗中的坐标MoveTo，包括治疗靠近等其他动作，以识别覆盖；共享逻辑不依策略名选行为。`raidtest.tribunalgaze` TRACE限定HoS凝视攻击本attempt队员。不开TRACE时不做新增状态格式化、GUID字符串转换或目标遍历；无新增配置项、数据库查询、tick状态、核心改动或行为修复。

命中帧使用独立TRACE的原因是`EventStore`明确将detail截断为255字节，直接在旧gaze_tick后追加会丢失新字段。原伤害事件、取伤害提示与Push流程保留。

## 静态检查与限制

- `verify_observation.py`核对新增TRACE占位符/参数数量；剥离只读诊断后，坐标MoveTo、MoveAway、凝视Execute、OnDamage四个函数与本轮前归档控制流token一致。它是变更范围检查，不代替C++编译或运行验证。
- 两模块CPP codestyle通过，新增行clang-format及120列检查通过；完整文件dry-run仍有既有格式差异，保留输出，未批量格式化存量。各库diff --check通过。
- 已按backend-code-review检查本轮增量的控制流、生命周期、热路径与日志长度，未发现需要先修复的问题。实际日志开销尚未测量；下一场仅作诊断，不用于效果/通关率分母。
- `destination`是调用输入或接受时提交的点，`spline_end`是当帧spline末点。若施法阻挡启动，spline可能仍是旧编号/旧末点；必须结合initialized/finalized、cast_blocks_move、begin/end及后续命中帧判读，不能把旧spline当作本次请求已启动。
- 每个MoveAway候选按同一bot的action begin/end与候选序号顺序配对其后MoveTo begin/出口；线程间日志可穿插，关联时必须保留完整GUID和文件顺序。app_ms仍需用原生gaze_tick与rel_ms校准。

## 本场原预声明（已执行，结果见实测）

1. `MTHREADS=4`增量构建，冻结新二进制和三库差异；保留run2501的冻结二进制。仅开启上述两个TRACE分类及必要appender，其他装备、cheat=0、难度、原布莱恩检查点、路线、阵容与场景沿用run2501。
2. 只跑一场realm1原布莱恩检查点，自然终态，不强制生成凝视、不强制施法/移动、不替换失败样本，永久独立于固定五场分母。编译与运行授权前不修改运行配置。
3. 观测门槛：至少一组牧师凝视action begin/end与全部候选对应的MoveTo begin/出口可配对；至少一条同GUID凝视命中带完整cast/spline字段，并与原事件对钟。FAILED、引导中接受、短移/移动覆盖三类窗口分别列覆盖与缺失，不要求一场强行满足全部窗口。
4. 对每段FAILED报告实测拒绝原因与原issuer/剩余锁；对accepted报告是否换了spline、是否被引导阻挡以及后续实际坐标/末点；出现短移则检查碰撞处理后的候选和后续覆盖。缺哪段就保留哪段未知，不由相似日志补猜。
5. 自然收尾后归档原日志、事件、配置恢复/八库终态与输入指纹，再决定行为修复；本轮不直接提高权重、取消苦修或改交怪策略。

证据文件：三份`.before.gz`保留本轮前的本地候选；三份`.patch`仅含本轮增量；`before-sha256.json`和`verification.json`记录边界与检查；`*.clang-format.txt`保留完整文件格式输出。当前四库分支/HEAD及工作树另见`repositories.json`，不将其他未提交改动纳入本轮修复结论。
