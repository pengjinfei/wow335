# fix4 补丁独立审查（只读）

对象：`mod-playerbots` 分支 `heroic-regress-2026-12-16`，HEAD `ee15b05b` 上的未提交改动（8 个文件：A1–A4 加后补的闷棍 `Walk`）。
方法：只读源码、路线文件和一次只读 SQL；没有编译、没有跑服、没有看本批日志。下面凡写“未实测”的都是从代码推出来的。

结论：**必须改 2 条**（A3 无距离上限、A1 停步点对开怪距离只留 1 码余量），**建议改 7 条**，其余为可接受风险或已查未发现。

---

## 必须改

### M1（A3）`FightOutOfReach` 没有距离上限，也不限副本——野外小队治疗会丢下自己的战斗横穿地图

位置：`src/Ai/Base/Actions/ReachTargetActions.cpp` `FightOutOfReach`（约 143–172 行）。

- 过滤条件只有“非团队、自己在战斗、是治疗、队友活着、`IsInMap(bot)`、队友在战斗”。`IsInMap` 在野外等于“同一块大陆”。
- 反例：随机 bot 五人小队（或真人带队）在野外分散，治疗自己被一只怪打着（进战斗引擎），坦克在几百码外也在打怪。`FightOutOfReach` 返回坦克 → 触发器亮 → `reach party member to heal` 以 40（戒律/神牧）、39（奶德）、31（奶萨）、**93（奶骑 `ACTION_EMERGENCY + 3`）** 的相关性执行 → `Execute` 走 `ReachCombatTo(target, 8)`（`MovementActions.cpp:1242` 起，接受 `PATHFIND_INCOMPLETE`）→ 治疗每 tick 往几百码外走，压过自己的普通治疗；奶骑连 `ACTION_RAID` 的机制动作都压过。
- 原问题的距离是 80–125 码；原取值 `party member to heal no los` 有 77 码上限（`PartyMemberToHeal.cpp:191`），新回退没有任何上限。
- 战场/竞技场不受影响（战场队伍是团队类型）。团队副本已被 `isRaidGroup()` 排除。

最小改法（二选一，建议第一种，和注释里 “Five-man groups only for now” 一致）：

```cpp
if (!group || group->isRaidGroup() || !bot->GetMap()->IsDungeon() || !bot->IsInCombat() || ...
```

或在循环里加 `if (distance > 150.0f) continue;`（常量命名，不要裸数字）。

### M2（A1）新停步点离“够得着开怪”只剩 1 码，掉进“已到停步点仍够不着 → 直奔怪本体”的旧回退，而闸门等待时不停步

位置：`src/Ai/Base/Actions/DungeonRunActions.cpp` 1174–1176（`reach`/`shortOf`）、1229–1231（`STOP_REACHED` 回退）、1018–1024（开怪判定与 `CcGateOpen`）。

事实链：

1. 开怪条件是 `bot->GetDistance(target) <= pullDistance`（1018 行），`GetDistance` 是**三维、扣双方体型**的边缘距离。
2. 新停步点在**二维**中心距 `shortOf` 处，上限 `reach = pullDistance + 双方体型 − 1`。默认 pull=25、普通怪体型 1.5：80 级怪 `shortOf = 26`，81 级及以上（`aggro + 6 ≥ 27`）`shortOf = 27 = reach`。到点后的边缘距离平地上是 23–24 码，余量 1–2 码。改之前 `shortOf = 20`，余量 8 码。
3. 高差吃掉余量：`shortOf = 27` 时，领队与目标高差 > √(28² − 27²) ≈ **7.4 码**就够不着（80 级怪是 10.4 码）；改之前要 19.6 码。27 码水平距离上 7.4 码高差是 15° 的坡，楼梯、坡道上的怪组都满足（UK、UP、DTK、古达克的台阶，AK 坡道，AN 蛛网坡）。路径终点被导航网格吸偏 1 码以上、或 `deficit` 循环把停步点再推远 1–2 码，效果相同。
4. 到点仍 `distance > pullDistance` 时走 1229–1231：`approach = destination`，即**直接走向怪本体**。下一个 tick 进入 25 码，1022 行 `CcGateOpen` 返回 false、`return true`，但**这里没有停步**（全文件 `StopMoving`/`stopWalk()` 只在 205、249、262、351、431 行，1018–1024 没有）——朝怪本体的那条移动会一直走完，闸门最长等 25 秒（`CC_WAIT_MS`）。领队走进怪堆，控制链作废。
5. 这条回退原来就有，但改之前平地上触发区间是空的；补丁把它变成坡道上的常态。后果（坦克在控制落地前贴脸开怪）比补丁要解决的“队员压线”更重。未实测。

最小改法（两处都做，第一处是根治）：

