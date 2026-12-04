# HoS当前交接（2026-11-13，五槽已收尾）

**本轮A4五槽对照已获授权，预检通过，正在启动。** 复用留存4/5完整程序及隔离旧路线，最多五次原入口派发，无编译/源码回退；本批未闭合前不报胜率。旧C1的1/5与历史4/5分别保留。[本轮预声明](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/PLAN.md)

**最新原入口1/5，尚未稳定，无在飞场次。** 本轮仅复用既有b6df…二进制，realm1–5各一次，无重编/补跑/新增策略或提交。旧3/5、历史4/5和所有检查点独立保留。[本批完整结论](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md) · [预声明](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/PLAN.md) · [原始终态](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/runs.json)

| realm / run | 结果 | 时长秒 | 不同死亡角色 / 事件 |
|---|---|---:|---:|
| 1 / 2511 | Tribunal wipe | 2013.636 | 5 / 7 |
| 2 / 2489 | 前段静态怪群wipe | 399.722 | 5 / 6 |
| 3 / 2503 | kill | 2470.676 | 3 / 4 |
| 4 / 2505 | Krystallus wipe | 829.329 | 5 / 6 |
| 5 / 2467 | Tribunal wipe | 1922.287 | 5 / 6 |

## 当前判断和下一步

三个Tribunal槽99只护卫，新清算14提案、12OK/2USELESS；12OK均有真实62124、67485正伤害及后续坦克受害者样本。当前近身目标提案54确有执行覆盖，但没有解决未成为current、尚未进入attackers或LOS不足的更早窗口。单体接手、持续威胁、全波存活分别验收，不能因动作成功就宣布稳定。[机制汇总](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/pickup-summary.json)

**第7/8/10批离线复盘已完成。** 九个批次窗口、27护卫对照发现两类不同空档：realm3第7批生成后1.005秒法师首死，首击前没有已观测合法候选；realm5第8批法师至少14条交怪OK，先no_safe_path，死亡前441ms才启动路径；realm1第10批萨满至少13条OK、停在凝视逃离末点，与坦克约40.48码，超过30码直接交怪门禁，无交怪路径启动。RD outside_melee是护卫到被追者的近战判据；not_in_attackers单帧有缓存/其他过滤不确定性，不能全归LOS。第8批死前RD还差363ms、HoR6089ms，不写成全空闲。[完整离线结论](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-first-contact-review-2026-11-13/README.md)

**用户指出4/5→3/5→1/5下降后，已改为先做版本回归对照，交怪恢复建议暂停。** [离线审计与可执行运行计划](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-version-regression-audit-2026-11-13/README.md)还原三版15/24/24份显式源码指纹，确认共有34份基础配置和75份同槽阵容一致。A4→B3的20文件包含交怪89/凝视、治疗避险及核心配套、萨满准备、全局奉献、Brann门禁与观测；B3→C1仅9文件78行，为全局清算守卫7行和HoS补拉54的71行。不能只把1/5等同于局部54或忽略更早累积改动。三个完整旧二进制均在且SHA匹配。

下一步建议先复用A4 `ws-hos-recall-self-target-1109`，配隔离还原的旧路线，按原入口固定五槽对照，无需先编译/覆盖工作树；启动兼容性和实例预检在新运行授权后进行。旧解析器会忽略当前新增等待字段，须明确配套版本。若A4同样失稳先查共同环境/基础策略；若恢复再逐组重引入，不以单批五场认定因果或稳定。本轮纯离线，无产品修改、数据库/服务器、构建、新场次或提交；历史4/5、B3的3/5和最新C1的1/5均保留。

前段pack200/202/204在realm2/3分别13.075/2.013秒内加入，realm2wipe、realm3坦克死后恢复。原入口也不能保证分包，检查点世界状态差异不是唯一原因。realm2拉200包后多轮reach pull/FAILED，未采直接失败分支/动态技能，下一项离线核对拉怪范围与接近回落。Krystallus的realm4首轮双死和侧边杂兵风险独立保留；不把三条风险合在一次改动中。[全阶段证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md#仍然失败在哪里)

realm3取得正常Brann item39对话，原生时钟区间2108503–2233665ms较宽；八个相关前段spawn在首次Tribunal召唤后无新增正伤害，返程未重现检查点怪群爆发。其余四场无正常返程覆盖，不把缺覆盖写成安全。最终Sjonnir中盗贼死亡，通关不等于零死亡。

普通局部治疗移动18启动/14到点样本/14后续主坦治疗，未证明生存净收益。11次新清算前次奉献间隔不足8秒；realm3/1607230ms的另一窗口先清算、635ms后奉献，前次奉献已23.603秒，但缺同帧predicate，严格竞争净收益仍未通过。

## 环境、收尾和授权

冻结`ws-hos-pickup-1113`，SHA-256 `b6df896f06aad9c88ab160ec6cb888dff6b607b6ea20c3cddd1ef3ac7e67ca89`。`heroic-hos-run-h5g`原入口、Heroic、原装备/天赋/路线与cheat0；25阵容指纹匹配。18:06:17–18:47:55五场自然闭合，仅五次派发，无中途策略变更或补槽。并行/诊断负载不是性能等价证明。

[独立收尾](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/final-verification.json)：八库未闭合0、无监听和本轮自启进程；35配置、五个pmon原状态恢复；73冻结输入、产品完整差异及四库分支/HEAD不变；私有凭据/备份/FIFO删除，用户既有进程保留。真实Sleep/Wake/DarkWake为0、最大原生间隔819ms。本轮五场授权全部完成用完，无新增提交；后续开场/构建遵循新授权，默认MTHREADS=4。

四库：管理`codex/post-merge-stalls-1105` / `88388713ae24380265325f49fe0f72344688df8f`；核心`main` / `162f697b64e4cd17097218a99d9157072407809e`；playerbots同名codex分支 / `33d334a0dd15410c238d8df993d1e9bdc091d3ab`；raidtest`codex/hos-knockback-floor-1105` / `cfc87ac1c3560877b6826d67fb2aca4a6c3315ef`。不整体reset/提交混合改动或自动同步上游。HEAD不等于完整被测源码，完整差异/输入在本批证据中。

## 历史

- [本次收尾前完整交接](archive/HANDOVER-2026-11-13-before-pickup-full-closure.md)：旧原入口3/5、清算守卫/54的实施和各次独立授权检查点、旧调查与边界全部保留；其中“待授权/未实现/未编译”为当时状态。
- [11-12交接](HANDOVER-2026-11-12-HOS.md) · [旧版原入口3/5](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/FINDINGS.md)
- [HoS整本](bosses/heroic-hos-run/README.md) · [Tribunal](bosses/heroic-hos-tribunal/README.md) · [台账](BOSS-LEDGER.md)
