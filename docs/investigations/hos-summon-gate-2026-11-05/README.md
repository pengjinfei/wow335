# HoS火元素召唤门禁漏过（2026-11-05）

## 本轮结论（已闭合）

playerbots **8c8d5e27**已修复本轮复现的火元素门禁漏过：施法者尚未获得boss威胁时，原find target为空，但已选中的活Krystallus仍应禁止七种既有召唤。D0直接观察原倍率1且召唤OK；F1五场共26次同类识别缺口全部倍率0，**boss交战后2894施法0、火元素61547碎裂0**。前置小怪仍允许召唤（三场各一次），没有全副本禁召唤。

固定F1正常规则单boss **5/5 kill**，仅realm3零死亡；治疗仍三场死于队友叠加碎裂。门禁机制已验收，**安全散开仍未验收**；不与旧S1或整本混算，不以小样本声称胜率提升/整本稳定。下一项继续实际运动窗口/落点下的安全间距。全部自然闭合并停服/helper、八库未闭合0，未推送。

## 起点、范围与D0协议（启动前固定）

管理库4932c39、core main162f697b6、playerbots codex/post-merge-stalls-1105/e72ee064、raidtest codex/hos-knockback-floor-1105/cfc87ac；三个源码库起点tracked clean，管理库既有混合改动保留。沿用户继续优化授权，必要增量worldserver -j4，不同步上游、不推送、不改装备/cheat/难度/怪物/属性，不由raidtest代打。

证据起点是上轮S1 realm3/run2491/attempt1788429714：94.541秒boss已受玩家攻击，98.221秒萨满施放2894，118.457秒火元素entry15438额外碎裂15,400，治疗同次28,567；不是战前残留。两种职业动作注册都构造成fire elemental totem名称，不能直接归为别名漏禁。

当前KrystallusMultiplier先读find target（只查本人ThreatenedByMe），无boss则返回1；引擎确实在动作执行前乘该值。只在既有七种召唤动作被考虑时增加执行日志：实际动作名、boss识别、当前目标entry、本人威胁表数量、战斗/引擎和原返回值；不改变门禁结果。34个实际旧/观测函数体断言确认等价，构建/linter/改动行格式通过。

固定D0 realm7一场既有heroic-hos-krystallus-evidenced-room-h5g：Heroic/heroic5gear-n5talents-v2/cheat0、20个原前置正常战斗、不人工移动/策略。原480秒及前置门禁，等待自然finished_at，不替换失败或追加观测；永久排除效果/整本分母。临时pmon计时后关闭，原配置不变，终态停服/helper。固定版本/配置/源码delta指纹见evidence/d0-inputs.json，run索引见d0-runs.json。

只修现场证实的准入冲突；不修改散开、地形安全或全局选敌。修改覆盖范围预期为HoS multiplier及需要的现有NPC常量，调用方/注册/职业动作/fixture/配置/导出均应保持一致。确认后先做真实函数体边界检查，固定五个候选单boss回归，不与历史S1或整本混算。原始伤害按逐realm roster GUID映射，moved=true不当作实际到达。

## D0自然闭合与直接机制证据

realm7/run2480/attempt1788429703于18:43:54自然wipe，duration254869/deaths5；只作执行观测永久排除效果/整本分母。18:44:06全部服务/helper停、八库未闭合0、源码/binary/配置指纹不变。观测源码391ef267与构建快照逐blob匹配。

萨满在app_ms112171/113472/114121三次考虑fire elemental totem时，boss_found=false、target_entry=27977、own_threatened=0、combat=false、engine=0、multiplier=1；最后一次紧接PREREQ→OK。说明本人尚未进入boss威胁表且角色战斗标记未置位，但战斗引擎已选中Krystallus，自身目标召唤能优先执行。普通小怪上倍率1为预期，法师本人已在boss威胁表时镜像倍率0正常。应用时钟与事件rel_ms不直接等同，实际施法/元素伤害另由终态events复核。

## F1候选与固定回归（启动前协议）

只改既有KrystallusMultiplier七种召唤动作的识别：原find target命中仍阻断；未命中时若current target是活Krystallus，也阻断。使用已有手动GUID目标值（ObjectAccessor按bot所在Map解析），不依赖本人战斗标记或本人威胁；不改共享find target、职业动作、动作优先级、移动/散开/地形/配置。NPC常量放入现有HoS IDs。已死目标/其他boss/普通怪不触发新增阻断。39个实际旧/新函数体断言覆盖这些边界。

固定F1 realm1–5每realm一场原heroic-hos-krystallus-evidenced-room-h5g，总5个正常规则单boss；Heroic/h5gear-n5talents-v2/cheat0、原20前置正常战斗、不改场景/装备/难度/人工策略/位置。原480秒与前置门禁，等待自然finished_at，失败保留、不替换。临时pmon同口径启停，源码/binary/配置冻结；收尾核对八库/进程/指纹/开场快照。重点验证无本人威胁且目标boss的倍率从1到0、实际2894施法和15438碎裂来源，以及其他减员。此为单boss回归，不与D0/旧S1/整本混算，不用小样本推断胜率收益。