```cpp
// 1022 行
if (!item->noCc && !CcGateOpen(*item, target))
{
    stopWalk();   // 同一函数里已有的 lambda，只停本动作自己发的移动
    return true;
}
```

并让上限按三维算，留出到点误差：

```cpp
float const dz = bot->GetPositionZ() - target->GetPositionZ();
float const reach3d = pullDistance + bot->GetCombatReach() + target->GetCombatReach() - 2.0f;
float const reach = std::sqrt(std::max(0.0f, reach3d * reach3d - dz * dz));
```

注意：加了 `stopWalk()` 之后，平地上领队会在边缘 25 码（中心约 28 码）处就停下，比 `shortOf` 还远 1–2 码，A1 的效果实际由这一行兜住。

验证计数：日志里 `approach item=… to=target` 且 `dist` 在 25–30 之间紧跟 `cc gate` 的次数；以及“首次接触在坦克身上且控制图标未落地”的次数，按有无高差分组。

---

## 建议改

### S1（A1）领队后退 6–7 码会把施法者推出控制分配距离

`RtiAction.cpp:237`：变形/妖术只分给 `caster->GetDistance(creature) <= kCcAssignRange (30)` 的怪，“一只都不在距离内就不分”（同文件 205–209 行注释，且明确不让施法者自己走近）。领队从 20 码退到 26–27 码，队员在他身边 ±5 码 → 施法者离最近的怪中心 21–32 码（边缘 18–29），对**同组里更靠后的怪**基本够不着。改之前有 8 码余量，现在约 1 码。预期：控制图标数下降，`cc gate open: no_plan`（10 秒）增多。

这是 A1 的直接代价，必须量：每组怪 `trash cc mark` 行数、`cc gate open` 四种 reason 的占比，改前改后对比。若下降明显，把 `PULL_PARTY_SPREAD` 降到 3–4，或把 `kCcAssignRange` 与停步点一起调。

### S2（A1）召唤物/波次条目没有 `spawnIds`，`aggro = 0`，停步点不变

1165–1172 行只遍历 `item->spawnIds`。`summonEntries`、`repeat` 条目的 `shortOf = max(20, min(6, reach)) = 20`，行为和改前一样，补丁对它们没生效。一行补上：`float aggro = target->ToCreature() ? target->ToCreature()->GetAttackDistance(bot) : 0.0f;`

### S3（A1）`GetAttackDistance` 不是核心判仇恨用的函数

- 核心真正的判定在 `Creature.cpp:1948`：`IsWithinDistInMap(who, GetAggroRange(who) + m_CombatDistance, true, false, false)`——**三维中心距、不含双方体型**，半径是 `GetAggroRange`（`Creature.cpp:3344`：`creature_template.detection_range − 等级差 + 侦测光环`，上限 45 码，下限 5 码）。
- `GetAttackDistance`（`Creature.cpp:3537`）只被 `Object.cpp:2143` 的潜行警觉用：固定基数 20、同样按等级差每级 1 码、下限 5 码、**没有上限 45 的夹取**（等级差最多 −25 → 最大 45）、怪等级 ≥ 76 时不计侦测光环。返回值是中心距，不含体型，不受潜行影响。
- 80 级玩家：80 级怪 20，81 级 21，82 级首领 22，83 级 23。
- 只读查询 16 个副本的出生点：`detection_range` 只有 20（393 个模板、2314 个点）和 18（24 个模板、350 个点），所以在这 16 本里 `GetAttackDistance` 是安全的上界（18 的那批多算 2 码）。英雄难度模板行（`difficulty_entry_1`）没单独查。
- 建议改用 `GetAggroRange(bot)`，语义对、别的副本 `detection_range` 更大时也对；`min(…, reach)` 已经兜住了大值。不急。

### S4（A3）“有队友在战斗且够得着”不等于“战斗够得着”——可能没解决它声称的那个案例

`FightOutOfReach` 只要有**任何一个**带战斗标记的活队友在治疗距离内且看得见就返回空。原案例是首领把全图拉进战斗：全队五人都带战斗标记。只要当时集合点旁还站着一个队友（等闸门的法师、被拴绳拦住的输出），函数返回空，牧师照旧站着。请回查 g1 realm 7 那 50 秒里另外三人的位置。

建议把“在战斗”换成 `GroupReady` 用的口径（`DungeonRunActions.cpp` 约 2031 行）：`member->IsInCombat() && !member->getAttackers().empty()`，判“够得着”和选目标都用它。同时解决战斗标记残留（UK 楼梯 run 1806 那类）把治疗吸过去的问题。

### S5（A3）触发器里的队伍遍历加视线检查，每 tick 最多算三遍

