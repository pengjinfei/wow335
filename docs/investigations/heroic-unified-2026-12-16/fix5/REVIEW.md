# fix5 补丁独立审查 · 2026-12-17

对象：mod-playerbots 工作区未提交改动（基于 `adf2b403`，4 个文件）。只读审查：没有编译、没有跑批、没有读运行日志。
跑过的检查只有 `python3 apps/codestyle/codestyle-cpp.py`（通过）。下面凡是"概率""频率"都是从代码推出来的，没有实测。

结论：**必须改 1 条**（第 2 项的时间戳越界），**建议改 6 条**，其余为可接受的风险或已查未发现。

---

## 必须改

### M1 第 2 项：`_stuckSinceMs += gap` 之后可能晚于当前时间，下一次判定被当成 49 天回绕，立刻误报"无进展"

位置：`src/Ai/Base/Actions/DungeonRunActions.cpp:64-67`，受害点 `StuckWithoutProgress` 第 1865 行（和 1852 行的日志）。

推导：
- `_lastRunMs`（记 L）在 `Execute` 开头取；`_stuckSinceMs`（记 S）在同一次 `Execute` 里**更晚**的位置取：第 162 行（`GroupReady` 之后）或 `StuckWithoutProgress` 的 1853/1862/1867 行。所以只要窗口是在"间隔之前的最后一次 Execute"里起算或刷新的，就有 S ≥ L，跨过一个毫秒边界时 S > L。
- 间隔之后 `S' = S + (R' − L) = R' + (S − L)`，即 S' 比本次开头 R' 还晚 1 到几毫秒。
- 本次走到 `StuckWithoutProgress` 时 `now'` 若小于 S'（本次从开头到判定没跨毫秒边界），`getMSTimeDiff(S', now')` 走回绕分支（`src/common/Utilities/Timer.h:113`），返回约 42.9 亿 ≥ 90000，函数返回 true。
- 后果：`++_stuckWindows`，走一次 `MoveToFloorNodeAhead`（队伍就绪、没人在打时领队往前面的节点走，可能越过当前怪组）；同一条目累计 3 次就 `skip … no progress for 90s`。这正是本项要消除的误跳项。

什么时候"S 是最后一次 Execute 里设的"：
- 领队在走路时被打进战斗：走路时 `progress` 每前进 1 码就把 S 设成 now，大约每两个 tick 一次。
- 战斗中零星跑到的那几次 Execute：第 162 行 `fighting` 为真就把 S 设成 now，随后又是 3 秒以上的间隔。这一条让前提在首领战里几乎总成立。

触发还要求间隔后第一次 Execute 就走到 1008 行（队伍就绪、没人在打、条目没变、进度没变），所以单次概率不高；我没有量。但它是确定的逻辑错误，修法一行，而且出错时的日志和真跳项一模一样，事后分不出来。

最小修改：
```cpp
uint32 const runMs = getMSTime();
uint32 const gap = _lastRunMs ? getMSTimeDiff(_lastRunMs, runMs) : 0;
if (_stuckSinceMs && gap > STUCK_RUN_GAP_MS)
    _stuckSinceMs = std::min(_stuckSinceMs + gap, runMs);  // never ahead of now: getMSTimeDiff reads that as a wrap
_lastRunMs = runMs;
```
顺手把下面第 74 行的 `tickMs` 换成 `runMs`（同一时刻取了两次）。

---

## 建议改

### S1 第 2 项：间隔一律按"不是卡住"扣掉，没有上限也没有日志

位置同上。3 秒以上的间隔不只有战斗：领队死亡跑尸、被魅惑（`isUseful` 为假）、长读条（复活 10 秒）、别的动作连续占 tick、服务器卡顿。这些单次都有界，扣掉是对的。
风险在于组合：只有相邻两次 Execute 间隔 ≤ 3 秒的那部分才计入窗口。如果某种卡死形态下路线动作每隔 3 秒以上才轮到一次，窗口永远不到 90 秒，改之前它按墙上时间 90 秒就会触发。我没有找到确定会这样的现存路径（走路时 `MoveTo` 不调 `WaitForReach`，Execute 每 tick 都跑；run 2401/2402/2409 那几个"一直在走"的案例每 tick 都在执行，不受影响），所以不列为必须改。

