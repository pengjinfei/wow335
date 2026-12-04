# HoS 新会话交接（2026-11-12）

最初交接仅整理文档和只读核验；随后经用户评审通过、授权实施及验证，已完成下述run2506阶段。
从 [START-HERE](../START-HERE.md) → 本页最新实测增量 → [已实施设计](specs/2026-11-12-hos-healer-smash-design.md) 接手；[牧师移动复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/priest-movement-review/README.md)保留前因。
旧 [11-09交接](HANDOVER-2026-11-09-HOS.md) 保留版本历史；当前动作和环境以本页为准。

后续增量（15:03）：[静态评审记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-healer-smash-design-review-2026-11-12/README.md)已核对源码并修订规则歧义、候选顺序及父动作回落边界；方案仍待人工评审、未实现。本轮68份冻结输入及二进制匹配，未编译或开场；最新环境采样见该记录，以下12:18快照保留历史时间边界。

最新实施增量：用户随后明确评审通过并授权实施；[治疗落点候选](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-healer-smash-2026-11-12/README.md)已完成模块9文件和核心MovePoint可选路径透传2文件，保留正常POINT的治疗读条让位，静态检查/独立复核完成。仅实施授权，未编译/开场、C++断言未运行；固定整本仍4/5。以下保留原交接时状态，不再作为“未获评审通过”的当前依据。

最新实测增量：[run2506结论](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-healer-smash-2026-11-12/brann-checkpoint/FINDINGS.md)。用户另行授权的两份C++测试、四线程配套构建和唯一realm1单场均完成；6次普通局部移动到点并取得后续治疗，正常离场链覆盖，后续2137码怪群901.354秒wipe（5人6死亡事件）。72输入/35配置/pmon与八库均收尾，固定整本仍4/5；本轮授权已用完。实际原场景为`heroic-hos-run-from-brann-h5g`，已用run2505档案纠正下文`heroic-hos-tribunal-event-h5g`笔误。下一项离线复盘后续接战与治疗链，不追加场次。

最新离线复盘增量：[run2506后续怪群复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-healer-smash-2026-11-12/brann-checkpoint/late-pack-review/README.md)已完成。两组三只相隔7.477秒接战；萨满群疗后约1.23秒承伤6,413死亡，后来巨人加入，坦克实际牧师治疗间隔8.106秒。另有坦克/法师死亡后的停步治疗靠近连续三次重复目的地拒绝，不能充当前两次减员根因。下一项先评审治疗靠近恢复的最小方案，并列明接手/治疗目标LOS必要观测。72冻结输入及三产品仓完整差异仍匹配，纯离线无源码修改、编译或新增场次，固定整本仍4/5。

最新设计重评增量：[稳定性评估](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-stability-design-review-2026-11-12/README.md)撤回“后置重复目的地优先作为稳定性主线”的排序。Brann检查点跳过前段任务但未模拟清怪，pack96/146接战不能直接外推原入口；旧版4/5不是新版整本成功率。先明确同版原入口验证计划，再按代表性首死选择坦克接手或治疗补位/输出仲裁，保留已测避险设计。另纠正主坦LOS归因：实际子类Check早已去掉LOS。纯评估，无产品修改/编译/新场次。

11-13执行增量：用户确认继续同版原入口验证，[五场预声明](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/PLAN.md)已冻结并启动；realm1–5各一场原入口，当前进度见同目录`runs.json`/`latest.json`。不重新编译或实施新策略，新批次独立于旧4/5；运行中不按旧收尾结论处理。

11-13最终增量：同版原入口五场已自然闭合，**本版3/5**；realm2/4在Tribunal先失法师后wipe，realm1/3/5通关。八库、配置/pmon及72输入均收尾，无在飞run，五场授权用完。下一项对齐护卫接手全过程，不直接改后置重复目的地。当前统一从[11-13交接](HANDOVER-2026-11-13-HOS.md)接手；上方执行中描述保留为阶段历史。

## 原交接快照（12:18，后续状态见上方增量）