模块约束是触发器 O(1)、不扫队伍成员（`AGENTS.md` Key constraints）。`FightOutOfReach` 在取值为空时被 `IsActive`、`isUseful → GetTarget`、`Execute → GetTarget` 各调一次，每次最多 4 次 `IsWithinLOSInMap`。五人队、只在治疗进战斗后才跑，量不大，但不合约束，上游评审会卡。建议做成一个 `CalculatedValue<Unit*>`（间隔 0.5–1 秒），三处读它；顺带解决 `RangeTriggers.cpp` 包含动作头文件的反向依赖。

### S6（A2）`isUseful` 没先判是否在潜行

`RogueActions.cpp` `UnstealthAction::isUseful`：`often` 触发器在脱战引擎常驻，盗贼不潜行时也会每次求 `possible targets no los`（100 码、不过视线的网格搜索，缓存间隔 1）再逐个 `GetUnit`。成千随机盗贼 bot 都多出这次求值。加一行：

```cpp
if (bot->IsInCombat() || !bot->HasStealthAura())
    return true;
```

（返回 true 保持改前行为；`Execute` 对没潜行的盗贼本来就是空操作。）

### S7（闷棍 `Walk`）只认本动作自己发的移动

`RtiAction.cpp` 新 lambda：`MoveTo(...) || bot->isMoving()`。`isMoving()` 为真但移动是 `follow` 上个 tick 发的（往队伍走）时，`MoveTo` 因 `previous_move_pending` 被拒、`Walk` 返回 true，盗贼背着目标走、日志却打 `approach`。有界（下一条说明），但会误导排查。`LastMovement` 有 `issuer` 字段（`DungeonRunActions.cpp:198` 的 `stopWalk` 就在用）：

```cpp
{ return MoveTo(...) || (bot->isMoving() && AI_VALUE(LastMovement&, "last movement").issuer == getName()); };
```

---

## 可接受的风险（附观测方法）

**R1（A4）间歇性战斗会让无进展窗口永远不过期。** `fighting` = 某个活队员 `IsInCombat()` 且 `getAttackers()` 非空、且未被 `MemberHeldNotFighting` 判为“挂着没打”（血量和攻击者血量都不动满 `MEMBER_HELD_WAIT_MS`）；pass 段里是“35 码外且被打”。领队自己也算。`!ready` 时 `Execute` 在约 445 行就返回，**战斗中根本走不到** `StuckWithoutProgress`（1002、545 行），所以补丁改变的只是“战斗结束那一刻时钟从哪算”：原来接着战前算（首领战 90 秒打完立刻过期），现在从最后一个战斗 tick 算。机制正确，`_stuckWindows`、`_stuckItem`、`_stuckDead`（确认击杀算进展）都不受影响。
风险：每 90 秒内至少有一个 tick 有人被打（重生怪、够不着的远程怪、持续伤害源）时窗口永不过期。run 2401/2402/2409 和 AK 826–947 那几类是“无人战斗、领队来回走”，不受影响。持续战斗的无限等待改前改后都由别处负责（约 390 行 `HELD_IN_COMBAT_MS`、测试框架的进展时钟）；框架那边我没读，按记忆是坦克伤害计进展。
观测：`skip item … no progress for 90s` 出现在首领条目上的次数应归零；单场时长的尾部不应变长。

**R2（A2）盗贼在怪堆旁一直潜行。** 只在已经潜行时才有影响；脱战引擎里让盗贼进潜行的只有闷棍动作（`RtiAction.cpp:559`）和战斗引擎的 `stealth` 策略残留。后果：潜行减速 30%，在未开的怪 28 码（边缘）内不解除；离开后 `often` 立刻解除。领队按 `GROUP_RANGE` 35 码等人，会慢不会卡。拾取会自动破潜行，副本里不上坐骑，吃喝不受影响。战斗引擎的 `unstealth`（`GenericRogueStrategy.cpp:254`）在 `bot->IsInCombat()` 时直接放行；不在战斗但处于战斗引擎时会同样被拦，属预期。被闷住的怪不进战斗，所以开怪后盗贼进战斗前仍被拦，带着潜行起手，是好事。
取值范围：`AttackersValue::IsPossibleTarget` 排除了不可选中、`IMMUNE_TO_PC` 和友方；`IsHostileTo` 排除中立怪和小动物；敌对图腾会算进去（无害）。
野外/真人带队：随机盗贼 bot 在怪群里会保持潜行慢走，直到 28 码内没有脱战敌对怪。观测：盗贼 `yd away` 等待次数、单场时长。

