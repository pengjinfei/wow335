# START-HERE 历史快照（2026-11-12交接前）

本页冻结交接前完整入口，内部链接已按归档位置调整；当前入口为[START-HERE](../../START-HERE.md)，接手见[11-12交接](../HANDOVER-2026-11-12-HOS.md)。以下旧“最新状态”、授权与运行命令仅作历史。

# 新会话接手

更新：2026-11-12。此文件只保留当前工作面和操作边界；跨副本结果在 [`testing/BOSS-LEDGER.md`](../BOSS-LEDGER.md)，文档组织规则在 [`testing/README.md`](../README.md)，冻结的旧入口在 [`testing/archive/START-HERE-2026-09-21.md`](START-HERE-2026-09-21.md)。

## 当前工作面：英雄岩石大厅（HoS）

- [11-09 交接文档](../HANDOVER-2026-11-09-HOS.md) 汇总进度、待办顺序、四库工作树、冻结二进制与恢复流程。
- **当前整本 4/5**。召回修复版固定五场中一场在 Krystallus 团灭，四场 Tribunal 均通过。上一批 H2 为 3/5，检查点独立计数。
- **下一项**评审并实施[HoS 局部治疗避砸击落点方案](../specs/2026-11-12-hos-healer-smash-design.md)（待评审）。普通后退/治疗靠近按实际路径取砸击、凝视和治疗距离/LOS的交集；拟12码内触发、14码外落点，紧急凝视优先取交集并保留原逃生回落。仅HoS局部适配，奉献、苦修和既有权重/移动锁保留。本轮只产出设计，20份已测源码/路线指纹不变，无编译或新场次，固定整本仍4/5。[run2505复盘及证据边界](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/priest-movement-review/README.md)。
- **本机无在飞测试**：run2505于10:50:00自然终态后收尾，八库未闭合0、无专用world/relay/caffeinate或监听残留，32原配置/68冻结输入恢复，五阵容匹配run2504、cheat0。最新已测`ws-hos-consecration-self-1112`，SHA-256 `b1e1deddfec4be0d4fa62e611b2a5afcaebc1cffe7444bed0cc3bcf553d53d64`。本轮授权已用完，未补跑第二场。

## HoS 历史推进记录

### 2026-11-10 HoS Tribunal 离场门禁检查点