## F1固定清单与自然终态

| realm / run / attempt | 终态 | 时长秒 | deaths字段 | 无本人匹配且选中boss：阻断/考虑 | 2894前置/交战后 | 火元素碎裂 |
|---|---|---:|---:|---:|---:|---:|
| 1 / 2486 / 1788429709 | kill | 214.605 | 3 | 2/2 | 0/0 | 0 |
| 2 / 2478 / 1788429701 | kill | 164.520 | 1 | 3/3 | 1/0 | 0 |
| 3 / 2492 / 1788429715 | kill | 190.023 | 0 | 3/3 | 1/0 | 0 |
| 4 / 2494 / 1788429718 | kill | 241.488 | 4 | 16/16 | 1/0 | 0 |
| 5 / 2456 / 1788429679 | kill | 154.207 | 1 | 2/2 | 0/0 | 0 |

所有finished_at非NULL，最后18:51:06。deaths字段不是原始事件行数：realm4萨满死两次，4人减员对应5条死亡；D0同理5字段对应6条。duration与事件rel_ms起点不同，应用app_ms也不与rel_ms强行对齐。

F1共有667条召唤门禁记录。26条原find target缺失但选中27977的记录全部倍率0，其中realm4也覆盖萨满后来combat=true却无本人匹配的情况；没有用combat做额外必要条件。三个前置2894在realm2/3/4的rel6.904/31.039/6.902秒，首次boss伤害分别91.441/107.697/95.961秒；动作窗口确认目标27966、原倍率1。它们有前置元素伤害记录，故不能写成“无元素存在”；本次均没有entry15438的61547伤害。

D0相同门禁缺口三次均倍率1，萨满rel103.095秒召出元素，同次碎裂给萨满7317、治疗6011；治疗另受队友3531+8039，总17,581后死亡。此场仅执行观测，不与F1构成统计学胜率对照。旧S1额外15,400/治疗总28,567的来源也由保留的动作窗口和原事件互证；不把本轮不同数值混写为同一次命中。

## 剩余减员与验证边界

- realm1萨满/法师先死于碎裂，盗贼随后投石死亡；realm2治疗同次受盗贼5519+萨满10325=15,844致死；realm4治疗同次法师9423+萨满8802=18,225致死，法师也死于治疗碎裂，后续盗贼/萨满继续减员；realm5治疗同次盗贼2807+萨满10606+法师6963=20,376致死。不同命中间可能有吸收/治疗/当前血量差异，不按总和与满血简单比较来推断必死或反事实存活。
- **召唤门禁修复未使队友伤害安全**。当前目标尚未指向Krystallus、此前已召出的宠物，以及没有当前目标又无本人识别的分支，不是新增识别覆盖；本轮不清除已有召唤物、不改正常NPC技能。后续安全散开验收须继续看实际移动与当次伤害，不能由5/5击杀宣布根治。
- 五场map599成员记录最低z依次204.83/204.34/205.09/205.06/206.04，未记录旧z≈0形态，不等同于历史整条落层链已重演；散开HoSActions.cpp本轮完全未改。
- 30份开场快照valid、effective_cheats=0，规范装备/天赋/雕文等指纹均匹配原S1/更早基线。八套32个原campaign配置指纹不变，F1另冻结五套单boss场景与roster。无难度、装备、cheat或前置改动。

## 检查、指纹与收尾

39个实际旧/新multiplier函数体断言、两版worldserver -j4、CPP linter/改动行格式/whitespace通过。整文件格式仍有既有诊断，源文件正文均匹配未改语句；SQL未改，未运行会fetch上游的core SQL检查入口。作用域/调用链/性能与未覆盖分支详见[evidence/source-review.md](evidence/source-review.md)。

pmon微秒口径：D0 Krystallus倍率5949次/9015微秒，均值1.515；F1合计25202次/27965微秒，加权均值1.110、单场均值0.956–1.469、最大2165微秒，含INFO日志。短场景/负载/动作组合不同，仅记录观察成本，不声称性能提升。

18:51:15控制器停全部worldserver/helper、关闭临时pmon，final-verification.json再次只读复核八库未闭合0、八端口及worldserver/本轮helper均无残留；源码/blob、冻结binary和配置指纹不变，MySQL保留。playerbots两个本地提交391ef267/8c8d5e27，core162f697b6、raidtest cfc87ac无源码改动；管理库原混合改动保留，未推送。

证据入口：d0/f1-runs.json、*-terminal.tsv、*-gate.txt、*-events.tsv、pmon JSON、action-window、rosters/roster-audit.json、输入/闭合/最终指纹。运行`python3 evidence/analyze_gate.py`可重建analysis.json；复用上一轮已提交的事件/角色分析函数，按各realm开场GUID映射，不硬编码旧队伍ID。

下一项：继续实际安全间距及可移动时间窗口，优先保留本轮三次治疗死亡的落点/动作/技能控制证据；随后固定最终版整本回归。F1单boss5/5不补入旧S1单boss4/5或旧N1整本3/5。