建议二选一：
- 给每个窗口的累计扣除量加上限（例如 10 分钟，长于任何首领战），超过就不再扣；
- 至少在扣除时打一行 `LOG_DEBUG`（间隔毫秒数、条目号）。现在这次改动没有任何日志，下一批无法数它生效了几次，也看不出它有没有把窗口推得过头。

### S2 第 3 项：十字改成可以"晚到"之后，会抢走别的控制图标，并突破"至少留一只给坦克"

位置：`src/Ai/Base/Actions/RtiAction.cpp:188-250`。
`kIconOrder` 里十字排第一，轮到它时 `assigned` 是空的，既不知道月亮/方块已经标在哪只上，也过不了 `assigned.size() >= maxCc` 这一关。改之前十字基本在第一个 tick 就分出去，这个漏洞很少走到。现在盗贼在 45 码外或被拐角挡住时第一个 tick 不分，`AssignPrePull` 每 tick 重算，盗贼跟上来后才补分：
- 十字取"离盗贼最近的那只"，可能正是法师的月亮目标。核心的 `SetTargetIcon` 会清掉该目标上的旧图标，月亮在同一 tick 被改分到另一只，法师读到一半的变形落在十字目标上，随后又去羊新的月亮目标（一个法师只能羊一只，前一只醒来）。
- 三只怪的组：月亮和方块先占满 `maxCc = 2`，晚到的十字再加一只，三只全被分给控制，没有留给坦克的。

窗口只有从第一次标记到变形落地（约 2 秒，之后进战斗不再走 `AssignPrePull`），频率应该不高，没有量。

最小修改：进入 `for (uint8 icon : kIconOrder)` 之前先把现有的合法图标登记进 `assigned`：
```cpp
for (uint8 icon : kIconOrder)
    if (Unit* current = TrashCcIconUnit(botAI, icon))
        if (inPack(current))
            assigned.insert(current->GetGUID());
```
循环里原来的"保留"分支不用动。

### S3 第 5 项：20 秒用的是十字图标的年龄，闸门 25 秒用的是闸门开始时间，两个钟不同步

位置：`src/Ai/Base/Value/RtiTargetValue.cpp:464-465` 对 `DungeonRunActions.cpp:1754-1763`。
`TrashCcIconAgeMs` 从该 bot 第一次看到这个图标起算；`_ccGateSinceMs` 在换条目时就起算。图标比闸门晚多久，法师放手的时刻就晚多久。20 秒 + 读条 1.5 秒 + 一个 tick，图标只要晚 3.5 秒，闸门就先以 `timeout` 打开，领队开怪时一个控制都没落地。改之前（12 秒）这个余量是 11.5 秒。第 3 项又让十字晚到变得常见，两项叠加。

最小修改（任选）：
- 等待上限同时受施法者自己图标年龄约束：`std::max(age, TrashCcIconAgeMs(botAI, role.icon)) < kSapLeadUnderWayMs`；
- 或把 `kSapLeadUnderWayMs` 降到 18000。

观测：`cc gate open: timeout icons=N held=0` 且 N ≥ 2 的次数，和 fix4 的 10 次比。

### S4 第 5 项：`SapUnderWay` 认的是"任何一个潜行的盗贼"，不是十字的执行者

位置：`RtiTargetValue.cpp:118-131`。两个盗贼、真人盗贼、或者角色被 `TrashCcRoleEnabled` 关掉时都会误判。同文件已有 `TrashCcFindCaster(bot, role)`（第 346 行，头文件里有声明），直接用它可以去掉循环：
```cpp
Player* rogue = TrashCcFindCaster(bot, *TrashCcRoleForIcon(TRASH_CC_ICON_CROSS));
return rogue && rogue->HasStealthAura() && rogue->GetDistance(sapTarget) < kSapUnderWayRange;
```
注意 `TrashCcFindCaster` 另有"离调用者 60 码内"的条件，这里是收紧，方向没问题。

### S5 第 4 项：治的是症状，10 秒冷却本身没有缩短；并且用了魔数