- realm1/run2498 实测离场门禁 12 条受节流的暂停日志。原团灭对应波次五人存活，后续法师在距坦克 16.86 码时被护卫击杀，两项嘲讽仍冷却。539.623 秒自然团灭，完成后离场未覆盖，八库已收尾。[检查点证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#布莱恩检查点-realm1run24982026-11-10)。

### 2026-11-10 HoS 首轮近距探针原入口实测

- realm1/run2497 五次近距 Boss 查找失败，距队友 1.93–3.98 码，散开均未入队。查找恢复后赶上首轮，权重 56 击退前六次入队、两次派发 5 码，1.25 码为零。牧师首轮有效碎裂伤害为 0。本场在 Tribunal 自然团灭，1,999.538 秒，八库已收尾，固定整本仍为 4/5。[原入口证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#同-tick-原入口实测-realm1run24972026-11-10)。

### 2026-11-10 HoS 首轮散开对齐

- run2495 萨满击退前空目标、距法师 5.02 码，散开以 11 入队。run2496 击退时仍为空目标，最近队友 30.51 码。选中 Boss 后自身威胁列表仍为空，首轮碎裂后才第一次入队。保留当前触发条件。[首轮对齐](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#realm1-两场首轮对齐2026-11-10)。

### 2026-11-10 HoS 准备短步候选原入口诊断已收尾

- realm1/run2496 使用冻结候选版从原入口自然通关，2,321.757 秒，前置死亡 1 人。牧师首轮碎裂承伤 8,673 并存活。萨满权重 56 共入队 67 次，均在首轮碎裂后，9 次成功派发均为 5 码。1.25 码派发与到位均为 0。八库已收尾，本场独立于固定五场。[原入口证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#原入口诊断-realm1run24962026-11-10)。

### 2026-11-10 HoS 准备短步候选检查点已收尾

- realm7/run2502 候选版 182.506 秒零死亡击杀。牧师首轮碎裂承伤 8,356 并存活。权重 56 与 1.25 码派发均为 0，准备短步仍待原入口实测。八库已收尾。[检查点记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#候选检查点-run25022026-11-10)。

### 2026-11-10 HoS 召回修复版五场整本已收尾

- 固定五场原入口 **4/5 通关**。唯一团灭在 Krystallus，四场到达 Tribunal 均通过。普通图腾实测 123 次施放并清空火槽。realm1 牧师首轮被两名队友的碎裂叠加打了 17,066，八库已收尾。[实测记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回修复后五场原入口回归2026-11-10)。

### 2026-11-09 HoS 普通图腾召回自身目标已验证

- run2499 两次脱战召回均读取 `self target`（萨满 1155），实际施放 36936，随后火槽 GUID 均归零。同版 run2498 的三次活跃 2894 仍被触发器保护。八库已收尾，原配置已恢复。[实测记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回自身目标实测2026-11-09)。

### 2026-11-09 HoS 普通图腾召回空目标已实测

- realm7/run2497 原检查点 159.291 秒零死亡击杀。恢复期 10 次天怒图腾召回触发通过并入队，`isUseful()` 全部返回 `no_target`，实际 `current target` GUID 为 0。全场无 36936 施法事件。八库已收尾，配置已恢复。[实测记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#普通图腾脱战召回空目标实测2026-11-09)。

### 2026-11-09 HoS 活跃火元素保护已实测

- realm7/run2496 原检查点 189.665 秒零死亡击杀。恢复期活跃 2894 火图腾距萨满 15.41 码，两次均由 `fire_elemental_protected` 拒绝召回。三次触发评估都失败，动作探针无执行样本，`no_target` 仍需直接确认。八库已收尾。[实测记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回保护实测2026-11-09)。

### HoS 图腾召回动作目标已回放

- run2495 四次召回均发生在成功清除当前目标之后，按源码还原为 `current target` 为空、`isUseful()` 提前返回。已补判定点 TRACE，待授权编译并实测。火元素保护的 2894 和 30 码边界已静态核对，活跃火图腾分支仍待采。[召回复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回动作目标回放)。

### 2026-11-09 HoS Krystallus 原检查点探针已收尾

- realm7/run2495 四线程构建，197.270 秒零死亡击杀。前置碎片怪首次接战牧师时正义防御冷却为零、视线均通，2.472 秒后实测命中。四次普通火图腾召回触发通过，动作均报 `USELESS`，无实际施法。下一项核对召回动作的实际目标和失败条件。Boss 阶段未复现小怪重叠，火元素图腾保护分支未采到。[探针实测](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#krystallus-原检查点探针实测2026-11-09)。

### 2026-11-09 HoS Krystallus 两场首轮复盘

- realm2 首轮碎裂前小怪对牧师打了 11,609，碎裂后剩 493，控制者普攻致死，坦克在死后 220ms 才成功接手。realm5 牧师接战前已回满，首轮叠加碎裂 16,658；火元素在接战前 23.067 秒召出，正常碎裂会选中仍存活的元素。下一项用原检查点采击退前活怪及接手门禁、接战前活跃火图腾槽及召回门禁。[首轮复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#krystallus-两场团灭首轮复盘2026-11-09)。

### 2026-11-09 HoS H2 五场整本已收尾

- 固定原入口 **3/5 通关**。两场团灭均在 Krystallus，三场 Tribunal 均通过。E1 九条提前入选都遇正义防御冷却，无新增实际提前命中。两场 Krystallus 失败分别涉及碎裂后小怪击杀治疗、接战前已有火元素参与碎裂。优先复盘两处首轮窗口，Tribunal 单列冷却结束至下一次决策之间的漏接。八库已收尾，32 份配置恢复，25 份阵容快照匹配。[五场回归](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-五场入口整本回归2026-11-09)。

### 2026-11-09 HoS Tribunal H2 检查点与 E1 首击

- 四线程增量编译通过，realm7/run2494 原检查点 485.353 秒零死亡通关。H1 同类窗口七次重试均因重复目的地被拒，原移动继续并恢复治疗。E1 护卫 253 的 31790 实际命中，光环生效后改追坦克，首击也打坦克，发生在光环结束后。保留现有策略，下一步整本回归验证重复性，最近整本仍为 3/5。[实测记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-移动拒绝与提前嘲讽实测2026-11-09)。

### 2026-11-09 HoS Tribunal H1 重试与 E1 施法复盘

- 两次 H1 重试失败后，牧师仍连续靠近；旧日志没有拒绝分支，已补只读日志待编译。H1 中 E1 的五次未施放逐次确认为三次冷却、两次昏迷。下一场同时看 H1 拒绝分支与 E1 严格通过后的 31790 和首击。[复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h1-重试与-e1-施法门禁复盘2026-11-09)。

### 2026-11-09 HoS Tribunal 治疗断档 H1 检查点已验证

- 四线程构建通过。realm7/run2493 检查点 462.154 秒零死亡通关。新触发执行三次，一次成功靠近，坦疗距从 31.751 缩到 8.255 码，随后牧师给坦克有效治疗共 2,671。八库已收尾，整本仍为 3/5。E1 五次提前选中均未实际嘲讽，仍待验。[检查点结果](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h1-检查点结果2026-11-09)。

### 2026-11-09 HoS Tribunal 提前接手 E1 检查点未覆盖

- 四线程增量构建通过。realm7/run2492 原检查点 435.107 秒团灭，坦克先倒。511 条护卫候选中提前入选 0，未验证新分支的 31790 命中或首击转向。八库与原配置恢复已核验，整本仍为 3/5。[检查点结果](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#e1-检查点结果2026-11-09)。

### 2026-11-09 HoS Tribunal 首击漏接 D4 已收尾

- run2491 检查点 472.541 秒通关，1 人死亡。两只护卫距萨满 6.408 码时正义防御严格通过、效果池仅两只。当前目标已被清算之手接住，备选未入队，198/199ms 后两只首击萨满共 5,975。牧师死亡另由护卫对坦克施放顺劈造成。
- 下一项定向试验护卫即将进入近战时提前接手，验证实际 31790 和首个普攻对象。D4 复用冻结诊断版，八库收尾，整本仍为 3/5。[实战记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d4-备选未触发时的首击漏接2026-11-09)。

### 2026-11-09 HoS Tribunal 首击前探针 D3 已收尾

- run2490 零死亡通关，472.415 秒。护卫 249、250 距法师 17.771 码（近战门槛 5 码）时严格检查通过，原备选正义防御同 tick 命中三只，三只首次普攻均打坦克。八库和日志配置已恢复。整本仍为 3/5。
- 原 D2 的 84ms 缺实测，D3 另证同类窗口能提前接住。下一项查备选未触发、严格可施法且三只以内仍首击队友的窗口，避免把已有覆盖或三目标上限误归因于贴身筛选。[实战结果](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d3-实战结果2026-11-09)。

### 2026-11-09 HoS Tribunal 可施法漏接窗口 D2

- 原检查点 run2489 自然通关，473.636 秒、零死亡。17 次护卫普攻非坦克，16 次匹配实际受击者。9 次采样时尚未贴身，7 次仍有相关技能冷却，未找到符合实测可用条件的漏接。八库收尾，冻结输入和配置恢复已核验。整本仍为 3/5。
- 护卫 226、227 在未贴近法师的采样后 84ms 普攻，正义防御在下一次触发命中两只。下一项补同一护卫到受击者的近战距离及正义防御严格施法判定，区分可提前接手和必须等待。[D2 证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d2-可施法漏接窗口复核2026-11-09)。

### 2026-11-09 HoS Tribunal 正义防御零冷却失败复核

- D1 三次均在 `Spell::CheckCast` 前被失控状态挡下。Ground Smash 命中后 859、1382、1909ms 三次失败，2 秒窗口后首次成功，同时嘲讽当前护卫 226 和另一只护卫 227。较早的视线错误码 47 属于另一 tick。
- 下一项用坦克可行动且技能确实可用的漏接窗口验证目标策略。此次为归档复盘。[原始日志与复算](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#正义防御零冷却拒绝复核2026-11-09)。

### 2026-11-06 HoS Tribunal 逐次候选诊断 D1

- realm7/run2488 原检查点 502.056 秒自然通关，零死亡，八库收尾，原配置指纹已恢复。仅启用诊断日志，独立于整本统计。
- 四次护卫普攻非坦克中，三次与逐只决策对齐，均已进候选并为坦克当前目标。正义防御跳过当前目标，清算之手均实际冷却。另有 30 条未进候选的采样，未对齐到这三次普攻。
- 下一项查正义防御冷却和 GCD 均为 0 但施法检查失败的具体返回码，再核对能否补接当前目标。[D1 数据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#逐次候选诊断-d1)。

### 2026-11-06 HoS Tribunal 护卫 242 漏接复核

- 首次普攻时两个嘲讽按基础冷却均未转好。改打法师时，队友前后采样距坦克 34.90 码，超过正义防御队友筛选门槛且静态视线不通。坦克到 465.703 秒已选中 242，清算之手仍冷却，29ms 后阵亡。
- 451.944 秒打萨满时两个基础冷却名义结束，队友距 18.80 码、静态视线通。该窗口缺逐次候选与实时技能/视线数据，下一项按 GUID 采候选及施法门禁。静态探针已收尾。[详细复核](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#242-的候选冷却距离和视线复核)。

### 2026-11-06 HoS Tribunal 护卫接怪检查点（16:09 已收尾）

- 使用 1051c16d 原冻结二进制及同档装备，realm7/run2487 前置和两次 Brann 对话完成，Tribunal 自然团灭。32 条护卫嘲讽命中后，21 条首个可见普攻打坦克、4 条打非坦克、7 条无可见普攻。
- 两只护卫先打坦克，再于嘲讽后 4.265、5.641 秒转打盗贼。4 次护卫直接击杀里 3 次发生在该护卫首次嘲讽前。另有一次 `miss=0` 后 235ms 普攻击杀萨满，光环与当时受害者指针未观测。
- 下一项优先定位未接手护卫的候选与技能门禁，单独补嘲讽早期例外的观测。本轮只跑检查点，八库已收尾。[逐只护卫时间线](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md)。

### 2026-11-06 HoS石化前可达点评分（15:38 五场整本已收尾）

- playerbots `1051c16d` 用 50833 周期和 50836 层数推算移动预算，按候选及队友石化前预计位置评分，保留能改善间距的部分移动。四线程构建、定向检查及规范通过。P1 零死亡击杀。
- 固定入口整本 **3/5 通关**，前置和 Krystallus 各一次团灭。四场接战 Krystallus，三场击杀；三场进入 Tribunal 均通过。217 次带窗口派发含 38 次部分路径评分，13 次可比站位采样误差均在 1 码内。
- 安全散开未验收。run2493 治疗末步预测与实测相差约 0.01 码，仍在先被小怪压血后承受 9,806 碎裂死亡。下一轮先用 Tribunal 检查点观察护卫被接手后的实际攻击对象，前置相同技能重复首杀单独追踪。[完整回归及证据](../../investigations/hos-shatter-reachable-2026-11-06/README.md)。
- 15:38:21 八库自然全闭合，测试服务与 helper 已停，30 份快照匹配原基线，32 份配置与冻结输入指纹一致。

### 2026-11-06 HoS法师石化窗口回放

- realm1/run2492 法师最后一步距石化 1.107 秒，终点直线距离 5.23 码，按途中减速只可走约 1.83 码，符合采样。法师碎裂时距萨满 23.35 码，石化期间被小怪再打 3,427，碎裂前最后采样只剩 788 血，随后承受 7,563 碎裂死亡。
- 两人即使走完最后一步，预计末点相距也仅 25.20 码。下一项复算石化前沿路径的可达位置与相互间距，保留有收益的部分移动。[时序和复算](../../investigations/hos-shatter-short-step-2026-11-06/README.md#run2492-首轮法师死亡回放)。

### 2026-11-06 HoS首轮碎裂短步（11:52 五场整本已收尾）

- playerbots `codex/post-merge-stalls-1105`/`a5dd4a4c` 在原 5 码候选全无改善时试 2.5 码短步，仍使用实际路径末点评分与原地板约束。20 项定向检查、四线程构建、CPP linter 和改动行格式通过。P1 单 boss 自然击杀，零死亡。
- 固定入口整本 **2/5 通关**，一场零死亡。一场在 Tribunal 团灭，两场在 Krystallus 前团灭。三场到达 Krystallus 并击杀，治疗直接碎裂死亡 0/3，最高同次 13,054，法师仍一次死于碎裂。
- 49 次短步包含准备阶段 11 次、击退后 38 次，41 次在两秒内观测到距终点不超过 1 码。安全散开未验收。下一项把实际路径长度和预计用时与石化前剩余窗口对照，旧治疗点的 2.5 码末点实际绕行 7.3 码。[逐场结果与证据](../../investigations/hos-shatter-short-step-2026-11-06/README.md)。
- 11:52:56 自然全闭合，八库未闭合 0，测试服务与 helper 已停。30 份快照匹配基线，32 份原配置与冻结输入指纹保持一致。

### 2026-11-06 HoS实际导航终点评分（10:30五场整本已收尾）

- playerbots `codex/post-merge-stalls-1105`/`5b2d05e` 用 NORMAL 路径末点校验地板、步长、boss 范围和队友间距，派发所选路径。14 项定向检查、四线程增量构建、CPP linter 和改动行格式通过。
- P1 realm7/run2484 自然击杀，226.910 秒，法师碎裂死亡一次，治疗最高同次 5,710。初始 spline 与评分终点一致 98/98。
- 固定入口整本 **3 通关、2 次 Tribunal 团灭**。五场 Krystallus 击杀，478 次派发初始终点一致，379 次随后两秒内观测距终点不超过 1 码。治疗、法师和萨满各一次直接碎裂死亡，治疗最高同次 20,380。下一项核对 realm1 首轮准备、击退与石化窗口内三名施法者的实际间距和移动时机。[结果和证据](../../investigations/hos-shatter-endpoint-2026-11-06/README.md)。
- 10:30:57 自然全闭合，八库未闭合 0，测试服务和 helper 已停。30 份快照匹配基线，原配置及冻结输入指纹通过。源码库 tracked clean，未推送。

### 2026-11-06 HoS法师碎裂侧移（00:14五场整本已收尾）

- playerbots `codex/post-merge-stalls-1105`/`bba8a50f`：只在原12直线候选全无改善时，将越界候选投影到原范围内侧，尝试侧移；保持地板/当前间距/活动终点/MoveTo守卫。580个实际函数体检查、-j4构建、CPP linter/改动行格式通过；未推送。
- 原N3 realm1能移动却9次无候选，几何复现支持边界侧移；两个高度合格历史点均完整导航。realm2地刺低血后冰箱，整个窗口不能移动且没有50833/50812；当前核心友方免疫规则另列，未修改或取消保命技能。
- 固定P1 realm7/run2483自然kill/181.665秒/0死，35条arc请求接受、28条后续2秒执行观测距请求≤1码、治疗最大同次4,619；两个历史高度合格点均完整导航。23:35:50已清服务/helper、八库未闭合0、指纹不变；检查点永久排除整本分母。
- 同一冻结版本N1固定五场原入口整本 **1 kill/4 wipe**（前置1、Krystallus1、Tribunal2），唯一通关零死亡，失败未替换、不与P1/旧N3混算。四场Krystallus暴露、三场完成，法师直接碎裂死亡0/4，治疗仍1/4、最高同次14,105；**安全散开未验收**。N1接受110条arc请求、85条后续2秒执行观测距请求≤1码，坦克散开接受0。
- **下一项实际导航落点参与间距评分/准入**：治疗失败现场spline终点偏离请求3.348码，原生PathGenerator虽为NORMAL仍复现3.4码偏差；首轮准备间距仍有不足。保留地板/正常技能，不把moved=true当安全抵达。#33与[完整记录](../../investigations/hos-shatter-arc-2026-11-05/README.md)列逐场失败、冰箱边界和探针。
- **无在飞测试**：11-06 00:14:59自然全收尾，八库未闭合0、八端口/world/helper无残留，MySQL保留。30份快照valid/cheat0匹配基线、32个原配置及冻结源码/binary/路线不变、N1无睡眠中断。core162f697b6、raidtest cfc87ac未改，三个源码库tracked clean、未推送，管理库既有混合改动保留。

### 2026-11-05 HoS实际间距/窗口（23:04五场整本已收尾）

- playerbots `codex/post-merge-stalls-1105` HEAD=`f5822ae5`（tracked clean）：eec60cb6提前散开11/65阶段，f5822ae5补坦克角色保持与一致评分，候选仍严格改善当前间距；地板/步长/圈外门禁保留。469个函数体检查/-j4/规范通过，未推送。
- P1与最终P2检查点均0死；P2实测33次非victim角色坦克保持、坦克散开移动0、一条新评分准入、治疗无正数碎裂。第一阶段N1整本2/5（Krystallus1wipe、Tribunal2wipe）已自然闭合，所有失败保留、不混算。
- **N2整批环境失效**：20:39合盖睡眠（caffeinate仍持有断言），20:59:15五场同秒入口aborted，约1077秒world diff、尚无Krystallus覆盖。原5条全留，0个有效验收样本，不计最终修复胜败；22:06:31已清服务/helper并确认八库未闭合0。
- 用户确认保持开盖后，独立N3固定五场原入口整本 **3 kill/2 wipe**（前置、Tribunal），同f5822ae5/P2/N2完全相同binary、原Heroic/heroic5gear-n5talents-v2/cheat0/路线/4500秒。失败未替换，不混算其他批次；四场完成Krystallus，治疗碎裂死亡0/4，但最高同次14,809、两场法师仍被坦克碎裂击杀，安全散开未全面验收。
- N3实测117条准备移动接受、306条victim为空的角色坦克保持、坦克散开接受0、新评分准入9；moved=true不等于抵达，坦克正常击退保留。下一项两次法师死亡的实际移动/石化窗口，再处理Tribunal护卫压力。#32与[完整报告](../../investigations/hos-spread-window-2026-11-05/README.md)列逐场失败/死亡及覆盖限制。
- **无在飞测试**：23:04:44全批自然收尾；最终复核八库未闭合0、八端口及world/helper无残留，MySQL保留；85份快照匹配原基线，源码/binary/路线/八套配置不变，N3无睡眠中断。core162f697b6、raidtest cfc87ac未改，三个源码库tracked clean、未推送，管理库原混合改动保留。

### 2026-11-05 HoS火元素门禁（18:51已收尾）

- playerbots `codex/post-merge-stalls-1105` HEAD=`8c8d5e27`：391ef267补纯执行观测，8c8d5e27让七种原召唤动作也识别当前选中的活Krystallus。D0捕获本人威胁表空/combat=false仍选中boss，旧倍率1且召唤OK，已排除动作别名漏配；不改共享选敌、职业/散开/地形或配置。
- 固定F1正常规则单boss **5/5 kill**，26次原识别缺口全部倍率0；boss交战后火元素施法0、火元素碎裂0，前置普通怪正常召唤3次保留。D0独立观测排除效果分母，不与旧S1或整本混算，不宣称胜率提升/整本稳定。
- **安全散开仍未验收**：仅realm3零死亡，治疗仍三场遭队友叠加碎裂致死（同次15,844/18,225/20,376）。下一项实际安全间距与运动时间窗口，保留防跌落，不以5/5击杀掩盖减员；未选中boss前/已有宠物不在新增识别覆盖。
- 39个实际函数体断言/-j4/CPP linter/改动行格式通过，整文件既有警告留证。30份快照valid/cheat0、规范指纹匹配原基线，八套配置及冻结输入不变。core162f697b6、raidtest cfc87ac未改，三个源码库tracked clean、未推送，管理库既有混合改动保留。
- **无在飞测试**：18:51:15全部自然闭合并停worldserver/helper，最终只读复核八库未闭合0、八端口/进程无残留，MySQL保留。#31与[本轮报告](../../investigations/hos-summon-gate-2026-11-05/README.md)列逐场终态、执行日志和限制。

### 2026-11-05 HoS碎裂实际散开（18:19已收尾）

- playerbots `codex/post-merge-stalls-1105` HEAD=`e72ee064`：1b9459a6补执行观测，e72ee064修圈外不得更远/避开队友活动spline终点；core162f697b6、raidtest cfc87ac未改，三个源码库tracked clean、未推送。18个实际函数体断言、-j4构建/linter/改动行格式通过；整文件既有格式警告留证。
- S0一场仅观测，证实全12候选范围拒绝及治疗/法师同时选相同终点；固定S1五场正常规则房间单boss **4/5（1wipe）**，不混入HoS整本分母、不量化胜率改善。S1未记录全范围拒绝、100ms内同时相同终点或16,727单击，但五场均有碎裂减员、治疗两场死亡，**安全散开尚未验收**。
- 实际致死队友间距约13–18码，已脱离旧0.6/1.8码重叠；唯一wipe治疗还被火元素额外碎裂15,400，同次总28,567。另一治疗同次21,190；不能用单击下降替代总风险。30份开场快照valid/cheat0、规范指纹匹配基线，原装备/难度/前置不变。
- **无在飞测试**：18:19:42全部自然闭合并停worldserver/helper，八库未闭合0，最终只读复核及源码/binary/配置指纹不变，MySQL保留。管理库原有混合改动保留。
- **下一步**：火元素召唤门禁漏过额外碎裂，再处理有限地形/运动窗口内的实际安全间距，随后固定版整本回归；保留防跌落规则。#30与[本轮报告](../../investigations/hos-shatter-spread-2026-11-05/README.md)列逐场终态/死亡证据；旧N1整本3/5不与此单boss4/5混算。

### 2026-11-05 HoS地板外快捷路径判据（17:49已收尾）

- playerbots `codex/post-merge-stalls-1105` HEAD=`ddca2ff6`：仅修正SearchForBestPath深层地板fallback，排除误作完整导航的0x11快捷路径；raidtest独立`codex/hos-knockback-floor-1105`/cfc87ac只读collision探针。core main162f697b6无源码改动，本轮核心空分支已清理。两模块tracked clean，未推送。
- 原旧flee目标无碰撞地板、底层地形约0，普通路径却保留207高度；核心collision会从平台内截回边缘，故不修改正常击退或保留虚构地板。13个实际函数体断言、-j4构建、linter及改动行格式通过；不能据此声称历史原始调用已逐毫秒复现。
- **完整批次已闭合**：N1最终候选五场3/5（2wipe均由Krystallus碎裂减员起始，其中一场领队恢复冻结）；C2旧e7f8a2c0独立一场0/1。全部自然终态，不替换、不与H1/C1或K0/K1诊断混算，不能由小样本推断胜率收益。六场最低map599记录z均≥184.65，未记录旧z≈0形态；不是全体落层机制根治结论。
- **无在飞测试**：17:49:17八库未闭合0，无worldserver/relay，本轮caffeinate已停，MySQL保留。40份快照valid/cheat=0且匹配基线，源码/binary/八套配置/路线指纹不变。
- **下一步**：Shatter实际散开不足（两次候选失败治疗都被单次16,727击杀），再核对既有召唤物额外碎裂；保留防跌落/攻击门禁。#29判据已修，历史完整落层链及#28异常持有者几何仍留现场边界。固定版本、逐场终态和证据见[落层调查](../../investigations/hos-knockback-floor-2026-11-05/README.md)。

### 2026-11-05 HoS视线外战斗持有（15:43已收尾）

- 两处恢复准入条件冲突已修：选敌按LOS过滤，原始攻击者非空却同时挡住路线Trigger/isUseful。playerbots `codex/post-merge-stalls-1105` HEAD=`e7f8a2c0`、tracked clean；c1be01d8修准入，e7f8a2c0改用已有RefGet避免向量复制。源码门禁/缓存等价断言、-j4构建及规范检查通过，未推送。
- **完整批次**：H1固定c1be01d8五场2/5（3wipe：两次Krystallus含领队死亡恢复冻结、一次Tribunal）；C1旧46c6c853独立一场0/1 Krystallus wipe。六场自然闭合、不混算，不从小样本证明收益。现场已有恢复段尝试，但不是旧近距Shaper复现。
- **最终e7f8a2c0诊断另列**：D1 realm7/run2475接管过晚未确认旧点，临时策略及共享acore_playerbots设置已精确恢复；D2 realm7/run2476在12分钟内未获合格实际快照，15:43:02软停止，未改策略/移动/持久化。两者永久排除整本分母，不再补诊断。
- **无在飞测试**：15:45:09八库未闭合均0、八个worldserver及本轮relay/caffeinate均停，MySQL保留。源码/最终binary/原六场配置指纹不变，40份开场快照有效且匹配基线。
- **未完成边界与下一步**：原Shaper坐标无vmap地板、双向部分路径，实际合法视线脱困未验收；先捕获NPC异常形成前后的移动/技能，不预设击退根因。BACKLOG #28保留此项，Krystallus/Tribunal崩盘另列。固定版本、逐场结果与恢复证据见[持有者调查](../../investigations/hos-combat-holder-2026-11-05/README.md)。

- 三场H1失败已细化：一次治疗被Shatter18,626瞬杀；一次治疗以技能效果运动降到z≈0、四人死亡后恢复冻结；Tribunal护卫末120秒占伤害58.1%。优先核查技能击退落点、实际散开、护卫嘲讽后转目标；不凭last_move=flee认定主动逃跑导致掉落。见[逐场死因](../../investigations/hos-combat-holder-2026-11-05/WIPE-ANALYSIS.md)，仅只读分析，无新场次。

### 2026-11-05 共享停滞修复（13:54 已收尾，优先于下方历史）

- 管理库/playerbots新分支 `codex/post-merge-stalls-1105`；playerbots HEAD=`46c6c853`、tracked clean，五项改动各自提交（上轮自身附魔/AK坡道，本轮聊天/饮食/导航），未推送。core main=`162f697b6`、raidtest dev=`ab1ce4e`未改；管理库原有混合改动仍保留。
- 本轮机制已验证：每次更新最多生成一条回复、非随机账号AI bot进入既有bot冷却；两处吃喝门禁排除无站起中断位的被动恢复；孤立点沿已有近距且有LOS的反向路径邻点正常步行回退。-j4构建、源码条件断言、C++ linter及改动行格式通过；原175.6秒未直接复现，不冒称彻底根治。
- 独立完整批次：旧UP观测D1 **2/3**；HoS聊天修复控制B1与饮食修正B2均 **1/5（3wipe/1aborted）**，B2尚无本轮导航修改；UP最终U1 **2/5（3wipe、无入口卡死中止）**。不混入旧sync1104b的UP2/4、HoS0/4，C1/C2/F1/F2/F3永久排除整本分母；不能据小样本宣称胜率收益或稳定。
- **当前无在飞测试**：最后自然finished_at=13:54:12；八个worldserver及本轮FIFO/caffeinate已停、八库未闭合均0，MySQL保留。最终ws-postmerge-stalls-1105 SHA9e0b0fe4…；源码/路线/配置/binary指纹不变，155份开场快照一致且有效。
- 下一步候选：HoS视线外Shaper持有战斗却无攻击目标（BACKLOG #28），再分别处理Krystallus/Tribunal及UP斯卡迪/伊米隆崩盘；#27原长耗时调用链仍保留追踪。完整固定清单、终态、恢复核对见[共享停滞记录](../../investigations/post-merge-stalls-2026-11-05/README.md)。编译继续遵循后续用户授权，默认-j4；不自动同步上游或更改装备/cheat。

### 2026-11-05 上游同步后核对（11:46 已收尾阶段）

- 11-04 已合并上游 core 478 / playerbots 112 个提交。当前 core main=162f697b6、playerbots main=e0f7c0e0、raidtest dev=ab1ce4e；旧 AK 实验分支已进入 main。core/playerbots 的 fork 远端 main 已只读核实匹配；playerbots 的 ahead 129 是本地 mine/main 陈旧，并非未推送。
- 8 份运行配置已迁移为 Playerbots.*，本地十个定制值一致且有旧配置备份。11-05 最终候选 ws-ak-stability-1105，SHA-256=45061ca6…；包含 e0f7c0e0 之外的两处自身附魔 guard，另加载 AK 11 个坡道到达点。源码/路线尚未提交，不能只用 HEAD 代表已测版本。
- 初步回归：AK 两批分别 4/8、2/4；DTK 本地等待缺陷修复后 3/4；UK 4/5；AN/GD/Nexus/HoL 各 1/1；UP/HoS 各 0/1。版本/失败分类见 [同步调查](../../investigations/upstream-sync-2026-11/README.md)，不能由小样本宣布全量无回归。
- 11-05 已实施：正常交易中自身装备被错误预约交易附魔的分支已复现并修复，前后机制 smoke 通过；AK 局部坡道修正通过 3 次检查点与 5 次入口整本的目标段执行验证。最终 AK **3/5（1 wipe、1 aborted）**，UP/HoS 在旧 ws-sync1104b 上各补四场，分别 **2/4、0/4**；不能跨版本合并分母，尚未完成稳定性验收。
- 当前八个 worldserver 及本轮 helper 已停，8 库无未闭合 run，最后终态 11-05 11:46:11。下一步优先独立复现聊天回复导致的地图线程长耗时（BACKLOG #27），再闭合 HoS 假吃喝门禁 #26、UP 入口寻路 #25；AK 暮光区团灭仍在。版本、逐场结果、证据与恢复边界见 [11-05 实施记录](../../investigations/upstream-sync-2026-11/IMPLEMENTATION-2026-11-05.md)。本轮已按用户实施授权完成 -j4 增量构建，未同步上游、提交或推送。
- 工具补齐：按用户要求通过 Homebrew 安装 clang-format 23.1.3，命令路径 /opt/homebrew/bin/clang-format；已验证版本及读取模块 .clang-format 的标准输入格式化。未自动改写源码，尚未补跑全文件格式检查。

### 2026-11-04 只读接手核对（合并前历史）

- 当前没有 worldserver/authserver 或批跑进程；8 个 characters 库的未闭合 run 均为 0，最后测试日期为 2026-10-14。
- playerbots 在干净的 `exp/ak-route-stall` / `2f8bd434`，比本地 `main` 多 14 个提交，尚未合回主干。core `main` / `01848206a` 干净；raidtest `dev` / `b87aabe` 另有未跟踪的 AK `-cc` 场景。
- 恢复基线应以 `var/bin/ws-head2f8b` 为准（与已测 `ws-fix7` SHA-256 完全相同：`db89e6d4…`），不能沿用下方旧 `ws-pbdiag` 状态。该命名版本生成后数据库没有新 run。
- 数据库末批是 10-14 17:15–17:16 起跑、现已撤回的 fix10：1 kill / 1 wipe / 6 aborted（5 场卡在 along 697、1 场在 805），不得算作当前源码的成绩。
- 下一步候选：先核对当前基线与路线，再用检查点复现 along 963 的平台边缘掉落；优先验证强制沿坡道节点通行的路线修正。编译仍须另获授权。
- 详细暂停点、逐 realm run id 与已验证/已否决方案见 [AK 交接文档顶部](../bosses/heroic-ak-run/HANDOVER-2026-10-13.md)。本次只更新交接记录，没有启动服务、测试或修改行为。

> ### ⚠️ 2026-10-13 安卡赫特交接（新会话如果接 AK，先读这一条）
>
> 接手安卡赫特整本通关请**直接读** [`testing/bosses/heroic-ak-run/HANDOVER-2026-10-13.md`](../bosses/heroic-ak-run/HANDOVER-2026-10-13.md)。
> 它优先于 `BOSS-LEDGER.md` 的 AK 行和 `bosses/heroic-ak-run/README.md` —— 后两者里有多处
> **2026-10-13 被证伪**的数字（采样时刻用错、口径混用、跨 realm 聚合 key 缺 realm）。
>
> 这份交接已追加至 **10-14 下午**，应先读顶部 11-05 实施指引，再按需读历史末尾两节。最初的「全在 ws-pbdiag / 只有分析脚本」已过期。
> 「Apostle 加血是瓶颈」「Fatal Sting 是主要死因」亦已在正文撤回；后续已确认控制施法者主动接近引怪、拉怪与控制目标冲突等缺陷，并提交修复。

先读：

1. [`testing/LESSONS.md`](../LESSONS.md)
2. [`testing/BOSS-LEDGER.md`](../BOSS-LEDGER.md)
3. [`testing/bosses/heroic-hos/README.md`](../bosses/heroic-hos/README.md)
4. [`testing/bosses/heroic-hos-tribunal/README.md`](../bosses/heroic-hos-tribunal/README.md)
5. [`testing/HANDOVER-2026-09-21-HOS-TRIBUNAL.md`](../HANDOVER-2026-09-21-HOS-TRIBUNAL.md)
6. Sjonnir 的正常规则框架 blocker：[`testing/bosses/heroic-hos-sjonnir/README.md`](../bosses/heroic-hos-sjonnir/README.md)

### 最新状态（2026-09-28，优先于下方所有条目）

- **构建树更正（2026-10-08 实测）**：增量构建用**主树**的 `azerothcore-wotlk/var/build/obj`（`CMAKE_BUILD_TYPE=Release`，
  `CMAKE_HOME_DIRECTORY` 就是主树）。编出来的二进制**就是部署路径** `var/build/obj/src/server/apps/worldserver`，所以
  改完 core/module 只需 `cmake --build var/build/obj --target worldserver -j4` 再 `scripts/restart_world.sh <名字>`，不用复制。
  `github/wow335-build/obj`（RelWithDebInfo、home dir 是 `wow335-build/core-src`）是 **9/29 的旧树**，在里面编译会报
  `fatal error: 'BotAreaTriggerIndex.h' file not found`（它的 cache 早于 playerbots 新增的源码目录）。
  下面 2026-09-27「构建环境已迁出 tmp」那条里的构建树路径已不适用，那棵树现在只作 core worktree 源码用。
- **整本通关（2026-10-01）**：三个英雄 5 人本全 bot 整本通关——乌特加德城堡（回归 2/2，[记录](../bosses/heroic-uk-run/README.md)）、
  魔枢（2026-10-02 按真人打法稳定：6 次整本击杀，v14 后 4/5，[记录](../bosses/heroic-nexus-run/README.md)）、**艾卓-尼鲁布**（[记录](../bosses/heroic-an-run/README.md)）。
  已合并 playerbots `main` `9efe171b`、raidtest `dev` `7a415ea`（10-02；新路线条目 `from=` 拉怪点、`cc=0`；共享层：停在拉怪距离内、等吃喝、战斗中不拾取、视线外队员被缠住时过去、紧凑怪组不闷棍、重力模拟认正下方导航网格、boss 暂不可攻击不算清、跳坑卡半空的队员拉回落线）。
  **岩石大厅整本（2026-10-08，本机，未合并 `backlog/vh`）**：入口到 Sjonnir 通关 7 次（最近 11 次 5 通）；Brann 四次对话用 `gossip` 条目，Krystallus 散开与禁召唤已修，Tribunal 仍压线，[记录](../bosses/heroic-hos-run/README.md)。
  **紫罗兰监狱整本（2026-10-07，本机，未合并）**：1/14 通关（2318），新路线条目 `gossip`/`repeat=1`；卡在 Xevozz 与第 12 波后守门波次，待用户定装等/打法，[记录](../bosses/heroic-vh-run/README.md)。萨隆矿坑第二波伏击同样待定（新三本后续统一打）。
  **灵魂洪炉整本通关（2026-10-06，3 次击杀，共享层已合并 playerbots `main` `f62b84ab`、raidtest `dev` `b538d45`）**：2212/2240/2242 打通，[记录](../bosses/heroic-fos-run/README.md)。共享层：停步点只按能打的怪算、离开深渊、被拒时直接走向目标；拉怪点拉看得见的那只；近目标直接走。待办：魔枢 Kolurg、DTK 第一大厅打嗝者巡逻、灵魂洪炉 Devourer 中途停手（2241）。下一个副本：萨隆矿坑整本（本机）。
  **古达克整本通关（2026-10-05，已合并 core `main` `77f88f2b9`、playerbots `main` `1b35afca`、raidtest `dev` `4437ae7`）**：从入口到迦尔达拉 6 次击杀、全部 0 死亡（33–37 分钟），[记录](../bosses/heroic-gd-run/README.md)。共享层：无碰撞地板处重力以导航网格为准、不可攻击 boss 打其召唤物开战、新路线条目 `cross`；核心：寻路点不低于网格 4 码、艾克召唤崩溃。注意本地 12:00 英雄副本每日重置会把整队传出副本。魔枢待办：Kolurg、Anomalus 前裂隙（2196 裂隙在高处没被打掉）、Telestra 后 783 组与 807 巡逻同上（2191）。下一个副本：灵魂洪炉整本（本机）。
  **安卡赫特整本通关（2026-10-05 第二次合并 playerbots `main` `0004a68f`、raidtest `dev` `91291ac`）**：从入口到沃拉兹 10 次击杀（51–56 分钟），暮光信徒区多组已修；下一个副本古达克（`heroic-gd-run-h5g`，路线草稿 `tools/route-gen/overrides/604-gundrak.txt`），[记录](../bosses/heroic-ak-run/README.md)。共享层：治疗移动中不转身、视线外尸体绕到能看见处复活、寻路失败回到导航网格（含下落 10 码、断开碎片反向寻路）、停步点同层、拉怪点等 2 分钟、`away=` 路线字段、被扣队员重下 stay。回归：艾卓-尼鲁布 2/2、UK 1/1、魔枢 1/2（原有波动）。遗留：魔枢科卢尔格坦克单独拉、全队在拐角等。路线条目：`object`（交互物体）、`summoned`（脚本召唤怪组）、`sent`（遭遇派来，原地/`hold=` 等）、
  `drop … rim=`（跳坑）、`hold=`、`pull=`；共享层：`AiPlayerbot.EmulateGravity`（落地清下落标记、落水面、陷地抬回）、路径掉层时直走、有战斗标记无攻击者照常推进、
  拉回只选同层节点；raidtest：重置后跑 boss AI `Reset`、坦克移动 20 码清零卡住计时。卡点先按真人打法想（站位/卡视线/控制/击杀顺序/节奏）。
  批跑前开 `caffeinate -ims`（Mac 会睡眠）。
- **下一阶段规划（2026-09-29，用户确认）**：纳克萨玛斯收尾（四骑士进行中）后做「整本通关」场景，从 5 人本开始做坦克自动寻路、指挥链与分工、真人跟随 AI 通关。设计见 [08-整本通关与AI带队-设计](../../08-整本通关与AI带队-设计.md)。

- **10 人阵容与木桩（2026-09-28）**：阵容 `raid10-ilvl200-v1`（防骑/血 DK、戒律/神圣骑、刺杀贼/火法/元素萨/毁灭术/平衡德/生存猎），场景 `bench-dummy-raid10`（纳克萨玛斯入口平台），全队木桩约 22.6k；逐职业核对循环，修了血 DK 填充（灵界打击，+15%，`d90081b1`）。见 [DPS-BENCHMARK](../DPS-BENCHMARK.md)。**纳克萨玛斯 10 人（2026-09-28/29）**：击杀 **15/15**——帕奇维克、格罗布鲁斯、诺斯、希尔盖、拉苏维奥斯、塔迪乌斯（`24f94443`）、萨菲隆、迈克斯纳（`1c2bf120`/`ffdd3da3`）、天启四骑士（`6d095444`，专用阵容换恢复德）、哥特克（猎人远程开怪、不分组）5/5，阿努布雷坎、法琳娜、洛欧塞布、克尔苏加德、格拉斯（两坦轮换 `633f2949`）4/5。本轮合入：playerbots 副坦不嘲讽主坦 + 帕奇维克近战等副坦（`254e2e67`）、萨满有 DK 时放石肤（`dad73387`）、坦克开怪不受追敌上限约束（`4a8e3660`）；raidtest 按槽位准备点、`KillOnBossState`、`PullWaitAttackableSeconds`、普通开怪可用 `EngageConfirmBossState`、拿仇恨窗口不计坦克远距跑动。共享层新增 `LiftSunkenDestination`：短移动的目标 z 陷在地面下（取自陷进地面的 boss）时抬回 bot 所在层，修掉迈克斯纳走穿蛛网；raidtest 新增只读 `fall_detect` 诊断。经验：准备点离 boss 要 < 38.5 码或靠开怪豁免（`prep-within-heal-range` 记忆）。
- **输出基准与循环修正**：新场景 `bench-dummy-h5g`（Heroic Training Dummy，83 级），方法和结果见 [DPS-BENCHMARK](../DPS-BENCHMARK.md)。已合入 playerbots `3d93638d`：元素萨熔岩爆裂优先（+12%）、元素掌握修正、刺杀贼饥渴之血/切割/破甲按职业搭配（+1%，加爆发技能后 +7.6%）；全队木桩 DPS 约 9600 → 10180。真实 boss 回归（Loken/Ingvar/Svala 各 2/2，击杀都更快）无退步。新阵容 `heroic5gear-n5talents-v2`（刺杀贼饥渴之血雕纹），目前只给木桩用。
- **机器休眠会毁掉样本**：run1491、run1506 都是跑到一半机器空闲休眠，时长变成 900–1100 秒；现在 worldserver 运行时挂着 `caffeinate -ims -w <pid>`。
- Skadi 旋风斩沿走廊躲（1/5、超时）未合入。

### 最新状态（2026-09-27 第二轮）

- Skadi 躲冰霜吐息合入（`6c69e81e`，吐息伤害降 70–85%，仍 2/5）；`scripts/restart_world.sh` 现在会在 FIFO 缺失时自建（重启机器后踩到）。
- **核心按官方机制对齐**（用户授权）：`11411ee0a` Svala Ritual Strike 落在祭坛（按 TC）、`9c3e797ea` Garfrost 永冻岩石判定对近战也生效。Garfrost 加坦克绕岩石后 **0/5 → 4/5**；Skadi 坦克逐只拉怪合入（2/5，秒杀消失）；Svala 远程打 Channeler、逃亡英勇保留两项无效未合入。详见 BACKLOG 14/15/19/23。
- **构建环境已迁出 tmp（2026-09-27，用户同意）**：核心 worktree `/Users/nowcoder/IdeaProjects/github/wow335-build/core-src`（detached，改核心先在主树提交再 `git -C .../core-src checkout <sha>`；`modules/` 下两个模块软链到主树），构建树 `/Users/nowcoder/IdeaProjects/github/wow335-build/obj`（RelWithDebInfo、static、ccache、`CMAKE_INSTALL_PREFIX` = 主树 `env/dist`，`TOOLS_BUILD=none`），日志在 `.../wow335-build/logs/`。增量：`cmake --build .../obj --target worldserver -j4`；部署仍是复制到主树 `var/build/obj/src/server/apps/worldserver` 再 `scripts/restart_world.sh`。旧的 `/private/tmp/azerothcore-tribunal-retry-*` 已随重启消失。

### 最新状态（2026-09-27 第一轮）

- **BACKLOG 一轮**（分支 `backlog/2026-09-27`，有效项已快进合回主干）：#12 无 master 延后释放灵魂 **已合入**；#20 Eregos 躲 Planar Anomaly **0/5 → 2/5**；#21 大勇士完整遭遇（骑乘+地面）**2/5**；#23 巫妖王逃亡场景已建，**0/5**（3 次到第 4 面墙）；#14 Skadi、#15 Svala 试验无效未合入（分支 `exp/skadi-behind-tank`、`exp/svala-channeler`）；#19 Garfrost 用户选的方案在 AC 脚本下无效。**待确认项见 [BACKLOG「待用户确认」](../BACKLOG.md#待用户确认2026-09-27-这一轮留下)**。
- 框架新键（raidtest `0404fac`）：`EventStarterGossipAction`、`EventStarterGossipWaitSeconds`、`EventStarterRequireVehicle`；脚本事件可用 `KillOnInstanceData` 判完成。
- 新角色 886–890（逃亡场景）补了映像大厅进本任务 24710/24712。

### 最新状态（2026-09-26 晚）

- **按用户指示逐副本推进（ilvl 200 档 `-h5g`）已走完 16 个 WotLK 副本的第一轮**。各 boss 结果以 [ledger](../BOSS-LEDGER.md) 为准；开放项和建议顺序见 [BACKLOG「开放项总览」](../BACKLOG.md#开放项总览2026-09-26-收尾新对话从这里挑)，新对话从那里挑。本轮新增：紫罗兰监狱 7/7（Cyanigosa 6/6）、净化斯坦索姆 5/5、魔环 3/4、冠军的试炼 4/4（大勇士只有地面阶段）、灵魂洪炉 Bronjahm 4/5 / Devourer 3/5、萨隆矿坑 Ick 5/5 / Tyrannus 5/6、映像大厅 Frostsworn General 5/5 / Falric 3/18。
- **核心 fork**：`12c3ed4b7`（HoR 反射体 IMMUNE_TO_PC 修复），已推 `mine/main`。
- **构建**（2026-09-26 旧位置，已失效，见上）：增量构建树 `/private/tmp/azerothcore-tribunal-retry-build`，源码是核心 worktree `/private/tmp/azerothcore-tribunal-retry-src`（**核心源码不与主树共享**，改核心要先在主树提交再 `checkout <sha>`）；两个模块软链到主树 `azerothcore-wotlk/modules/`。`libscripts.a`/`libmodules.a` 各约 5–6G，磁盘紧时先 `--target modules` 再 `--target worldserver`，失败会留下 `modules/libmodules.a.XXXXXX` 临时文件。编完用 `strings worldserver | grep` 或看 mtime 确认新代码在里面。
- **分支（2026-09-26 已整理）**：三个源码库都直接在主干上工作——core `main`（→ `mine`）、playerbots `main`（→ `mine`，推送走 SSH `git@github.com:pengjinfei/mod-playerbots.git`）、raidtest `dev`（→ `origin`，fork 默认分支）。旧的 `codex/gd-takeover` 已快进合入主干、内容相同。BACKLOG 22（爆发技能对 boss 生效）已于 2026-09-28 合入 `73c33b43`。
- my-mac 的逐 boss AK 线已收尾（2026-10-02）：纳多克斯、沃拉兹 h5g 各 10/10；坦克跳过被动单位与本机 `2215831a` 同一改动；其余（阿曼尼塔蘑菇策略 `mymac/ak-amanitar-mushroom` 未实跑、raidtest `ObserveAuras` 在 `mymac/dev`/`mymac/fullrun`）留给本机整本通关按需取用，见 [heroic-ak](../bosses/heroic-ak/README.md)。**my-mac 现认领英雄达克萨隆要塞（map 600）整本通关**，分支 `mymac/fullrun`，本机勿重复。

### 最新状态（2026-09-24，优先于下方历史事实）

- **第二台开发机 my-mac（2026-09-25）**：`ssh my-mac`，根目录 `/Users/pengjinfei/IdeaProjects/github/wow335`，三个源码库在 `mymac/dev`（基于 core `69f271af6` / playerbots `aabfd58f` / raidtest `61f345d`）。**my-mac 的 run id 从 100000 起**（attempts 3000000000、events 1e12 起），与本机样本天然区分。环境回归 `heroic-gd-sladran-disc-h5g` run100000–100004 **5/5 击杀 0 死**（48.6–63.6 秒，本机 run932–936 为 53.0–66.7 秒）。搭建细节见 [环境手册 §10](../../02-环境搭建手册-macOS.md)。
- **乌特加德之巅（2026-09-26）**：Svala 5/5、Gortok 5/5、Ymiron 4/5（playerbots `bef4c908` Bane 停手），Skadi 跳过待确认（BACKLOG 14 鱼叉）。raidtest 新增实例数据夹具/确认、gameobject 与 areatrigger 开战。用户要求连续推进：下一个灵魂洪炉 → 萨隆矿坑（勘测已完成，场景已建）。
- **闪电大厅（2026-09-26）**：ilvl 200 档四个 boss 均 5/5（Bjarngrim 需核心修复 `4048589b3`：副官每 tick 重召死循环），副本完成；框架修正 raidtest `73cc994`（下线前复活、开场核对存活/在图）。环境致死无事件记为 BACKLOG 13。
- **2026-09-25 晚**：因格瓦尔、斯拉德兰按 ilvl 200 档口径结项（用户确认）；Tribunal ilvl 200 档合计 10/22，暂按能力边缘记账；前置阵亡改为等队友复活（BACKLOG 12，未触发）。下一副本：英雄闪电大厅（Halls of Lightning），ilvl 200 档。
- **阿努巴拉克潜地复位（2026-09-25）**：触发路径为 `Creature::SelectVictim` 无目标 evade，玩家↔boss 战斗引用断开原因未找到；带仇恨采样后 20 场未复现，按用户指示转下一个 boss（Tribunal ilvl 200 档）。ilvl 200 档累计 53/61。复位口径已修（raidtest `0abf76b`，BACKLOG 11）。
- **克里克希尔前置阶段（2026-09-25）**：根因是两组守望者同时打队伍（框架在 boss 自派下一组时抢拉）；raidtest `4790175` 的 `PrerequisiteRepullDelaySeconds=20` 后 h5g 10/12 kill（原 15/30），另加只读 `creature_engage`/`creature_evade` 事件。剩余 boss 自身 evade 待复现。MySQL 已 `skip-log-bin` 关闭 binlog；`raidtest_events` 只保留 run≥900。
- **上游同步（2026-09-25，用户指示）**：core `main` 合并 origin/Playerbot 231 个提交（`69f271af6`），playerbots 合并 origin/master（`aabfd58f`；AN/GD/Nex 策略头冲突保留本地 TrashCcPullStrategy 与 GD 闷棍禁用，采用上游改名 `wotlk-an`/`wotlk-gd`/`wotlk-nex`），raidtest `61f345d` 跟随改名（`RuntimeStrategyName` 恒等）并补 `PlayerbotsDatabase.h`。启动应用 62 条 SQL 更新。备份：旧 binary `/tmp/wow335-worldserver-before-upstream-merge`，四库 dump `/tmp/wow335-db-backup-before-upstream-merge/`。ilvl 200 回归 **15/15 击杀**：哈多诺克斯完整 5/5（run927–931，1 死）、斯拉德兰 5/5（run932–936，0 死）、因格瓦尔 5/5（run937–941，2 死）。上游同步是基线变化，此后新样本单独分 cohort。

- **装备才是 Tribunal 的主杠杆。** normal5-v1（ilvl≈183）下 Holy Shield uptime、r35 远程补视线两个单变量均 0/5（已关闭）；换用 `heroic5gear-n5talents-v1`（ilvl 200，天赋/雕纹/补给与 normal5 相同，刺杀贼换两把 ilvl 200 匕首）后，场景 `heroic-hos-tribunal-event-h5g` 两轮 **2/5 + 3/5 = 5/10 DONE**（第一轮含跟随修正回归 run802）。独立记账，不与 normal5 合算。
- 已提交：playerbots `7e77a827`（r35 远程补视线 + 远程空转 probe，注销未 dispatch 的 r34）；raidtest `c40a0d6`（EventFollowStarter 只在 starter 走动或 bot 掉队 >20 码时跟随，战斗中不再钉住 bot）、`41e385d`（脚本事件有人阵亡且残存者脱战 45 秒判 wipe，避免 900 秒 timeout）、`f2c8a50`（新阵容与场景 .conf.dist）。
- 运行中 binary 由隔离树 `/tmp/azerothcore-tribunal-retry-src`（模块软链到 `/tmp/mod-playerbots-tribunal-hs`、`/tmp/mod-raidtest-tribunal-r32`）构建；`41e385d` 已编译（SHA `d3fbfef4…`），其停滞判定尚未在实战中触发验证。
- **ilvl 200 档复跑（2026-09-24）**：斯拉德兰 5/5、因格瓦尔 5/5、阿努巴拉克 4/5、克里克希尔 4/4（3 次前置 spawn 消失中止）、泰蕾斯特拉 5/5、奥莫洛克 5/5、莫拉比 5/5；normal5 下卡住的 boss 在 ilvl 200 档基本全部稳定击杀。场景均为 `*-h5g`，独立记账。
- **Sjonnir 隔离 boss 战 5/5**（场景 `heroic-hos-sjonnir-iso-n5`，normal5，run814–818）；正常规则续链仍框架阻断。岩石大厅四个 boss 均已有结论：Krystallus 5/5、Maiden 隔离 5/5、Tribunal normal5 不稳定 / ilvl 200 档 5/10、Sjonnir 隔离 5/5。
- 下一步候选：h5g 档继续积累样本；在 ilvl 200 档复跑其他英雄本 boss 基线。详见 Tribunal README 末尾各节。

### 当前事实（2026-09-23 暂停前，历史）

- 基线为 r32：Heroic / normal5-v1 / 5 人 / `BotCheats=""` / `GearProfile=none` / 无 fixture / `PrerequisiteTimeoutSeconds=300`。
- Tribunal r32 lifecycle 为 **1/5 DONE**：run745 是 491.468 秒零玩家死亡的真实 Brann DONE；run746、run748、run750、run751 是完成前置和两次真实 gossip 后的有效动态 wipe。该基线未通过；按用户指示先暂缓 Tribunal，转审 Sjonnir，Tribunal 与 HoS 仍未完成。
- r34 LOS-reacquire 只是一项**未验收候选**。run759 的零死 kill 是预声明不计分 smoke，且没有 dispatch 归因；run760（470.622s 动态 wipe）全场 dispatch telemetry=0，严格 finder/action 未触发。不得把 r34 用于 lifecycle sample，也不得从 run759/run760 推效果或外推到 Sjonnir。
- 已恢复 r32，worldserver 应为 ready/IDLE。开始任何命令前重新核对进程、FIFO、`raidtest status` 和 DB `finished_at`。
- Sjonnir 已**跳过（框架阻断）**、没有策略或战斗样本：同实例 Tribunal 前置后，raidtest 不能代移，playerbots 亦无自主 post-event 路线。不能用 fixture/强制移动绕过。无后续 boss 可选，按 ledger 回归未完成的 Tribunal；保持 r32。
- `raidtest_events` 于 2026-09-23 做过历史保留清理：已删除已终态 run723–744 的 2,212,322 条事件，保留了全部 run/attempt 摘要及当前 Tribunal 范围 run745–772 的 2,460,177 条事件。旧 run 的结论仍以仓库证据文档为准，不能假定其原始事件行还在本机数据库。
- clean retry `worldserver -j4` 已在清理后成功构建；配置根为项目 `env/dist`，binary SHA-256=`4aeff160792dca9860e4017d822b0d6c9d2e9760acbcb348938ed711edda629f`，含 Dark Matter 和 survivor-retry markers。其来源为 core `c747f55ca`、playerbots `2dba88eb`的仅7个HoS Dark Matter文件、raidtest `4751ef8`；受控替换后 worldserver ready、Tribunal scenario加载、FIFO IDLE。排除 lifecycle 的run773终态为451.525秒/5 deaths wipe，8条Dark Matter action（7 true/1 false）且28237→roster非零4,628，故retry-clean action+hit gate通过；它永不入任何cohort。已预声明Dark Matter+survivor-retry R1 effect cohort（0/5）；首场run774/attempt1788427997已进入observing（真实gossip0/1=172.584/196.788秒）；R1首场run774/attempt1788427997已终态并合格：459.407秒、boss_hp_min=100%、5 deaths wipe；8条Dark Matter action（7 true/1 false）及28237→roster伤害9,510，故R1为**0/1 DONE**。单场不推断效果；同边界的R1第二候选run775已启动（5人preflight、`prerequisites_start`），165秒后仍为`prerequisites`（167.362秒；一次4/5 pull后的共同接近重试）；其后前置恢复完成，真实gossip0/1=188.567/212.773秒；324.949秒为`observing`，动态资格已达；run775已终态并合格：495.494秒、boss_hp_min=100%、5 deaths wipe；10条action（7 true/3 false），28237 roster damage=0，故R1为**0/2 DONE**。两场均wipe不推断效果；同边界R1第三候选run776已启动（5人preflight、`prerequisites_start`），170.161秒仍为`prerequisites`（一次4/5 pull后的party approach）；其后前置恢复完成，真实gossip0/1=186.305/210.511秒；328.526秒为`observing`，动态资格已达；run776已终态并合格：519.256秒、boss_hp_min=100%、5 deaths wipe；10条action（7 true/3 false），28237 roster damage=0，故R1为**0/3 DONE**。三场均wipe不推断效果；只读核对52–56的instance-time仍各2行、未清理后，R1第四候选run777已启动（5人preflight、`prerequisites_start`），168.228秒仍为`prerequisites`（全员对preclear目标正常近距/LOS=true）；其后真实gossip0/1=170.375/194.575秒；run777已终态并合格：417.620秒、boss_hp_min=76%、5 deaths wipe；13条action（11 true/2 false）及28237 roster damage=558，故R1为**0/4 DONE**。这不是效果结论；最后一场预声明候选run778已启动（5人preflight、`prerequisites_start`），174.904秒仍为`prerequisites`；其后真实gossip0/1=190.590/214.794秒；run778终态合格：475.249秒、boss_hp_min=100%、5 deaths wipe；4条action（3 true/1 false）、28237 roster damage=0。R1候选预算已用完，永久关闭为**0/5 DONE**（run774–778全为动态5-death wipe；仅run777 hp_min=76%）；效果未验收，不得重跑R1。只读R1审计显示27983每场均为最大可归因伤害（196,184–249,320），但run749已否定简单TankTarget强制优先级且有reach-leash安全拒绝；不得重开该变量。已为既有28265 Gaze flee action仅加实际MoveAway INFO telemetry；clean retry `worldserver -j4`通过，构成新telemetry-only binary边界。Gaze telemetry binary SHA-256=`287a76ef…ebded5`已在备份R1 binary后受控替换；PID29466 ready、playerbots config与FIFO IDLE gate均通过。现预声明唯一排除所有cohort的Gaze execution smoke，门槛为至少一条`tribunal-searing-gaze` INFO；28265伤害仅观测。该唯一排除smoke run779/attempt`1788428002`已完成前置、recovery及真实gossip0，并于215.130秒进入observing；排除smoke run779已终态：483.925秒/5-death wipe；Gaze action=16（13 true/3 false）；28265有10条damage event（830的8条非零合计11,058；827两条value=0）。静态/事件审计显示spawn后约0.5秒首tick，且830第三次spawn后2秒仍距0；当前action日志不能精确关联tick。已实施仅增加同单调时间源/GUID/movement-state的timing-observation binary（playerbots action与raidtest spawn/tick）；两tree diff-check及隔离`worldserver -j4`通过；timing binary SHA=`dae4aafb…f0536`已备份旧binary后受控替换，PID59960 ready/playerbots/FIFO IDLE。timing-smoke启动run780遭`enter_reason=8`，终态0ms teleport-stage abort，未进前置/动态且不消费smoke gate；52–56各4条instance-time。静态确认live limit=5，core拒绝路径与enter_reason=8一致；4行最早自然release为14:00:59。未清理；自然过期后FIFO IDLE并成功进入run781（5人/map599/`prerequisites_start`），确认入口恢复。run781/attempt`1788428004`已终态（468.984秒/5-death wipe），timing关联gate已闭合但没有效果证据。按用户指示暂停 Tribunal 的 Gaze/诊断链，不再启动run；接手读 `testing/HANDOVER-2026-09-23-HOS-TRIBUNAL-PAUSE.md`。

## 不可变规则

- 项目验证的是 `mod-playerbots` 在正常游戏规则下的策略；`mod-raidtest` 只能编排和观察，不能代选技能、走位、目标、仇恨、`DoAction` 或 boss 状态。
- 不自动同步上游；不靠装备、cheat、难度或 fixture 改动获得击杀。基线变化必须单独记录并重新分 cohort。
- 编译前须取得用户授权；获授权后只做目标增量构建，默认 `MTHREADS=4`。
- 结果只在 run 终态后统计：`raidtest_runs.finished_at IS NOT NULL`。运行中的 `aborted/0/NULL` 是占位。
- 每轮将结论写到 encounter README、摘要写到 ledger、当前动作写到本文件或 handover；临时日志不能是唯一证据。

## 工作树与已知提交

逐库重新确认 status、branch、HEAD；子仓库也遵守各自 `AGENTS.md`。

| 仓库 | 2026-11-05 核实的 HEAD（工作树仍须另查） |
|---|---|
| 管理库 | `codex/post-merge-stalls-1105`（分支基点 `ff29676`；本轮证据另行提交，已有混合改动保留） |
| azerothcore-wotlk | `162f697b6`（`main`，tracked clean） |
| mod-playerbots | `1051c16d`（`codex/post-merge-stalls-1105`，HoS 石化前可达点评分，整本 3/5，tracked clean） |
| mod-raidtest | `cfc87ac`（`codex/hos-knockback-floor-1105`，只读collision探针，tracked clean；既有未跟踪 AK -cc 场景） |
