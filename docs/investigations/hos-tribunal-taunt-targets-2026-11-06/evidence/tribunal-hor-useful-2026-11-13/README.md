# 清算实时有用性守卫：实现与边界验证记录

2026-11-13。用户同意[单项候选](../tribunal-handoff-review-2026-11-13/RECOMMENDATION.md)并要求继续，完成PaladinActions.h/cpp共7行和14项实际方法边界测试。本页保留实现阶段记录。

**后续四线程构建及两次分别授权的原Brann单场均已收尾。** 首场run2508受每日重置中断；重置窗口外同版run2509在462.255秒Tribunal自然wipe，法师被三只新护卫1ms内普攻14740首杀。嘲讽冷却仍0，首次接手选择空档独立存在，不能宣布稳定或技能净收益。旧原入口3/5不变。[最新复盘与收尾](brann-after-reset/FINDINGS.md) · [前场重置审计](brann-checkpoint/FINDINGS.md)。本轮复用二进制，未重编、无补跑。

**后续离线排查已细化首死断点：** 清算27已入队、奉献52先成功，RD55选人空；新isUseful并未在该轮被调用。下一项仅HoS当前近身护卫清算54提案待评审，未实施，不同时放宽RD。[七归档对照与候选](../tribunal-rd-gap-review-2026-11-13/README.md)

**后续局部调度候选已获同意并实施：** 独立HoS清算54动作及执行前范围检查，仅七份HoS源码新增71行，尚未编译或开新场；本页原7行Paladin方法仍保持原值。[新实施记录](../tribunal-pickup-action-2026-11-13/README.md)

## 行为与范围

`CastHandOfReckoningAction::isUseful()`每次重新取当前目标。目标为空或实际受害者已经是自己时返回false；其余目标继续父级有用性、可行性和执行路径。没有新增状态、扫描、技能调用或日志；成本为O(1)，未做实战pmon对比。

Engine对USELESS直接继续下一动作；如果把该条件放到isPossible，原IMPOSSIBLE分支会推正义防御等替代动作，可能继续耗掉另一枚嘲讽。本次保留原isPossible的全部方法体与TRACE、继承Execute，不改RD、奉献、治疗、目标排序、冷却或全局权重。

原动作工厂和`taunt spell`别名仍使用同一类，无新增名字或注册。影响所有经该动作类施放清算的圣骑，而不局限HoS。

**正常pull路径已进一步查明：** `PullAction::Execute`会先拒绝in-combat目标，再把拉怪目标设为current target，并通过`DoSpecificAction`→`Engine::ExecuteAction`走此动作的isUseful。因此不是绕过新守卫；无受害者的目标仍会放行到父级。这里完成的是源码路径核对与无受害者边界测试，没有运行游戏中的拉怪回归。

[相对本轮起点的独立差异](candidate.diff) · [起点与四库快照](before-state.json) · [静态断言和读取指纹](static-checks.json)

## 已执行验证

- 检查前保存两份完整原文件、1453份模块C++源码指纹及四库分支/HEAD/未提交状态。确认只有两份既存源码变化，其余1451份保持原值；两文件原内容除这7行外逐字保留。
- 14项边界测试直接提取真实类声明、新isUseful和未改动的isPossible，与最小core服务替身一起编译运行。覆盖null、自身持有、队友/另一坦克持有、无受害者、父级拒绝、前置后受害者改变、current target替换、基类指针虚调用、原possible拒绝与TRACE。并验证每次读取新目标。
- 同一测试替换为修改前类声明后，在首项`already held skips parent`预期失败，退出1；新版全部通过退出0。该负对照不是完整旧服务器回归。
- Engine USELESS不推替代链、动作工厂/别名、pull调用链均按真实源码断言；没有用手写假Engine执行结果冒充引擎集成测试。
- 模块`python3 apps/codestyle/codestyle-cpp.py`通过；新增行clang-format通过。整文件仍有原有格式诊断（头文件13处、实现193处），与修改前按原代码行逐条比对一致，未重排旧代码。[格式核验](format-verification.json)
- 本次无SQL修改。模块没有SQL检查脚本；核心同名脚本会自动`git fetch origin master`，故未调用该联网工作流，没有同步上游。

[C++编译/运行与负对照记录](cpp-test-verification.json)保存实际flags和源码指纹。默认SDK27最初因本机链接器无法解析`arm64e.x1`失败，随后仅为独立测试指定已有SDK26.5，两个测试均成功编译；未改系统SDK配置或服务器构建配置。测试可执行文件仅在临时目录运行，完成后删除。

## 可复算方式

在本目录运行`python3 check.py`重新检查差异并生成`hor-action-test.cpp`和`hor-before-test.cpp`；它不会启动服务器或编译。独立测试使用：

```sh
/usr/bin/clang++ -std=c++20 -Wall -Wextra -Werror -pedantic \
  -isysroot /Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk \
  hor-action-test.cpp -o /private/tmp/hos-hor-action-test
/private/tmp/hos-hor-action-test
```

负对照将源文件换为`hor-before-test.cpp`，预期运行退出1并报告`already held skips parent`。这些测试执行真实动作方法，但不链接实际core，不证明真实技能伤害、GCD、冷却、仇恨或地图调度效果。

## 下一步和限制

实现与静态/边界验证、后续四线程构建和两次分别授权的原Brann检查点均已收尾；当前无在飞场次、无新增提交，四库HEAD和混合改动保留。**最新单场授权已用完。** 离线对照已完成，下一步评审局部清算54提案；编译/新场次遵循后续授权。检查点独立于旧原入口3/5分母。

定向验收要同时看到：已持有时跳过清算而不耗冷却，随后真正丢怪时仍正常施放并接手。已有Engine USELESS日志和候选/受害者TRACE需能可靠对齐；只见USELESS、只有相邻时间区间或未覆盖该分支，均不算机制验收。实测同时检查正常pull和pmon，不因通关自动认定有效。

跳过清算可能缩短当前强制攻击窗口；收益尚未经实战验证。realm4首次接触过晚的风险仍独立存在，不承诺这一项使整本稳定。
