# 可评审单变量：清算之手执行前确认目标仍需嘲讽

状态：**用户已同意、实施并完成四线程构建及两次分别授权的检查点。** 首场受重置中断，重置窗口外同版run2509于462.255秒Tribunal自然wipe；清算守卫未使接手稳定，首死时冷却仍0。[最新复盘](../tribunal-hor-useful-2026-11-13/brann-after-reset/FINDINGS.md) · [首场重置审计](../tribunal-hor-useful-2026-11-13/brann-checkpoint/FINDINGS.md) · [实现与边界验证](../tribunal-hor-useful-2026-11-13/README.md)。下文保留设计与验收要求，严格reason证据和生存净收益尚未验收；原入口旧批次3/5不变。

## 问题与目标

已入队的清算动作在执行时可以读到新的current target；realm2/314施放前同帧已攻击坦克，仍消耗清算，真正转向法师时处于冷却。五场护卫44次清算中9次有同类同帧依据，覆盖所有realm。目标是使清算动作在执行前判定自己的提案是否仍有用。

仅在`CastHandOfReckoningAction`新增`isUseful()`覆写，声明在`PaladinActions.h`，实现在`PaladinActions.cpp`。建议逻辑：

```cpp
bool CastHandOfReckoningAction::isUseful()
{
    Unit* target = GetTarget();
    return target && target->GetVictim() != bot && CastSpellAction::isUseful();
}
```

实时受害者就是自己时返回false；其余目标继续父级有用性、可行性与执行流程。没有受害者的正常拉怪仍可进入父级，目标为空仍拒绝。原技能已持有目标时没有67485额外伤害，因此保留清算作重新接手，而不是用它提前延长强制攻击。

```mermaid
flowchart LR
    A[清算提案入队] --> B[执行前重新读目标和实际受害者]
    B --> C{目标已攻击自己?}
    C -- 是 --> D[USELESS，继续其他动作]
    C -- 否 --> E[原父级检查和施法路径]
```

**不放到isPossible：** 现有Engine会为IMPOSSIBLE推送正义防御等替代动作，可能继续消耗另一枚嘲讽；USELESS不推该替代链。也不只改LoseAggroTrigger，因为那不能约束队列中稍后执行或重选目标的提案。

## 调用方、范围与边界

- 动作工厂`PaladinAiObjectContext`创建同一个清算动作；坦克和通用圣骑工厂的`hand of reckoning` / `taunt spell`别名继续落在原类，均接受该守卫。
- 原`lose aggro`、队友正义防御、奉献、坦克目标排序和冷却不变；不引入HoS特判、参数、额外扫描或状态。每次多一次目标指针和受害者比较，O(1)。
- `PaladinPullStrategy`也会选择清算作为拉怪技能；实施核对已确认PullAction先拒绝in-combat目标、设置current target，再通过DoSpecificAction/Engine::ExecuteAction进入本类isUseful。无受害者目标边界放行，实战正常拉怪仍待后续验证。
- 影响所有使用该动作类的圣骑，而不是只影响Tribunal。另一坦克/队友持有、无受害者、冷却/LOS/GCD拒绝、实际目标在前置后改变，都须验证。既有副坦分工检查保持原样。
- 当前`HasAggroValue`没有2秒缓存，本方案不修其缓存或通用队列寿命。确切旧提案来源尚未记录，不扩展为队列重写。

## 验证与停止条件

1. 实施后先做小型真实方法边界验证：null、自身持有、队友持有、另一坦克持有、无受害者、父级拒绝；检查USELESS不进入RD替代链，以及前置重新入队后重新判定。复用已有C++边界测试方式，不写一套假逻辑模拟器。
2. 静态检查两处修改、所有工厂/别名和pull路径；确认不改isPossible与Execute的正常施法规则。需构建时使用后续明确授权及`MTHREADS=4`。
3. 新授权实战先验证定向机制：已持有时USELESS且清算冷却不被消耗；真正转向队友时原清算动作仍可正常命中、造成适用的67485伤害并重新接手。没有触发该窗口的通关不算机制验收；仅观测到同类复现但未记录实时有用性分支，也不能算通过。
4. 同时记录是否出现更早队友受击、RD替代消耗、正常拉怪卡住、持续仇恨仍不够；出现这些情况不靠同时上调权重或输出节流来掩盖。
5. 机制通过后再决定同版原入口批次；Tribunal检查点独立于整本分母。没有新实测前，仍为旧版原入口3/5。

## 已知限制

跳过提前清算可能缩短当前强制攻击窗口，不能按旧时间轴断言省下的冷却一定救回法师。realm4第四波的首次候选/接触过晚仍是独立风险，本候选不承诺修复它。输出协同、坦克持续伤害和交怪确认长期条件都留待本变量结果后再选择。