**R3（A3）治疗被拉向战斗。** 只在“没有任何在战斗队友同时在 38.5 码内且看得见”时生效，一旦有就停。已查：载具（魔环骑龙、冠军的试炼骑战）被 `GetVehicle()` 排除；定身/昏迷/迷惑/恐惧被排除；紫罗兰监狱同一房间；净化斯坦索姆、映像大厅逃亡段治疗跟上坦克是想要的行为。坦克死亡或不同图时回退到最近的在战斗队友。
- 集合点：`HoldGroupAt` 只给脱战引擎加 `stay`（`DungeonRunActions.cpp:2389`），`isUseful` 查的是当前状态的 `stay`，战斗中不拦。集合点与坦克开怪位置之间断视线时（拐角拉怪），治疗一进战斗就离开集合点走向坦克，比原来（坦克掉血才走）更早。观测：开怪后 5 秒内治疗离集合点的位移、治疗先于坦克被打的次数。
- 相关性：戒律/神牧 40、奶德 39、奶萨 31，都低于 `avoid aoe`（`ACTION_EMERGENCY`）和副本机制（`ACTION_RAID` 起），高于 `ACTION_MOVE` 段的走位；奶骑 93 高于机制动作（原有设定）。猫德、惩戒辅助治疗 `IsHeal` 为假，不受影响。`IsHeal` 对 bot 看的是是否带治疗策略，不看天赋页。
- 原地空转：`ReachCombatTo` 路径类型不合格或已在距离内返回 false；`StepIntoSight` 只在治疗距离内才找点，找不到返回 false。没有“每 tick 成功但不动”的路径。距离在 38.5–41.5 码且看得见时触发器亮、动作 `isUseful` 为假，空过，无害。
- 岩石大厅：`MovementActions.cpp:525、1242` 按动作名写的只是 TRACE 日志，不受影响；`TribunalHealerReachToHealAction` 继承了新的 `GetTarget()`，只在取值为空且无人够得着时多一个回退目标，审判机制激活时仍走它自己的 `Execute`。

**R4（闷棍 `Walk`）移动标记残留。** `isMoving()` 包含下落标记。若标记残留且 `MoveTo` 一直被拒，动作每 tick 返回 true 而不动；上限是闸门的 `CC_WAIT_MS` 25 秒，之后领队开怪、目标进战斗。观测：`trash cc sap: … approach` 连续多行 `dist` 不变。

---

## 已查，未发现问题

- **A1 `deficit` 循环**：目标是离领队最近的成员时，几何上其余成员到停步点的距离不小于 `shortOf`，`deficit` 为 0，不会和新 `shortOf` 叠加。只有目标不是最近成员时才推远，后果并入 M2。
- **A1 小 `pull`**：路线里 `pull=` 取值 5–42，≤ 18 的有 5 条。`shortOf = pull + 2`（中心）→ 边缘 `pull − 1`，仍在开怪距离内；开怪判定每 tick 先于走位，实际开怪位置不变。`pull ≥ 32` 的条目 `shortOf` 不变。紫罗兰监狱 `pull=5` 是召唤条目，见 S2。
- **A1 `direct` 分支**：被 `!direct` 挡在外面，不变。视线丢失回退（`distance ≤ pullDistance` 但看不见 → 走向怪本体）逻辑未变，只是起点从 20 码变成 26–27 码。
- **A1 闷棍等候点**：`kSapStageDist` 19 码按目标算，不依赖领队位置，相容。
- **闷棍 `Walk` 与上面的 `isMoving` 分支**：路径不再隐蔽时先 `StopMoving` 并返回 true，走不到 `Walk`；`MoveTo` 因楼层保护或无路径返回 false 且人没动时 `Walk` 仍返回 false，行为同改前。相关性 33 > `unstealth` 30 > `follow` 1，走位中返回 true 后两者都拿不到 tick，符合意图。
- **C++**：`goal->ToPlayer()` 的 `goal` 只会被赋成 `Player*`，不会空；`GroupReference` 遍历在本图线程内，且有 `IsInMap` 过滤；`ReachTargetActions.cpp` 已包含 `Group.h`、`GroupReference.h`；范围 for 里的 `AI_VALUE(GuidVector, …)` 临时量生命周期合法；没有未使用变量。小问题：A1 对 `spawnIds` 连续遍历两遍，可合并；`goal` 声明成 `Player*` 更直白。

---

## 补丁没有解决它声称问题的地方（汇总）

1. A3：全图进战斗时人人带战斗标记，集合点旁有一个队友就不触发（S4）。
2. A1：召唤物/波次条目不生效（S2）；有集合点的条目不走这段，本来就不在范围内。
3. A1：坡道上反而更糟（M2）。
4. 闷棍：停步分支 `bot->StopMoving()` 后没有清 `lastMoveShort`/`lastdelayTime`（对比 `DungeonRunActions.cpp` 的 `stopWalk`），5 秒内同一落点仍被当重复移动拒绝，`Walk` 此时返回 false。原有问题，补丁没碰。

## 没做的事

- 没编译、没跑 `codestyle-cpp.py` 和 `clang-format`。
- 没读 mod-raidtest 的无进展兜底，没读本批日志核对 M2、S1、S4 的实际频次。
- 英雄难度模板行的 `detection_range` 没单独查。