- **固定五场原入口整本仍为4/5，尚未验收稳定。** 唯一失败在Krystallus，四场到达Tribunal均通过；其后诊断检查点独立计数。
- **当前第一优先级：HoS局部治疗避砸击落点方案，状态待评审、未实现。** 用户最后要求整理交接，没有对新方案给出评审通过或新的编译/场次授权。
- 保留已测奉献修复、苦修、现有动作权重和移动锁。先完成设计评审，再按方案实施和定向检查；编译/开场遵循当轮明确授权，默认四线程。
- 定向机制验收后再决定固定五场回归，不直接把五场回归作为下一条命令。

## 最近实战：realm1/run2505

| 项目 | 已验证结果 | 边界 |
|---|---|---|
| 奉献自身范围修复 | 21项真实方法C++边界测试和四线程构建通过；31次自身目标实际施放，6次覆盖旧近战拒绝窗口。 | 空当前目标仅边界测试覆盖；护卫227转坦克同期有嘲讽/普攻，奉献独立接手收益未证实。 |
| 检查点终态 | 牧师552.744秒先倒，最终887.783秒原路线看门狗aborted，停1861码，3名角色4条死亡事件。 | 非通关、非全员wipe；本场未覆盖事件完成后的正常离场。 |
| 环境 | 无睡眠中断，五份阵容匹配run2504，Heroic、cheat0、原前置/Brann对话/路线。 | run2504合盖后终态曾污染，本场已单独排除睡眠因素。 |

[实战FINDINGS](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/FINDINGS.md)是本场结论入口；[候选阶段README](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/README.md)保留运行前文字，勿把其中“尚未执行”当当前状态。

## 牧师死亡归因：已知与未知

1. 六次凝视 `movement_blocked` 全部落在两次59865基础2秒眩晕窗内，基础范围10码；源码控制门禁和时序高度吻合，**实际aura/UnitState当帧位值未采，不能写成完整控制证明**。
2. 48次普通flee路径恢复失败均接在碰撞false之后；10次5码请求被裁为0.025–0.871码，末点距Custodian233仍仅2.7–4.6码，仍暴露于砸击。
3. 两次真正启动的凝视路径都已到点；第二段544.235秒到点后，544.268秒才有普通flee，未抢占尚未完成的该次逃离。
4. 最后位置远离旧凝视234，新凝视243在砸击后82ms生成；不能归因为“flee走回旧凝视”，也不能推断停在旧安全点即可存活。
5. 四次 `no_safe_path` 均缺早期候选拒绝原因；15次牧师凝视动作没有casting拒绝，本段证据不支持先改苦修或优先级。

可复核入口：[priest-movement-review/README.md](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/priest-movement-review/README.md)、同目录 `replay.py` / `analysis.json` / `flee-key-frames.txt`。
app_ms与rel_ms主要差11961ms，换算保留约±3ms误差；原生事件TSV无表头且尾列可空，使用 `rstrip('\n').split('\t')`。

## 待评审方案的实施边界

完整决策、代码索引和A1–A10验收在[设计文档](specs/2026-11-12-hos-healer-smash-design.md)，以下均是**拟议行为**：

- 普通后退/治疗靠近共享HoS局部安全筛选，12码内请求避让、落点离所有相关Custodian至少14码，活动凝视逐段6码净空，并保坦克治疗LOS和距离。
- 治疗靠近另保原待治疗目标可治疗；空当前敌人/选中其他敌人仍可通过250ms缓存的近距入口发现砸击源。
- 凝视保持原16方向/紧急顺序，优先选砸击与治疗条件的交集，无交集保留原凝视安全回落并记录剩余风险。
- 普通候选三圈各16方向、最多48条正常路径，验导航实际末点、碰撞、同层与实际spline，范围内无安全交集则明确失败。
- 原父类继承/意图、范围外父实现、施法/控制门禁和LastMovement锁必须保留；方案尚未添加任何新动作子类、触发器或HoSValueContext。