位置：`RtiAction.cpp:566-567`。
- 改之前冷却期间每 tick 返回 false，冷却一结束照样能潜行，区别只是这 10 秒里盗贼被跟随带着走。改之后盗贼原地站着等。**等待时间没有变短**，能不能赶上要靠第 5 项的 20 秒，两项必须一起才成立。
- 根因在上游：FINDINGS 里的序列是 `trash cc mark … cross` → `unstealth - OK`，即十字已经分了，盗贼才被脱战的 "often → unstealth" 解除潜行（`UnstealthAction::isUseful` 只在离怪"仇恨半径 + 8 码"内才拦，35–60 码外不拦）。更靠根的修法是在 `src/Ai/Class/Rogue/Action/RogueActions.cpp` 的 `UnstealthAction::isUseful` 里加一句：脱战且队伍里十字图标有目标时返回 false。这样冷却根本不会开始。
- `1784` 是对的（3.3.5 潜行只有这一级）。`SPELL_STEALTH` 是 `RogueTriggers.cpp` 的文件内常量，这里拿不到；按本文件 633 行潜行扰乱的写法用 `AI_VALUE2(uint32, "spell id", "stealth")`。

### S6 注释和小处

- `DungeonRunActions.h:93` `STOP_LEVEL_DROP` 的注释还是"path ends this far below the pack"，现在多了第二个用途（领队与怪的高差），补半句。
- `DungeonRunActions.h:198` 行尾注释的对齐和上下行不一致。
- 第 1 项的注释写"keeps its old distance"，建议写明原因的另一半：核心 `Creature.cpp:1935` 高差超过 `CREATURE_Z_ATTACK_RANGE`（3 码）加战斗距离的怪不会因靠近而开怪，所以跨层时本来就不需要往外推。

---

## 逐项核对

### 第 1 项 停步距离只在同层外推

- **来回切换**：已查，未发现。停步点那段代码只在 `distance > pullDistance` 时执行（1173 行）；进了 25 码且有视线就走 1026 行的开怪/闸门分支。`|dz|` 跨过 6 码时停步点从 20 码变 24 码，但此时两个点都在领队前方，只是多发一次移动。领队单调靠近，`dz` 不会反复穿越。
- **6 码是否合适**：合适，而且比需要的宽。吸附的真实条件在 `MovementActions.cpp:316`：`|z − bot.z| > max(6, dist2d)` 且该点没有碰撞地板。补丁的 `|dz| > 6` 是它的超集，pack 650 那种情形一定被覆盖。代价：坡度超过约 14°（24 码水平对应 6 码高差）的楼梯和坡道上，fix4 的外推全部失效。见 S6 最后一条，这个代价基本为零。
- **与三维 `reach` 的关系**：不重复也不矛盾。同层分支里 `|dz| ≤ 6` 时 `reach ≥ 25.3`，仍然会压住"仇恨半径 + 4"超过拉怪距离的情况（82 级怪仇恨 22 码，+4 = 26）。跨层分支回到 fix4 之前的 20 码，行为和基线相同。
- **闸门处的 `stopWalk()`**：仍然正确。条件是二维距离 < 仇恨半径 + 4；跨层时领队走向 20 码的点，二维距离一进 24 码就停，停在自己实际走的路上，不涉及吸附。
- **没解决的**：乌特加德城堡 pack 701 的 `no closer than 22 yd`。22 码已经在默认拉怪距离 25 码以内，这时停步点代码不执行，领队是直接朝怪走却没有视线。它可能是先被吸到下层再走不上去（那样补丁有效），也可能与停步点无关。跳项行之前有没有 `floor-guard … snapped dest` 一查便知，我没有查。

### 第 2 项 无进展窗口只累计执行时间

- `getMSTime` 回绕：`getMSTimeDiff` 自己处理；加完等于 0 时被当成"未起算"重开一个窗口，无害。真正的问题是 M1。
- `_lastRunMs` 初值 0 有保护；换条目、换地图、团灭跑尸后保留旧值，下一次 Execute 把整段间隔扣掉，合理。
- 第 161 行 `if (fighting && _stuckSinceMs)`：**保留**。它管的是"领队自己没有攻击者、每 tick 都在执行、队友还在打"的情况，这时间隔小于 3 秒，新逻辑管不到。两者互补。它同时是 M1 前提的主要来源，M1 修了就没事。
- 历史案例 run 2401/2402/2409：见 S1，不受影响。
- 全 bot 队伍的反应延迟：非战斗 `ReactDelay` 默认 100 毫秒，远小于 3 秒。

### 第 3 项 闷棍指派看距离和视线

