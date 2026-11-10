# Boss 验证台账（当前索引）

**2026-11-10 HoS Tribunal 离场门禁检查点**。realm1/run2498 实测离场门禁 12 条受节流的暂停日志。原团灭对应波次五人存活，后续法师在距坦克 16.86 码时被护卫击杀，两项嘲讽仍冷却。539.623 秒自然团灭，完成后离场未覆盖，八库已收尾。固定五场仍为 4/5。[检查点证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#布莱恩检查点-realm1run24982026-11-10)。

**2026-11-10 HoS Tribunal 首次减员复盘**。realm1/run2497 坦克与牧师在路线推进、躲凝视期间分开。三只护卫转打牧师，正义防御在 41.73 码报超距。牧师满血进入受击窗口，首笔伤害后约 2.9 秒阵亡，坦克当时仍满血。下一项对照 realm4 在路线 2121 码的自然恢复，核对躲凝视和下一波刷怪时的坦克与治疗间距。[Tribunal 复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#realm1run2497-tribunal-首次减员复盘2026-11-10)。

**2026-11-10 HoS 首轮近距探针原入口实测**。realm1/run2497 五次近距 Boss 查找失败，距队友 1.93–3.98 码，散开均未入队。查找恢复后赶上首轮，权重 56 击退前六次入队、两次派发 5 码，1.25 码为零。牧师首轮有效碎裂伤害为 0。本场在 Tribunal 自然团灭，1,999.538 秒，八库已收尾，固定整本仍为 4/5。[原入口证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#同-tick-原入口实测-realm1run24972026-11-10)。

**2026-11-10 HoS 首轮散开已对齐**。run2495 萨满击退前空目标、距法师 5.02 码，散开以 11 入队。run2496 击退时仍为空目标，最近队友 30.51 码。选中 Boss 后自身威胁列表仍为空，首轮碎裂后才第一次入队。保留当前触发条件。[首轮对齐](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#realm1-两场首轮对齐2026-11-10)。

**2026-11-10 HoS 准备短步候选原入口诊断已收尾**。realm1/run2496 使用冻结候选版从原入口自然通关，2,321.757 秒，前置死亡 1 人。牧师首轮碎裂承伤 8,673 并存活。萨满权重 56 共入队 67 次，均在首轮碎裂后，9 次成功派发均为 5 码。1.25 码派发与到位均为 0。八库已收尾，固定五场仍为 4/5。[原入口证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#原入口诊断-realm1run24962026-11-10)。

**2026-11-10 HoS 准备短步候选检查点已收尾**。realm7/run2502 候选版 182.506 秒零死亡击杀。牧师首轮碎裂承伤 8,356 并存活。权重 56 与 1.25 码派发均为 0，准备短步仍待原入口实测。八库已收尾。[检查点记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#候选检查点-run25022026-11-10)。

**2026-11-10 HoS 召回修复版整本回归**。固定五场原入口 **4/5 通关**。唯一团灭在 Krystallus，四场到达 Tribunal 均通过。普通图腾实测 123 次施放并清空火槽。两次 E1 提前嘲讽实际命中，护卫首击在光环期间打坦克。八库已收尾。[逐场记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回修复后五场原入口回归2026-11-10)。

**2026-11-09 HoS 交接**。最新 H2 整本 **3/5**，瓶颈为 Krystallus。普通图腾召回自身目标及实际清槽已现场验证，活跃火元素保护在同版仍生效。测试已收尾，源码基点、工作树补丁、冻结版本及下一步见 [交接文档](HANDOVER-2026-11-09-HOS.md)。

**2026-11-09 HoS 普通图腾召回自身目标已验证**。run2499 两次脱战召回均读取 `self target`（萨满 1155），实际施放 36936，随后火槽 GUID 均归零。同版 run2498 的三次活跃 2894 仍被触发器保护。两场检查点独立于整本统计。[实测记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回自身目标实测2026-11-09)。

**2026-11-09 HoS 普通图腾召回空目标已实测**。realm7/run2497 原检查点 159.291 秒零死亡击杀。恢复期 10 次天怒图腾召回均入队，实际 `current target` GUID 为 0，`isUseful()` 全部因 `no_target` 返回 false。36936 无施法事件。下一项验证自身目标与实际清槽。[实测记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#普通图腾脱战召回空目标实测2026-11-09)。

**2026-11-09 HoS Tribunal 治疗断档 H1 待实测**。E1 牧师战斗中落在非战斗策略，靠近治疗直到战斗策略恢复后才执行。坦克最后一次有效治疗后 14.408 秒阵亡。H1 复用原靠近治疗动作补非战斗策略触发，静态检查通过，待授权编译。[复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#tribunal-治疗断档复盘2026-11-09)。

**2026-11-09 HoS 活跃火元素保护已实测**。realm7/run2496 189.665 秒零死亡击杀。恢复期活跃 2894 火图腾 15.41 码，两次明确因保护拒绝召回。召回动作零入队，空目标分支未直接采到。[实测记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回保护实测2026-11-09)。

**HoS 图腾召回动作目标已回放**。四次召回均在清除当前目标后报 `USELESS`，静态对应无目标分支。直接动作日志和活跃火元素保护待编译补采。[召回复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回动作目标回放)。

**2026-11-09 HoS Krystallus 原检查点探针已收尾**。realm7/run2495 零死亡击杀，197.270 秒。前置有一例牧师首接战，四次召回触发通过但动作均 `USELESS`。Boss 阶段无同型小怪重叠，无火元素图腾保护样本。八库已收尾。[探针实测](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#krystallus-原检查点探针实测2026-11-09)。

**2026-11-09 HoS Krystallus 两场首轮复盘**。realm2 小怪先压 11,609，碎裂再打 4,008，控制者普攻致死。realm5 首轮前牧师满血，接战前召出的火元素参与正常碎裂，牧师同次承伤 16,658。下次检查点分采小怪接手与脱战召回门禁。[首轮复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#krystallus-两场团灭首轮复盘2026-11-09)。

**2026-11-09 HoS H2 五场整本已收尾**。原入口 3/5，两场 Krystallus 团灭，Tribunal 3/3。E1 九条提前入选全在技能冷却中，实际提前命中未复现。接战前已有火元素单次对萨满打出 12,660，对治疗额外打出 6,286。八库已收尾。[五场回归](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-五场入口整本回归2026-11-09)。

**2026-11-09 HoS Tribunal H2 检查点与 E1 首击**。realm7/run2494 在 485.353 秒零死亡通关。H1 同类移动重试七次均因目的地重复被拒，原路径继续。E1 提前嘲讽实际命中护卫 253，目标改为坦克，首次普攻在光环结束后命中坦克。八库已收尾，整本仍为 3/5。[实测记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-移动拒绝与提前嘲讽实测2026-11-09)。

**2026-11-09 HoS Tribunal H1 重试与 E1 施法复盘**。两次 H1 重试返回失败后位置继续靠近，实际拒绝分支待采。E1 五次提前选中未施法均已归因，三次冷却、两次昏迷。只读移动诊断已准备，待编译，整本仍为 3/5。[复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h1-重试与-e1-施法门禁复盘2026-11-09)。

**2026-11-09 HoS Tribunal 治疗断档 H1 检查点已验证**。四线程构建通过。realm7/run2493 零死亡通关，462.154 秒。非战斗策略新增触发三次，一次靠近成功，牧师随后对坦克有效治疗 2,671。八库已收尾，整本仍为 3/5。[检查点结果](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h1-检查点结果2026-11-09)。

**2026-11-09 HoS Tribunal 提前接手 E1 检查点未覆盖**。四线程增量构建通过。realm7/run2492 检查点 435.107 秒团灭，511 条护卫候选中提前入选 0。新分支的 31790 和首击转向待验。八库收尾，整本仍为 3/5。[检查点结果](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#e1-检查点结果2026-11-09)。

**2026-11-09 HoS Tribunal 首击漏接 D4**。run2491 检查点 472.541 秒通关，1 人死亡。两只护卫距萨满 6.408 码时严格通过，效果池仅两只，当前目标已接住，备选未入队。198/199ms 后首击萨满共 5,975。唯一死亡另归因顺劈。下一项定向试验近战前接手。八库已收尾，整本仍为 3/5。[实战记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d4-备选未触发时的首击漏接2026-11-09)。

**2026-11-09 HoS Tribunal 首击前探针 D3**。run2490 检查点 472.415 秒零死亡。护卫距法师 17.771 码时 31789 严格通过，现有备选同 tick 接住三只，首次普攻都打坦克。另一次 219 在四候选中未被已施放的正义防御覆盖。下一项寻找没有备选覆盖的可施法首击窗口。八库已收尾，整本仍为 3/5。[实战结果](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d3-实战结果2026-11-09)。

**2026-11-09 HoS Tribunal 可施法漏接窗口 D2**。run2489 检查点零死亡通关，473.636 秒。17 次非坦克普攻中 16 次匹配受击者，9 次采样时尚未贴身，7 次嘲讽仍冷却。未验证到可施法漏接。两次清算之手预判通过但实际超距，备选正义防御同 tick 接手。下一项补首击前近战距离和严格施法判定。八库已收尾，整本仍为 3/5。[证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d2-可施法漏接窗口复核2026-11-09)。

**2026-11-09 HoS Tribunal 正义防御零冷却复核**。D1 三次失控门禁在 `Spell::CheckCast` 前返回，时序吻合 Ground Smash 的 2 秒昏迷。恢复后一次正义防御同时命中 226 和 227。更早的 47 是独立视线失败。保留可行动时的漏接窗口待验。[复核](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#正义防御零冷却拒绝复核2026-11-09)。

**2026-11-06 HoS Tribunal 候选诊断 D1**。run2488 原检查点自然通关零死，502.056 秒，诊断样本单列。三次可对齐的非坦克普攻前，护卫已进候选且为当前目标，清算之手均冷却。30 条未进候选的采样未与这三次重合。下一步取正义防御实际失败返回码。原配置与八库收尾已核验。[诊断数据](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#逐次候选诊断-d1)。

**2026-11-06 HoS Tribunal 护卫 242 漏接复核**。首击两嘲讽按基础计时均冷却，改打法师时距 34.90 码且静态视线断。最终坦克已选中 242，清算之手仍冷却，29ms 后阵亡。451.944 秒打萨满时静态几何和基础冷却均满足，仍缺逐次候选和实时施法判定。17:10:40 静态探针收尾，下一项补候选、距离/LOS 与冷却观测。[证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#242-的候选冷却距离和视线复核)。

**2026-11-06 HoS Tribunal 护卫嘲讽目标核对**。同冻结版 realm7/run2487 自然团灭，473.880 秒，未计整本。32 次嘲讽命中，首个可见普攻 21 次坦克、4 次非坦克、7 次无采样。两只护卫先打坦克，4.265/5.641 秒后转打盗贼。四次护卫击杀三次发生在对应护卫首次嘲讽前。还有一次嘲讽命中记录后 235ms 击杀萨满，光环和目标切换未证实。16:09:19 收尾，下一项排查漏接候选及嘲讽门禁。[证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md)。

**2026-11-06 HoS 石化前可达点评分**。playerbots 1051c16d 按减速与剩余窗口评分，保留有效的部分路径。P1 自然击杀零死亡，固定整本 **3/5 通关**，前置和 Krystallus 各团灭一次，三场 Tribunal 均通过。38 次按途中可达点评分，13 次可比采样均在预测 1 码内。唯一直接碎裂死亡为治疗，同次 9,806，末步预测与实测相差约 0.01 码。安全散开未验收。15:38:21 自然闭合，下一轮 Tribunal 检查点核对护卫接手后目标。[证据与边界](../investigations/hos-shatter-reachable-2026-11-06/README.md)。

**2026-11-06 HoS 法师石化窗口回放**。realm1/run2492 法师最后一步距石化仅 1.107 秒，末点至少 5.23 码，减速后预计只能走 1.83 码，与采样一致。死亡时距萨满 23.35 码，碎裂前最后采样 788 血，最终被 7,563 碎裂击杀。安全散开仍未验收，下一项按石化前可达位置比较候选。[时序和复算](../investigations/hos-shatter-short-step-2026-11-06/README.md#run2492-首轮法师死亡回放)。

**2026-11-06 HoS 首轮碎裂短步**。playerbots a5dd4a4c 在原 5 码候选无改善时尝试 2.5 码，P1 自然击杀零死亡。固定入口整本 **2/5 通关**，另三场在 Tribunal 和 Krystallus 前团灭。三场 Krystallus 均击杀，治疗直接碎裂死亡 0/3，最高同次 13,054，法师一次直接碎裂死亡。短步准备 11 次、击退后 38 次，41/49 在两秒内观测到终点 1 码内。11:52:56 自然全闭合，八库未闭合 0。安全散开未验收，下一项核对实际路径长度和石化前可用时间。[完整证据](../investigations/hos-shatter-short-step-2026-11-06/README.md)。

**2026-11-06 HoS 实际寻路终点评分**。playerbots 5b2d05e 评分 NORMAL 路径末点并派发所选路径。14 项检查、四线程构建和规范检查通过。P1 自然击杀，法师碎裂死亡一次。固定入口整本 **3 通关、2 次 Tribunal 团灭**，五场 Krystallus 击杀。478 次派发初始终点一致，379 次两秒内观测到终点 1 码内。治疗、法师和萨满各一次直接碎裂死亡，治疗最高同次 20,380。10:30:57 自然闭合，八库未闭合 0，测试服务与 helper 停止。下一项核对 realm1 首轮准备、击退和石化间的实际距离。[完整证据](../investigations/hos-shatter-endpoint-2026-11-06/README.md)。

**2026-11-06 HoS边界侧移候选已修、整本未验收**：playerbots bba8a50f，仅在原直线候选全无改善时尝试同范围内侧弧向候选，580函数体检查/-j4/规范通过。P1正常规则单boss0死；最终N1固定入口整本 **1/5（前置1、Krystallus1、Tribunal2 wipe）**，唯一通关零死亡，不替换失败、不混算。四场Krystallus暴露、三场完成，法师直接碎裂死亡0/4，治疗仍1/4、最大同次14,105，安全散开未验收。110条arc接受、85条后续2秒执行观测距请求≤1码，坦克散开接受0。下一项导航实际终点参与间距评分：现场及NORMAL路径探针仍偏离请求约3.4码；首轮准备不足与冰箱边界另列。00:14:59自然全闭合，八库未闭合0、测试服务/helper停、30份快照匹配基线、冻结输入不变，无睡眠中断，未推送。[逐场结果与剩余证据](../investigations/hos-shatter-arc-2026-11-05/README.md)。

**2026-11-05 HoS实际散开最终五场已闭合**：playerbots f5822ae5，提前11/65+角色坦克保持+一致评分，469检查/-j4/规范通过。最终N3入口整本 **3/5（前置/Tribunal各1wipe）**，四场完成Krystallus、治疗碎裂死亡0/4，但最高同次14,809，两场法师仍死于坦克碎裂；安全散开未全面验收，下一项法师实际移动/石化窗口。117条准备移动接受、306条victim为空的坦克保持、坦克散开接受0、新评分准入9。N1为旧阶段独立2/5；N2睡眠整批失效、5条原记录全留且有效验收0；P1/P2检查点不入整本，不混算、不替换失败。23:04:44自然全收尾，八库未闭合0、测试服务/helper停、85份快照匹配基线、冻结输入不变，未推送。[逐场结果、失败与证据](../investigations/hos-spread-window-2026-11-05/README.md)。

**2026-11-05 HoS火元素召唤门禁已修**：playerbots 8c8d5e27，D0证实本人无威胁/combat=false但选中boss时旧门禁放行；新分支识别当前活Krystallus。39个函数体断言/-j4/CPP linter/改动行格式通过。固定F1正常规则单boss **5/5 kill**，26次旧缺口全部阻断、交战后2894与火元素碎裂均0，前置正常召唤3次保留；不与D0/旧S1/整本混算、不推断胜率改善。治疗仍三场死于队友叠加碎裂，安全间距未验收；下一项实际散开/运动窗口。30份快照有效匹配基线，18:51:15自然全闭合、八库未闭合0、服务/helper停，指纹不变，未推送。[逐场证据与覆盖边界](../investigations/hos-summon-gate-2026-11-05/README.md)。

**2026-11-05 HoS碎裂散开两处阻塞已修、安全间距未验收**：playerbots e72ee064，18个函数体断言/-j4/linter/改动行格式通过。S0执行观测独立排除效果分母，固定S1正常规则单boss **4/5（1wipe）**，不与整本混算；圈外全候选范围拒绝与同时同终点未再记录，但五场均碎裂减员、治疗两场死亡。实际13–18码仍可叠加致死，唯一wipe治疗还被火元素额外15,400击中，同次28,567；下一步先处理召唤门禁漏过，再验证安全间距/整本。30份快照有效匹配基线，18:19:42自然全闭合，八库未闭合0、服务/helper停，指纹不变，未推送。[逐场结果与边界](../investigations/hos-shatter-spread-2026-11-05/README.md)。

**2026-11-05 HoS地板外快捷路径判据已修**：playerbots ddca2ff6排除深层地板fallback中误认完整导航的0x11快捷路；raidtest cfc87ac仅只读probe，core未改。13个实际函数体断言、-j4构建/改动行检查通过。固定完整N1 **3/5（2wipe均为Krystallus碎裂起始，含一次恢复冻结）**，C2旧e7f8a2c0独立 **0/1**，自然闭合、不混算、不量化收益；六场map599未记录旧z≈0形态，原整条击退链未现场重演。17:49:17八库未闭合0、全部测试服务/helper停；下一项Shatter实际散开与既有召唤物额外碎裂，#29保留历史场景边界。[结果与证据](../investigations/hos-knockback-floor-2026-11-05/README.md)。

**2026-11-05 HoS持有者准入修复已收尾**：两处门禁/缓存等价检查及-j4构建通过，最终playerbots e7f8a2c0（本地两提交）。H1固定c1be01d8完整五场 **2/5（3wipe）**，旧46c6c853独立C1一场 **0/1**，自然闭合、不混算、不推断胜率收益。原Shaper异常几何未验收；最终版D1设置失败已精确恢复，D2十二分钟未获合格快照、未改策略或移动、15:43:02软停止，均永久排除完整分母。15:45:09八库未闭合0、全部测试服务/helper已停；#28留异常形成/合法视线恢复覆盖，Krystallus/Tribunal另行处理。[固定版本、结果与恢复证据](../investigations/hos-combat-holder-2026-11-05/README.md)。

**H1三场死因补查**：realm1/run2483治疗被同次Shatter18,626瞬杀；realm3/run2489治疗落到z≈0、四名成员死亡后恢复冻结（非五人全死）；realm2/run2475护卫持续压非坦克、末120秒占NPC伤害58.1%。后续优先查技能效果落点、散开实际间距与护卫接手后转目标；直接死因已确认，内部取点/威胁决策根因仍有缺口。[逐场证据与限制](../investigations/hos-combat-holder-2026-11-05/WIPE-ANALYSIS.md)。

**2026-11-05 共享停滞修复已收尾**：playerbots新分支 `codex/post-merge-stalls-1105` / `46c6c853`，五项修复分开本地提交，未推送。聊天工作量、饮食判据和UP近邻步行恢复机制检查通过；原175.6秒未直接复现。独立完整批次：HoS B1控制、B2饮食修正版均 **1/5（各3wipe/1aborted）**；最终UP U1 **2/5（3wipe，无入口卡死中止）**。全部自然终态、不补胜率，未验收稳定；八库未闭合0、测试服务/helper已停。[固定版本、逐场失败与下一步](../investigations/post-merge-stalls-2026-11-05/README.md)。

更新：2026-09-21。这里是跨副本的**当前结果索引**，不是 run 日志。证据、失败时间线和假说只写在链接的 campaign/encounter README；冻结的旧逐 run 台账见 [`archive/BOSS-LEDGER-2026-09-21.md`](archive/BOSS-LEDGER-2026-09-21.md)。状态定义见 [`README.md`](README.md)。

默认基线为 Heroic / normal5-v1 / 5 人 / `BotCheats=""` / `GearProfile=none`；凡范围、fixture、预算或二进制不同，均在行内注明，不能混算。

## 当前工作面

| campaign | encounter | 当前证据 | 状态 | 下一步 |
|---|---|---|---|---|
| [英雄岩石大厅](bosses/heroic-hos/README.md) | [Tribunal of Ages](bosses/heroic-hos-tribunal/README.md) | r32 lifecycle **1/5 DONE**（run745）；run746/748/750/751 为有效动态 wipe。Dark Matter fixed cohort **0/4**、retry R1 **0/5**均已关闭；Gaze smoke只闭合执行/时序观测，未验收效果。Holy Shield uptime（2026-09-23）执行门槛通过但效果 cohort **0/5**，已关闭。r35 远程补视线（含 survivor-retry）中间量达标但 cohort **0/5**，已关闭。**装备档 heroic5gear-n5talents-v1（ilvl 200，天赋/雕纹同 normal5）+ r35 + 框架跟随修正：5/10 DONE**（cohort1 2/5 含框架回归 run802；cohort2 3/5），独立记账。上游同步后 cohort3 0/5、cohort4 5/7，**四 cohort 合计 10/22（45%）**；承伤 52% 来自 Protector，其中过半打非坦克（单坦克拿不住多精英仇恨）。Sjonnir 隔离 boss 战 5/5（正常规则续链仍框架阻断）。 | **ilvl 200 档 5/10；normal5 不稳定** | h5g 档继续积累样本，或推广 ilvl 200 档到其他英雄本。 |

run761 是隔离 Dark Matter observation/execution smoke：bot action 与 28237 非零命中均已验到，但其 wipe 永久排除 lifecycle，未推断效果；cohort run762 是合格的首场动态 wipe；run763 是前置超时诊断，未入 cohort 分母；run764 是合格的第2场动态 wipe；其28237伤害为0，未从n=2推断效果；run765 是第二个前置超时诊断，未入 cohort 分母；run766 为合格第3场动态wipe（5 deaths；action 11=8 true/3 false；28237 damage 6,994），n=3不推断效果；run767为第三个preclear timeout diagnostic（1 death/action=0），未入cohort；已定位死亡bot使共同接近预检提前return的前置框架候选；已build survivor-only retry；diagnostic server启动中，run768 smoke在1 death后五次survivor retry并完成前置（171.392秒），终态因roster casualty aborted；执行通过，仍不入Dark Matter cohort；恢复固定原binary后run769为0ms teleport-stage diagnostic，未入cohort；run770重复0ms teleport-stage diagnostic；已定位为`CANNOT_ENTER_TOO_MANY_INSTANCES`；已清五个测试账号instance times；run771为合格动态wipe（12 action，28237伤害5,038），effect cohort为0/4；run772为preclear casualty diagnostic，固定cohort候选预算耗尽且效果未验收；若继续须从clean modules重建单变量版本化binary后，再以零开始的新cohort；clean retry binary曾因ENOSPC失败；空间恢复后两次继续隔离构建，均于链接 `modules/libmodules.a` 因 `No space left on device` 失败；最近一次从约11 GiB可用空间开始、失败后约5.5 GiB，故11 GiB仍不足。其后用户明确授权删除未使用的26 GiB diagnostic build及14 GiB非live debug build（live server仍来自`var/build/obj`），可用空间约45 GiB；clean retry binary已成功构建、marker/provenance及ready/IDLE启动门已通过；排除样本run773（451.525秒/5 deaths wipe）以8 action（7 true/1 false）及28237→roster非零4,628闭合新binary action+hit gate。已预声明Dark Matter+survivor-retry R1 effect cohort；R1已关闭：run774–778均为合格动态5-death wipe（action=8/10/10/13/4；28237 roster damage=9,510/0/0/558/0）；仅run777 boss_hp_min=76%，故R1为**0/5 DONE**且效果未验收，不混入旧fixed cohort或smoke。Tribunal 的当前增量与诊断边界见 [`HANDOVER-2026-09-21-HOS-TRIBUNAL.md`](HANDOVER-2026-09-21-HOS-TRIBUNAL.md)。

## 5 人 campaign 矩阵

**cohort 边界（2026-09-28）**：所有 `-h5g` 场景改用 `heroic5gear-n5talents-v2` 阵容（刺杀贼大雕纹 破甲 → 饥渴之血），同时 playerbots `410f8ffc` 起元素萨/刺杀贼循环和萨满大地图腾按搭配选择（见 [DPS-BENCHMARK](DPS-BENCHMARK.md)）。此前的 h5g 结果不与之后合算。

| 副本 / campaign README | encounter | 当前结果与范围 | 状态 |
|---|---|---|---|
| [乌特加德城堡](bosses/heroic-uk/MECHANICS-AUDIT.md) | [凯雷塞斯](bosses/heroic-uk-keleseth/README.md) | 完整遭遇战，run322 4 kill、0 wipe、零死亡；冰墓实际被全队转火。 | **完成** |
| 同上 | [斯卡瓦尔德&达隆](bosses/heroic-uk-skarvald-dalronn/README.md) | 完整遭遇战（10 前置 + 双 boss），run323 5/5、零死亡。 | **完成** |
| 同上 | [因格瓦尔](bosses/heroic-uk-ingvar/README.md) | 隔离 boss 战当前构建累计 22/30 kill（73%，CI 56–86%）；不能等同完整副本。 **ilvl 200 档：10/10 kill**（上游同步前 5/5、后 5/5）。 | **完成（ilvl 200 档口径，2026-09-25 用户确认）；normal5 73%** |
| 同上 | [整本通关](bosses/heroic-uk-run/README.md) | **整本通关 8/11**（复活修正后 1811–1813 连续 3 击杀，约 32 分钟；此前 1798 团灭、1806/1810 卡住均已修）：全 bot 队伍由坦克的 `dungeon run` 沿路线自行推进、开怪。 | **进行中（阶段 2）** |
| 英雄魔枢 | [整本通关](bosses/heroic-nexus-run/README.md) | **整本通关**：2026-10-02 按真人打法稳定后 1935、1938、1941、1945–1947 击杀（46–53 分钟），v14 后 4 场 3 击杀；早期 4/6（1831、1832、1834、1855）：同一套领队逻辑换到第二个 5 人本；路线由生成器 + overrides（封印球体、裂隙组、去掉磨损者）。 | **进行中（阶段 2）** |
| 英雄艾卓-尼鲁布 | [整本通关](bosses/heroic-an-run/README.md) | **整本通关 v17 4/4**（run 1885–1888，19–22 分钟）；2026-10-02 修复后 4/5（1961 团灭在阿努巴拉克）：克里克希尔守望者拉回入口斜坡拐角逐组打、哈多诺克斯在上层平台等、从坑底网洞跳进水池（`sent`/`summoned`/`hold`/`drop` 路线条目）。 | **进行中（阶段 2）** |
| 英雄灵魂洪炉 | [整本通关](bosses/heroic-fos-run/README.md) | **整本通关**（2026-10-06）：从入口 3 次击杀（2212、2240 0 死、2242），25–34 分钟；遗留 2241 Devourer 中途停手一次。 | **进行中（阶段 2）** |
| 英雄古达克 | [整本通关](bosses/heroic-gd-run/README.md) | **整本通关**（2026-10-05，已合并）：从入口到迦尔达拉 7 次击杀（含合并前回归 2204）（2164、2173、2175、2178、2182、2183、2204），33–37 分钟，前 6 次 0 死亡；检查点 3/3。 | **进行中（阶段 2）** |
| 英雄安卡赫特 | [整本通关](bosses/heroic-ak-run/README.md) | **整本通关**（2026-10-05 第二次合并 `0004a68f`/`91291ac`）：从入口到沃拉兹 10 次击杀（2091–2134）；暮光信徒区多组已修；遗留塔达拉姆偶发火球波（2130）。 | **进行中（阶段 2）** |
| [魔枢](bosses/heroic-nexus/FIXTURE-SURVEY.md) | [泰蕾斯特拉](bosses/heroic-nexus-telestra/README.md) | 完整链路已有击杀；run409 控制链 3 kill、2 作废。 **ilvl 200 档：5/5 kill、0 死**。 | **当前配置击杀** |
| 同上 | [阿诺姆鲁斯](bosses/heroic-nexus-anomalus/README.md) | 正常规则；300s 档 9/10，420s 档 4/5（不同预算 cohort）。 | **完成** |
| 同上 | [奥莫洛克](bosses/heroic-nexus-ormorok/README.md) | 完整链路 6/8，0 boss-stage wipe；2 场清怪减员。 **ilvl 200 档：5/5 kill、1 死**。 | **当前配置击杀** |
| 同上 | [凯利丝塔萨](bosses/heroic-nexus-keristrasza/README.md) | 隔离形态（三球体 DONE fixture）run422 5/5、零死亡；端到端链式未验。 | **稳定击杀（隔离）** |
| [艾卓-尼鲁布](bosses/heroic-an/README.md) | [阿努巴拉克](bosses/heroic-an-anubarak/README.md) | 完整遭遇战有 kill；历史优化与共享层证据见 README。 **ilvl 200 档：53 kill / 61 启动（87%）**；失败为 7 次潜地期间全员脱战致 boss 复位（`SelectVictim` 无目标 evade，战斗引用断开原因未找到，最近 20 场未复现）+ 1 次超时；躲 AoE 无收益。 | **调查中** |
| 同上 | [哈多诺克斯](bosses/heroic-an-hadronox/README.md) | 完整遭遇（召唤物开怪 + 实例状态确认），ilvl 200 档 + MasterlessAvoidAoe + 坦克离云 + 克里克希尔节点作用域修正：**5/5、0 死，144–189 秒**（run915–919）。此前各 cohort 在 DPS 被克里克希尔节点劫持下测得，已作废。 | **稳定击杀（ilvl 200 档）** |
| 同上 | [克里克希尔](bosses/heroic-an-krikthir/README.md) | 完整遭遇（含 9 只前置守望者）。ilvl 200 档 + 开怪门禁 `PrerequisiteRepullDelaySeconds=20`（raidtest `4790175`）：**17/20 启动 kill**（run950–982，原 15/30）；进入 boss 战后全部击杀。剩余中止为全员脱战时 boss 自身 evade。 | **基本稳定（ilvl 200 档）** |
| [达克萨隆要塞](bosses/heroic-dtk-trollgore/README.md) | Trollgore / [Novos](bosses/heroic-dtk-novos/README.md) / [Tharon'ja](bosses/heroic-dtk-tharonja/README.md) / [King Dred](bosses/heroic-dtk-dred/README.md) | 四 boss 均已有正常规则隔离 boss 战通过；Dred 经共享 LOS 修复后 15/16。 | **完成（boss 机制口径）** |
| 同上（my-mac） | [整本通关](bosses/heroic-dtk-run/README.md) | **整本通关**：入口整本 100100–100103 连续 4/4，合并后 100129、100133 击杀（32–36 分钟，1–2 死）。大厅南呕吐者用 `clear=` 等它走远再开怪；德雷德房间先驯兽师再德雷德拉到东北角。2026-10-04 已合并（playerbots `main` = `dac62432`、raidtest `dev` = `691c166`）。 | **进行中（阶段 2）** |
| [古达克](bosses/heroic-gd/README.md) | [斯拉德兰](bosses/heroic-gd-sladran/README.md) | 隔离 boss 战合并后 3/5；平台阵位 0/5 已回退。 **ilvl 200 档：10/10 kill、0 死**（上游同步前 5/5、后 5/5）。 | **完成（ilvl 200 档口径，2026-09-25 用户确认）；normal5 不稳定** |
| 同上 | [莫拉比](bosses/heroic-gd-moorabi/README.md) | 完整遭遇；旧 cohort 16/20，当前局部修复 run685 5/5、零死；不可与旧样本合并称稳定。 **ilvl 200 档：5/5 kill、0 死**。 | **当前配置击杀** |
| 同上 | [德拉克瑞巨像](bosses/heroic-gd-colossus/README.md) | 隔离 boss 战 5/5、零死亡；移除了非机制常驻单位，原生 Mojo 链保留。 | **稳定击杀（隔离）** |
| 同上 | [迦尔达拉](bosses/heroic-gd-galdarah/README.md) | 隔离 boss 战累计 10/10、零死亡；载具移除后骑手仍可能参战，范围已如实记录。 | **稳定击杀（隔离）** |
| 同上 | [凶残的艾克](bosses/heroic-gd-eck/README.md) | 正常规则原生召唤链累计有效 10/10 kill、零死；无 DB spawn 的框架问题已另行记录。 | **完成（boss 机制口径）** |
| [安卡赫特：古代王国](bosses/heroic-ak/README.md)（my-mac） | 纳多克斯 / 塔达拉姆 / 耶戈达 / 阿曼尼塔 / 沃拉兹 | **仅 ilvl 200 档**（用户指定）：纳多克斯 **10/10、0 死**；沃拉兹 **10/10、0 死**；阿曼尼塔 boss 阶段 6/6 kill（含坦克修复前 4 场），但清怪不稳，已定位并修复坦克被被动蘑菇勾走（共享层，待回归）；塔达拉姆场景未打通（清怪路线/连通性）；耶戈达未建（开场信徒是召唤物，需框架支持）。 | **my-mac 逐 boss 线收尾（2026-10-02）**；整本通关由本机 `heroic-ak-run-h5g` 推进 |
| [闪电大厅](bosses/heroic-hol/README.md) | Bjarngrim / Volkhan / Ionar / Loken | **仅 ilvl 200 档**：Bjarngrim **5/5**（0 死，核心脚本副官重召死循环已修 `4048589b3`）、Volkhan **5/5**（0 死）、Ionar **5/5**（0 死）、Loken **5/5**（1 死），均隔离 boss 战、机制已核对触发。 | **完成（ilvl 200 档）** |
| 同上（my-mac） | [整本通关](bosses/heroic-hol-run/README.md) | **整本通关 4/5**（2026-10-08，100264–100268，已合并；此前约六成，2026-10-06）：加穿行段后 30 场 18 击杀（31–45 分钟）。熔渣坑穿行（`pass`）、守望者大厅逐条触发线等待（`wait`）、比亚格里姆等巡逻走远（`clear=`）、走廊两对先锋只在离固定组最远处拉、沃尔坎前先清西环、艾欧纳 28 码开打。已合并（playerbots `main` = `9e3f00c0`、raidtest `dev` = `e22c46a`）。 | **进行中（阶段 2）** |
| [乌特加德之巅](bosses/heroic-up/README.md) | Svala / Gortok / Skadi / Ymiron | **仅 ilvl 200 档**：Svala **5/5**（1 死，AT 开战+走到开怪点；2026-09-27 核心 Ritual Strike 按 TC 对齐后 run1447–1451 5/5 2 死）、Gortok **5/5**（0 死，宝珠开战）、Ymiron **4/5**（Bane 修复后，隔离）；Skadi **3/6**（鱼叉链已实现 `21fcad00`，完整遭遇；2026-09-27 坦克逐只拉怪 `e925b1b3` + 躲冰霜吐息 `6c69e81e` 后 2/5，一场 1%，BACKLOG 14）。 | **3/4 完成（ilvl 200 档）** |
| 同上（my-mac） | [整本通关](bosses/heroic-up-run/README.md) | **整本通关 5/5**（2026-10-07，100246–100250，26–30 分钟，1–2 死；已合并 playerbots `main` = `f4c90970`）：斯卡迪落地坦克远程嘲讽接住、坦克不躲旋风斩；伊米隆灾祸期间一切打到他的伤害停手；领队去处理暗处缠住队员的怪（共享层）。斯卡迪站位留在触发点：挪到发射器在整本里更差（3/5、推进 0/3），检查点因开局英勇可用而偏乐观。 | **进行中（阶段 2）** |
| [灵魂洪炉](bosses/heroic-fos/README.md) | Bronjahm / Devourer of Souls | **仅 ilvl 200 档**：Bronjahm **4/5**（Corrupt Soul 目标离 boss 25 码 + DPS 直接打碎片）、Devourer **3/5**（哀嚎之魂期间非坦克站 boss 背后），playerbots `fdd4ff99`。 | **基本稳定（ilvl 200 档）** |
| [萨隆矿坑](bosses/heroic-pos/README.md) | Garfrost / Ick / Tyrannus | **仅 ilvl 200 档**：Garfrost **4/5**（2026-09-27：核心永冻按视线对齐 `9c3e797ea` + 坦克 8 层带怪绕岩石 `3aa34c1d`；改前 0/5）；Ick **5/5**（开怪点移近，真因是治疗锚点拴绳而非载具）；近战躲岩石 0/5 已撤回；Tyrannus **5/6**（隔离跳过隧道，script 模式 + AT 开战，bot 未改）。 | **3/3（ilvl 200 档）** |
| [紫罗兰监狱](bosses/heroic-vh/README.md) | Moragg / Erekem / Ichoron / Lavanthor / Xevozz / Zuramat / Cyanigosa | **仅 ilvl 200 档，隔离（夹具放出牢房 boss）**：Ichoron / Lavanthor / Moragg / Erekem / Zuramat 各 **5/5**（0 死），Xevozz **4/5**；Cyanigosa **6/6**（房间中央召出）。 | **7/7 完成（ilvl 200 档，隔离）** |
| 同上（本机） | [整本通关](bosses/heroic-vh-run/README.md) | **整本 1/14**（2026-10-07，2318 通关；未合并 `backlog/vh`）：Xevozz 必灭、第 12 波后守门波次团灭，待定装等/打法  |  |
| [净化斯坦索姆](bosses/heroic-cos/README.md) | Meathook / Salramm / Epoch / Mal'Ganis / Infinite Corruptor | **仅 ilvl 200 档，隔离（夹具召出，跳过护送与波次）**：五个 boss 各 **5/5**（0 死）；Mal'Ganis 用投降判据。 | **完成（ilvl 200 档，隔离）** |
| [魔环](bosses/heroic-oculus/README.md) | Drakos / Varos / Urom / Eregos | **仅 ilvl 200 档**：Drakos **5/5**（完整）；Varos **5/5**（地面隔离，非龙战）；Urom **5/5**（内环本体战隔离）；Eregos **2/5**（龙战完整遭遇；骑龙躲 Planar Anomaly `d1181635`，改前 0/14，剩余团灭在 20–30%）。 | **4/4 有击杀（ilvl 200 档；Eregos 不稳定）** |
| [冠军的试炼](bosses/heroic-toc5/README.md) | Grand Champions / Eadric / Paletress / Black Knight | **仅 ilvl 200 档，隔离**：Eadric **5/5**；Paletress **5/5**（反射护盾修复 `647c9c66` 后，修前 0/3）；Black Knight **5/5**（副本事件开战，正常规则）；Grand Champions 地面阶段 **6/6**（隔离，跳过骑乘，`KillOnInstanceData`）；**完整遭遇（骑乘 + 地面，正常规则）2/5**（2026-09-27：bot 自拿枪上马、拼枪破盾、践踏，`heroic-toc5-champions-h5g`）。 | **4/4（ilvl 200 档；Grand Champions 完整遭遇不稳定）** |
| [映像大厅](bosses/heroic-hor/README.md) | Falric / Marwyn / Frostsworn General / 巫妖王逃亡 | **仅 ilvl 200 档**：Frostsworn General **5/5**（隔离；核心反射体免疫修复 `12c3ed4b7`）；Falric **3/18**（波次 + Hopelessness 总吞吐，BACKLOG 23）；巫妖王逃亡 **0/5**（2026-09-27 首建，隔离前三战与对峙剧情；过 3 面冰墙 3 次、倒在第 4 面，BACKLOG 23）；Marwyn 未建（链式）。 | **1/4；其余待确认** |
| [岩石大厅](bosses/heroic-hos/README.md) | Krystallus / [Maiden](bosses/heroic-hos-maiden/README.md) / [Tribunal](bosses/heroic-hos-tribunal/README.md) / [Sjonnir](bosses/heroic-hos-sjonnir/README.md) | Krystallus 5/5（总2 death，证据边界）；Maiden 隔离 5/5（1 death）；Tribunal r32 1/5 DONE、未完成；Sjonnir **隔离 boss 战 5/5**（fixture 预置 Tribunal DONE+开门；正常规则续链仍框架阻断）；Tribunal ilvl 200 档 5/10。 | **完成（boss 机制口径；Maiden/Sjonnir 隔离，Tribunal 需 ilvl 200 档）** |
| 同上（本机） | [整本通关](bosses/heroic-hos-run/README.md) | **整本 7 次通关**（2339/2345/2363/2364/2365/2369/2370，2026-10-08；最近 11 次 5 通；未合并 `backlog/vh`）  |  |

## 团队副本 / 非当前队列

| campaign | 当前结论 | 状态 |
|---|---|---|
| [纳克萨玛斯 10 人：帕奇维克](bosses/naxx10-patchwerk/README.md) | **ilvl 200 档，raid10 阵容**：**5/5**（2026-09-28，183–188 秒；副坦不嘲讽主坦 + 近战等副坦 `254e2e67`；大厅小怪按「已清」移除）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：格罗布鲁斯](bosses/naxx10-grobbulus/README.md) | **ilvl 200 档，raid10 阵容**：**5/5**（2026-09-28，231–293 秒，bot 未改；场景移除缝合巨人）。注射爆炸站位可优化。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：格拉斯](bosses/naxx10-gluth/README.md) | **4/5**（2026-09-28 第二轮，330–355 秒，狂暴 360；两坦轮换拉僵尸 `633f2949`）。余量小。 2026-09-29 共享层正义防御改动后回归 **3/6**（1769–1771、1774–1776）：击杀 246–270 秒更快；失败两次撞狂暴（9%、46%）、一次开怪时治疗走位主坦 8 秒阵亡，与改动无关。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：塔迪乌斯](bosses/naxx10-thaddius/README.md) | **5/5**（2026-09-29，227–408 秒；坦克只对落地那只宠物嘲讽、空中不嘲讽 + 平台阶段输出与同步 `24f94443`）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：阿努布雷坎](bosses/naxx10-anubrekhan/README.md) | **4/5**（2026-09-28，161–219 秒，bot 未改；准备点必须在治疗距离内）。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：黑女巫法琳娜](bosses/naxx10-faerlina/README.md) | **4/5**（2026-09-28，121–130 秒，bot 未改；房间小怪按「已清」移除）。寡妇之拥未利用。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：迈克斯纳](bosses/naxx10-maexxna/README.md) | **5/5**（1715–1720）：bot 走穿蛛网的真因是目标 z 陷在地面下、核心纠 z 漏掉表面，共享层 `LiftSunkenDestination`（`1c2bf120`）修；驱毒 + 打茧并守住茧目标（`ffdd3da3`）。 | **通过** |
| [纳克萨玛斯 10 人：瘟疫者诺斯](bosses/naxx10-noth/README.md) | **5/5**（2026-09-28，250–363 秒，0 死，bot 未改，无夹具）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：肮脏的希尔盖](bosses/naxx10-heigan/README.md) | **5/5**（2026-09-28，181–436 秒，bot 未改，无夹具）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：洛欧塞布](bosses/naxx10-loatheb/README.md) | **4/5**（2026-09-28，248–276 秒，bot 未改，无夹具）。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：教官拉苏维奥斯](bosses/naxx10-razuvious/README.md) | **5/5**（2026-09-28，160–237 秒；坦克开怪追敌上限豁免 + 拿仇恨窗口）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：天启四骑士](bosses/naxx10-horsemen/README.md) | **5/5**（1764–1768，232–272 秒）：阵容换恢复德（`raid10-ilvl200-v1-resto`，仅本 boss）；前排两坦按印记层数换、吸引者与副坦治疗开怪前就位（playerbots `6d095444`、共享层正义防御不救坦克 `17815355`）。 | **通过** |
| [纳克萨玛斯 10 人：萨菲隆](bosses/naxx10-sapphiron/README.md) | **5/5**（2026-09-29，243–259 秒；空中散开 + 冰块后方站位修正 + 开场背后站位）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：克尔苏加德](bosses/naxx10-kelthuzad/README.md) | **4/5**（2026-09-28，519–701 秒，bot 未改）。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：哥特克](bosses/naxx10-gothik/README.md) | **5/5**（1801–1805，约 340 秒、全部零死亡）：全员生者一侧不分组，2 分钟时脚本自动开门；猎人远程开怪（raidtest `PullerSlot`）。 | **通过** |

## 口径规则

- “完成”只指本表写明的 campaign 验收范围；当前五人线一般是独立 boss 机制验证，**不是整本自主全清**。
- 隔离、fixture、不同 roster、预算、装备或 binary 的样本单独分 cohort；不得合并成击杀率。
- `kill` 必须由 encounter 的真实完成条件确认；运行中 `aborted/0` 只是占位，不能计结果。
- 新 boss/团队 campaign 依 [`CAMPAIGN-TEMPLATE.md`](CAMPAIGN-TEMPLATE.md) 建副本矩阵，依 [`BOSS-TEMPLATE.md`](BOSS-TEMPLATE.md) 建 encounter 证据记录。