评审门来自 [tech-design SKILL.md](/Users/nowcoder/.codex/plugins/cache/saas/saas-dev/0.1.5/skills/tech-design/SKILL.md)：状态不是“已评审”时“不开始编码”；只有用户明确通过或跳过该评审后继续。
数字和真实可达性未实测；途中追击、新凝视、坦克移动、原移动锁及其他AoE避让仍可能使站位重新暴露，按A9/A10分别归因。

## 四库工作树与保留项

12:18只读快照见[handover-2026-11-12.json](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/handover-2026-11-12.json)，包括完整未提交文件列表及核验口径。

| 仓库 | 分支 / HEAD | 交接状态 |
|---|---|---|
| 管理库 | `codex/post-merge-stalls-1105` / `8838871` | HoS文档/证据、AK文档、脚本及缓存混合未提交；本次仅整理HoS文档，无新增提交。 |
| 核心 | `main` / `162f697b6` | 已跟踪干净；未跟踪 `pmon_total.json`、`sync.sh`、`sync.since` 保留。 |
| mod-playerbots | `codex/post-merge-stalls-1105` / `33d334a0` | 17个已跟踪文件未提交，含路线、召回、准备短步、交怪、凝视、奉献和观测；全部保留。 |
| mod-raidtest | `codex/hos-knockback-floor-1105` / `cfc87ac` | 既存 `src/Observer/CombatEventBus.cpp` 未提交；另有未跟踪AK `-cc.conf.dist` 场景。 |

HEAD不是完整已测源码。两模块完整差异在[mod-playerbots.diff](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/mod-playerbots.diff)、[mod-raidtest.diff](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/mod-raidtest.diff)，奉献本次局部差异为同目录 `candidate.diff`。
不要reset、清理未跟踪文件、自动同步上游或整体提交混合工作树；计划文档和证据目前也在本地待提交，继续在现工作区接手。

## 冻结版本与环境

最新已测二进制：`azerothcore-wotlk/var/bin/ws-hos-consecration-self-1112`。
SHA-256：`b1e1deddfec4be0d4fa62e611b2a5afcaebc1cffe7444bed0cc3bcf553d53d64`，本次再次匹配。

- 12:18核对68份冻结输入全部一致，其中源码/路线20份；当前未发现worldserver、专用relay、caffeinate或45000–45007监听。
- run2505于10:50收尾：32原配置恢复，68输入匹配，原pmon恢复；10:54最终核验八库未闭合均0。
- 本次未重查数据库；八库0引用[原最终核验](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/final-verification.json)，当前进程/端口核验记录与其区分。
- 没有可继续等待的run。上一轮“边界测试、四线程编译并跑一场”授权已由run2505消耗，交接整理不新增运行授权。

后续获授权的目标仍为realm1原 `heroic-hos-tribunal-event-h5g`、单场、正常前置/两次Brann对话、Heroic/同档阵容/cheat0，保持开盖；不误用旧realm7 Krystallus命令。
构建树 `azerothcore-wotlk/var/build/obj`；四线程命令及启动/归档/收尾按[WORKFLOW](WORKFLOW.md)和[11-09版本索引](HANDOVER-2026-11-09-HOS.md)核对，先读各库AGENTS，冻结新版本后再启动。

## 其他后续项

Krystallus首轮近距Boss查找缺失、准备短步真实覆盖、接战前火元素参与碎裂仍单列待验；先保留已有触发条件。
交怪朝向/实际换目标确认、凝视已验证安全路径和正常离场历史证据见[Tribunal记录](bosses/heroic-hos-tribunal/README.md)，不能从单场或旧版通过外推当前稳定。
其他campaign走[BACKLOG](BACKLOG.md)；可迁移的取证原则已补入[LESSONS](LESSONS.md)。

## 可直接复制的新会话开场

> 按 docs/START-HERE.md 和 docs/testing/HANDOVER-2026-11-12-HOS.md 接手。当前HoS整本固定五场4/5；run2505已收尾，最新已测奉献修复版。优先评审 docs/testing/specs/2026-11-12-hos-healer-smash-design.md，兼顾凝视安全和治疗LOS；它尚未实现或获评审通过。保留奉献、苦修、既有权重/移动锁及四库混合改动；之前的编译/单场授权已用完，未获新授权不要编译或开场。