- `caster` 是盗贼：是，`TrashCcFindCaster(bot, *role)`，十字的 role 是盗贼；`bot` 是标记者。
- 视线判据和 `TrashCcCastTarget` 用的是同一个（`AttackersValue::IsValidTarget` → `IsWithinLOSInMap`），一致。
- 不是"永久不分"：`AssignPrePull` 每 tick 重算，盗贼走进 45 码且看得见就会补分。所以误伤本来能成的闷棍的风险不大；副作用见 S2、S3。
- 45 码：可接受。潜行移速下 45 − 11 = 34 码约 7 秒，和 12 秒的让先时间相称。**要核对的数**：fix4 成功的 11 次里指派距离的最大值，日志 `trash cc mark … dist=` 里有；超过 45 的如果不止一两次，把常量放到 50。
- 不分十字之后：那只怪留在候选里，月亮/方块在各自 30 码内可以拿走，控制数量不一定减少。没有十字图标时法师不等闷棍，立刻读条，闸门很快以 `cc_ready` 或 `pack_engaged` 打开；一个图标都没有时 10 秒 `no_plan`，比原来的 25 秒超时省 15 秒。
- 观测：每场 `trash cc mark` 行数（fix4 是 4.8）、十字指派次数、`timeout` 次数。

### 第 4 项 潜行冷却时等待

- 其它放不出潜行的原因（精灵之火等）：冷却为假，仍返回 false，和改前一样，合理。战斗中走不到这里（`TrashCcCastTarget` 对十字返回空）。
- 空转上限：冷却最长 10 秒，之后要么潜行成功要么返回 false，到不了 25 秒。
- 这段等待没有 `beforePull` 和"站位隐蔽"两个条件（576-578 行注释里其它等待都有）。盗贼此时没有潜行，站着和跟随都一样可见，最多 10 秒：可接受。

### 第 5 项 变形/妖术等进行中的闷棍

- 开销：只在十字图标 12–20 秒、目标未被控且未进战斗时才调用，遍历一次队伍，可忽略。但它在触发器路径上（`GenericTriggers.cpp:780`），模块 `AGENTS.md` 写明触发器里不要无缓存地扫队伍成员；用 S4 的写法这个扫描仍在（在 `TrashCcFindCaster` 里），要往上游提时会被问到。
- 盗贼潜行站在 35 码内但已经放弃（`no-hidden-way`、`hold`）：法师白等 8 秒。fix4 之后盗贼在怪旁不再解除潜行，所以"放弃后仍判为进行中"是常态。按 fix4 的 40 次指派估：10 次不再分配，剩下约 19 次会吃到这 8 秒，28 场合计约 150 秒，**平均每场 5 秒左右，单场最坏约 30 秒**（一场 4 次指派）。可接受。
- 20 秒之后离闸门还剩 5 秒：变形和妖术读条都是 1.5 秒，够，前提是两个钟对齐（S3）。闸门先判 `cc_ready` 再判 `timeout`，同一 tick 落地不会算超时。
- 盗贼被打出潜行、死亡、掉线、不在同一地图：`SapUnderWay` 立即为假，回到 12 秒规则。已查，未发现问题。
- 团队和真人带队：走同一段代码。真人手动标十字且有盗贼潜行在旁时，bot 的羊/妖术从等 12 秒变成最多等 20 秒，可接受。

### C++ 与风格

- 能编译的依据：`std::fabs`、`GetSpellHistory()`、`CLASS_ROGUE`、`Group` 在各自文件里已有同样用法；新函数在匿名命名空间内、先于唯一调用点定义。没有实际编译。
- `codestyle-cpp.py` 通过；`clang-format --dry-run` 没有跑。
- 预先存在、不属于本补丁：`TrashCcIconAgeMs` 里的 `static std::map` 没有锁，多个地图线程并行更新时不安全。

---

## 补丁没有解决它声称要解决的问题的地方

1. 第 2 项在 M1 的时序下会自己制造一次误报。
2. 第 4 项没有缩短等待，只是让盗贼不被带走；能否闷到取决于第 5 项（见 S5）。
3. 第 1 项对 pack 701 是否有效没有证据。
4. 第 2 项和第 1 项都没有加日志，下一批只能靠"跳项没再出现"来反推生效，数不出触发次数。
