# 项目接手

更新：2026-11-14。**本轮只整理交接，不继续排查、编译或开场。稳定击杀目标未达到。**

## 必读

1. [当前交接](testing/HANDOVER-2026-11-14-HOS.md)：结果、未完成项、四库状态、授权边界和可复制开场文本。
2. [代码清单与补丁](testing/handover/2026-11-14-hos/CODE-STATE.md)：当前C1累计改动，含普通diff遗漏的未跟踪头文件。
3. [Boss台账](testing/BOSS-LEDGER.md) → [HoS整本](testing/bosses/heroic-hos-run/README.md) / [Tribunal](testing/bosses/heroic-hos-tribunal/README.md)。

## 当前口径

- **11-14 新增 D1**：交怪89受阻分支改为返回 false（只改 `TribunalBringProtectorToTankAction::Execute`），二进制 `ws-hos-handoff-1114`。原入口五槽**整本 2/5，Tribunal 3 到 2 过**，分母独立。两场败在 Tribunal 前（前段混群；返程领队不停、连拉两组）。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-handoff-d1-full-2026-11-14/FINDINGS.md)。当前源码 = C1 + D1。编译需 `SDKROOT=MacOSX26.sdk CCACHE_DISABLE=1`（默认 27.0 SDK 链接失败）。
- **11-14 D2（当前源码）**：停用交怪89触发器（HoSStrategy.cpp 注释），二进制 `ws-hos-no89-1114`。原入口五槽**整本 3/5，Tribunal 3/3 且零死亡**；89 关闭 11/11 对开启 6/11（p≈0.018），判定 89 是 Tribunal 退化主因。两场失败均为前段混群，现为主要瓶颈。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-no89-d2-full-2026-11-14/FINDINGS.md)
- **11-14 D3（已撤回）**：pack200 拉怪点前移到 1048,668，整本 3/5，Tribunal 3/3，但前段 5/5 场都连带接怪（D2 为 2/5），路线已还原。下一步候选：拉怪点拉巡逻失败时不追（共享层）。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pull200-d3-full-2026-11-14/FINDINGS.md)
- **11-14 D4（已撤回）**：拉怪点 walking-off 等待只触发 1 次，无效，源码已还原。
- **11-15 D5**：`PullActions.cpp` `ReachPullAction` 不追正在走远的未进战拉怪目标，二进制 `ws-hos-nochase-1115`。原入口五槽**整本 4/5**，前段 0 团灭且无 reach pull 追击，Tribunal 5 到 4 过。共享层改动，回归：古达克 5/5、达克萨隆要塞 5/5，零 route stalled（[GD](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/regress-gd-nochase-2026-11-15/FINDINGS.md)、[DTK](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/regress-dtk-nochase-2026-11-15/FINDINGS.md)）。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-nochase-d5-full-2026-11-15/FINDINGS.md)
- **11-15 E1**：D5 + 删除交怪 89 代码 + `HoSMultipliers` `TribunalMultiplier`（Tribunal 期间不让审判之手失败回退成正义防御），二进制 `ws-hos-rdreserve-1115`。原入口五槽**整本 3/5**：Tribunal 3/4（89 关闭后累计 24/27），护卫到达时正义防御冷却 14%→2%；r3 入口巡逻巨人连带两组团灭（与改动无关）。剩余：新护卫在进 attackers 前已锁定队友（`not_in_attackers`）。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-rdreserve-e1-full-2026-11-15/FINDINGS.md)
- **11-15 E2**：E1 + 正义防御候选包含尚未进 attackers 的 Tribunal 护卫，二进制 `ws-hos-rdunlisted-1115`。原入口五槽**整本 4/5**，Tribunal 4/4（89 关闭后累计 28/31）；唯一团灭在入口巡逻巨人 + pack146 连带。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-rdunlisted-e2-full-2026-11-15/FINDINGS.md)
- **11-15 F1**：E2 二进制 + 路线 `pack 96 pull=30 from=1144.8,726.6,196.9`（战场离开 pack146 巡逻北端）。原入口五槽**整本 5/5**，入口 0 团灭（pack146 都在 27–62 s 后才来），Tribunal 5/5（89 关闭后累计 33/36）。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pull96-f1-full-2026-11-15/FINDINGS.md)
- **11-15 F2**（F1 原样确认）：**整本 4/5**，Tribunal 4/4；F1+F2 合计 9/10。r1 入口团灭：node 80 离 pack96 战士巡逻线只有 31 码，`pull=30` 无射程余量，拉怪失败后 reach pull 追回老战场。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pull96-f2-full-2026-11-15/FINDINGS.md)
- **11-15 G1（已提交 2e26c980）**：路线 pack96 `pull=26 from=1144.0,718.6,196.9`。**整本 3/5**，Tribunal 3/3，pack96/巨人/pack146 连带 0/5；团灭分别在 Krystallus 段（Shatter 互伤）与 pack146 战场被 pack2198 巡逻加入。pack96 都是被拉怪点近距离引到，不是主动拉。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pull96-g1-full-2026-11-15/FINDINGS.md)
- **11-15 K1（工作区）**：G1 + Shatter 散开石化中步长最多 15 码，`ws-hos-slamstep-1115`。**整本 2/5**：Krystallus 间距变大但重伤比例未变；Tribunal 3 次团灭（同代码前 16/16，原因未定位，整批在电池上）。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-slamstep-k1-full-2026-11-15/FINDINGS.md)
- **11-15 K2**（K1 原样复跑）：**整本 3/5**，Tribunal 3/3；Krystallus 段团灭 1、死人后原地卡死 1。K1+K2 Shatter 重伤 10%（之前 15%）、间距 27.8 码（26.8），无显著改善。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-slamstep-k2-full-2026-11-15/FINDINGS.md)
- **11-15 M1（已提交 9567c0fd）**：`KrystallusMultiplier` Krystallus 100 码内不放召唤，`ws-hos-summongate-1115`。**整本 4/5**，Tribunal 4/4；大火元素 Shatter 0（之前 75 场 3 次），拦截每场生效 100+ 次；唯一团灭是 Krystallus 队友互炸双杀。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-summongate-m1-full-2026-11-15/FINDINGS.md)
- **11-15 N1（已撤回）**：石化前散开阈值 20→25 码，`ws-hos-prespread-1115`。**整本 3/5**，两次 Krystallus 团灭都是牧师先死；起点间距变开（≥25 码 40% vs 18%），重伤 13% vs 17% 在噪声内。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-prespread-n1-full-2026-11-15/FINDINGS.md)
- **11-15 P1（已提交 0bc2ea01，route pack 504 side=0）**：离线查明 Controller 126732 每场混入 Krystallus 战（46/46）。改后 Krystallus 5/5 **0 死亡**；整本 2/5（1 次 Tribunal 团灭，2 次 Tribunal 后 Kaddrak 头像挂战斗→无法复活→route stalled at 2121）。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-clear504-p1-full-2026-11-15/FINDINGS.md)，[分析](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/krystallus-priest-death-2026-11-15/FINDINGS.md)
- **11-16 Q1（核心 brann 头像 CombatStop，结束时）**：3/5；头像脱战 2/3 生效，realm1 被在途 Kaddrak 射线重新挂上。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-headcombat-q1-full-2026-11-16/FINDINGS.md)
- **11-16 R1（工作区：头像 CombatStop 挪到结束后 17 s + 法师 no drink→conjure water）**：**4/5**，Tribunal 4/4 均在开打后 265 s 脱战；造水 5/5 成功但茶没喝完、造的水未被用到；1 次 Krystallus 团灭（法师 Shatter 先死）。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-water-r1-full-2026-11-16/FINDINGS.md)
- **11-16 R1/S1 已提交**：核心 707ba7e6c（头像脱战）、playerbots c8ebbec6（法师造水）。R1 realm3 Krystallus 团灭根因：Ground Slam 击退把牧师推到坎下、看不见坦克 → attackers 为空留在脱战引擎、坦克 0 治疗。
- **11-16 S1（工作区，未提交：Krystallus 治疗走回视线 + 散开保持视线）**：**2/5**；Krystallus 4/4 零死亡、牧师对坦克治疗 25–32k（R1 15–28k）；团灭 1 次小怪区 pack 202+204 同上、2 次 Tribunal 护卫先杀法师。pack 202/204：98 场 58 场同上（同上 12.5% 团灭），候选修法 pack 202 `pull=33→28`（防追击）与拉前 12 码呼救检查。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-healreach-s1-full-2026-11-16/FINDINGS.md)
- **11-16 T1（工作区，未提交：S1 + pack 202 拉怪点 `from=1044,660 pull=26`）**：**4/5**；pack 202/204 5/5 分开拉（历史 58% 同上）；唯一团灭在 Tribunal。工具：`tools/runlab/`（各段统计 `segments.py`、路线体检 `routecheck.py`，管理库 33e7040/9cc858a）。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pull202-t1-full-2026-11-16/FINDINGS.md)
- **11-16 T1 已提交**：playerbots a685cad8（pack 202 拉怪点）。Tribunal：88 场里有人死的 48 场 31 场首死是法师（护卫 27983），17 次团灭 10 次由此开始；牧师 46% 战斗时间在脱战引擎与死亡无关（48% vs 基准 49%）。
- **11-16 U1（配置 `+threat`，已还原，不采用）**：**2/5**，Tribunal 3/5 团灭；法师 AoE 降 40%、队伍 DPS 降 8%，护卫转打法师 5.7→4.6/场几乎不变。下一步查坦克为什么接不住护卫、护卫为什么直奔法师。skill：`.claude/skills/dungeon-run`。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-threat-u1-full-2026-11-16/FINDINGS.md)
- **11-16 Tribunal 法师死因 + V1（嘲讽门，已撤回，不采用）**：护卫出现时先打萨满（2979/3021），法师 46/93 场死于 2–3 只护卫同时打；V1 整本 **3/5**，开波正义防御仍 82%——嘲讽在出现后 ~2.7 s 才放，此时盗贼/萨满已打出仇恨，前提不成立。下一步：输出等坦克先接新一波。[死因](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-tribunal-mage-deaths-2026-11-16/FINDINGS.md) [V1](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-tauntgate-v1-full-2026-11-16/FINDINGS.md)
- **11-17 五本回归（工作区 ws-hos-healreach-1116，不改动）**：魔枢 **0/5**（5 场都死在泰蕾斯特拉前法师猎手 pack 644+726 连带）、艾卓-尼鲁布 5/5、闪电大厅 2/5（洛肯前末段连带）、灵魂洪炉 3/5、乌特加德之巅 5/5。[FINDINGS](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/regress-1117-FINDINGS.md)
- A4历史4/5、B3 3/5、当前C1 1/5，分母独立。A4晚间复测原始4/5、Tribunal4/4，但有合盖DarkWake/FullWake转换，严格干净对照未接受；不能将旧程序4/5记到当前源码。
- 当前源码保留C1全部混合改动，未回退A4；没有确认单项回归根因，也未实现交怪恢复或停用89候选。
- 上次23:35:14独立收尾确认八库/进程/端口及配置恢复；本轮不重查数据库。后续开场须重新预检，旧编译/单场/五槽授权均已用完。
- 不reset/整体提交混合改动或同步上游；不改变装备/cheat/难度。mod-playerbots按正常规则决策，mod-raidtest只编排/观察；新构建须授权，默认MTHREADS=4。

[整理验证](testing/handover/2026-11-14-hos/verification.json) · [完整旧入口](testing/archive/START-HERE-2026-11-14-before-handover.md) · [测试文档规则](testing/README.md)
