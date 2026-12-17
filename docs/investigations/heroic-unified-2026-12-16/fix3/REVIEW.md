# fix3.patch 独立审查 · 2026-12-17

审查对象：`mod-playerbots` 分支 `heroic-regress-2026-12-16`，HEAD `5012bcc6` 之上的未提交改动（9 个文件；与 `fix3.patch` 逐字一致，已 `diff` 核对）。
方式：只读源码和核心，没有编译，没有跑服。`apps/codestyle/codestyle-cpp.py` 全部通过，`git diff --check` 干净。
下面的行号是打过补丁的工作区行号；路径相对 `modules/mod-playerbots/`，核心路径以 `core:` 开头。

## 结论

- **必须改 2 条**（M1、M2）。两条都是"补丁没有做到它声称的事"或"在别的副本明显做错"，各自改一两行。
- **建议改 8 条**（S1–S8）。
- **可接受的风险 5 条**（R1–R5），每条给了观测办法。
- 没有发现崩溃、空指针、悬垂指针或永久卡死的路径。

| 编号 | 位置 | 一句话 |
|---|---|---|
| M1 | `src/Ai/Base/Strategy/DungeonRunStrategy.cpp:30` | 开怪前上过控制的法师、萨满、牧师已经"在战斗"，从第一个出口直接放行，第 3 项对有控制链的怪组基本无效 |
| M2 | `src/Ai/Class/Paladin/PaladinTriggers.cpp:86-94` | `tank swarmed` 把非精英小怪也数进去，僵尸、虫群、骷髅、蛇都会烧掉圣佑术并挂 2 分钟自律 |

---

## 必须改

### M1　拉怪禁火被"自己已在战斗"整个绕过

`PullHoldsFire` 第一句是 `if (bot->IsInCombat()) return false;`（`DungeonRunStrategy.cpp:30`）。

控制链在开怪**之前**施放。变形术、妖术、束缚亡灵一落地，施法者就进了战斗：

- `src/Ai/Base/Actions/RtiAction.cpp:351` 的注释原文是 "Sheep puts its caster in combat before the loose pack enters attackers"。
- `src/Ai/Base/Value/RtiTargetValue.cpp:496-498` 记的是同一件事（乌特加德城堡 run 1902、1904，法师被羊拖在战斗里几分钟）。
- 只有闷棍不进战斗。

所以三只以上的怪组（控制链启用的条件，`RtiTargetValue.cpp:108`）里，法师、萨满、束缚亡灵时的牧师在坦克出手那一刻 `IsInCombat()` 已经为真。`PullHoldsFire` 返回 false，`CanAssistTarget` 返回 true，他们和改之前一样在出手点开火。被拦住的只剩盗贼，以及这一组没轮到上控制的人。

补丁注释里点名的那次死亡是古达克的萨满。古达克的怪是巨魔和野兽，正是妖术能落的类型，那一场萨满很可能就是从这个出口走掉的。**跑批前可以先用现有数据核对**：72 次里属于这个形状的 29 次，逐次看受害者在这次拉怪前有没有放过控制（日志 `trash cc mark: … -> moon/square/triangle … for <名字>`）。放过的那些，这个补丁不会修。

最小修改：把出口换成"有没被控住的怪正在打我"。`RtiTargetValue.h` 这个文件已经包含。

```cpp
// 只因自己的羊/妖术进战斗的人照样拦；真被怪打的人放行
for (Unit* attacker : bot->getAttackers())
    if (attacker->IsAlive() && !TrashCcIncapacitated(attacker, bot))
        return false;
```

依据：被变形的怪不会有受害者（`core:src/server/game/Entities/Unit/Unit.cpp:7181-7184`，变形中的生物 `Attack()` 直接返回 false），所以羊不在法师的 `getAttackers()` 里。被妖术或束缚的怪仍把施法者当受害者（`SetConfused/SetStunned` 只清 target 字段，不调 `AttackStop`，`Unit.cpp:14135-14313`），要靠 `TrashCcIncapacitated` 排除。

改完以后要知道的连带（见 R4）：这些人在战斗里且 `attackers` 非空，`HasFight()` 为真，会被引擎同步切到战斗引擎（`src/Bot/PlayerbotAI.cpp:2038-2047`）。战斗引擎里没有跟随，他们会站在出手点等拉怪结束，不会跟坦克回撤。开火的**时刻**对了，**位置**仍然离坦克 20–48 码。

### M2　`tank swarmed` 不分精英和小怪

`TankSwarmedTrigger::IsActive`（`PaladinTriggers.cpp:86-94`）只数"受害者是我、活着"的单位，四只就触发。用核心基础库 `core:data/sql/base/db_world/creature_template.sql` 查了下面几种，英雄难度条目的 `rank` 全是 0（非精英）：

| 副本 | 怪 | 条目 |
|---|---|---|
| 净化斯坦索姆 | Risen Zombie | 27737 |
| 安卡赫特 纳多克斯 | Ahn'kahar Swarmer | 30178 |
| 乌特加德城堡 凯雷塞斯 | Vrykul Skeleton | 23970 |
| 古达克 斯拉德兰 | Slad'ran Constrictor / Viper | 29713 / 29680 |
| 达克萨隆 诺沃斯 | Fetid Troll Corpse / Risen Shadowcaster | 27598 / 27600 |
| 艾卓-尼鲁布 阿努巴拉克 | Anub'ar Darter | 29213 |
| 闪电大厅 沃尔坎 | Slag | 28585 |

这些怪四只一起上身是常态，每只伤害很低。新触发器会在它们身上用掉圣佑术，并带 2 分钟自律。之后发生三件事：

1. 通用的 25% 兜底没有了。`GenericPaladinStrategy.cpp:25-26` 的 `critical health` 是圣盾术（坦克有队友时不可用，`PaladinActions.cpp:419-430`，退到圣佑术）和对自己的圣疗。圣佑术在冷却，圣疗被自律挡住（`core:src/server/scripts/Spells/spell_paladin.cpp:1081-1087`）。
2. 阿努巴拉克的 `anub'arak pound tank`（`src/Ai/Dungeon/AN/ANStrategy.cpp:61`，践踏读条且破甲 ≥3 层时开圣佑术）大概率正好在冷却：潜地阶段飞虫成对刷出，四只上身就触发。
3. 净化斯坦索姆整本到处是僵尸，每个 boss 前两三分钟内几乎必有一次四只僵尸上身。

这和 `TankPaladinStrategy.cpp:198-202` 那段注释记下的教训是同一件事（坦克不开复仇之怒，就是因为 30 秒自律让加尔弗罗斯特战里坦克在 25% 以下 12 秒没有任何减伤）。这次是 2 分钟。

最小修改：只数精英，顺手只数已到身边的。

```cpp
bool TankSwarmedTrigger::IsActive()
{
    uint32 onMe = 0;
    for (Unit* unit : bot->getAttackers())  // 受害者是我的单位，不用拷 "attackers"
        if (Creature* creature = unit->ToCreature())
            if (creature->IsAlive() && creature->isElite() && creature->IsWithinMeleeRange(bot) && ++onMe >= 4)
                return true;
    return false;
}
```

改完后阿努巴拉克战里守卫和毒师是精英、飞虫不是，四只精英同时上身基本不会出现。**跑批前仍建议**在已有的艾卓-尼鲁布数据里数一次"boss 战中 ≥4 只精英的受害者是坦克"的次数。不为零的话，再在 `src/Ai/Dungeon/AN/` 加一条乘数：阿努巴拉克在场时把 `divine protection` 清零，除非 `anub'arak pound tank` 成立。那是副本层的事，不必进共享层。

---

## 逐条回答

### 1. `CanAssistTarget` 的调用点与挡住的路径

调用点共四处（`grep -rn CanAssistTarget src`）：

| 调用点 | 新条件下的行为 |
|---|---|
| `AttackAction.cpp:172` | 被拦的 bot `Attack()` 返回 false，动作失败，引擎继续下一个动作，不吃 tick。它留在非战斗引擎里继续跟随。 |
| `GenericSpellActions.cpp:257` `CanStartAttack` | 威胁类型为 None 的动作不拦。`TrashCcCastAction`（`RtiAction.h:72`）、`TrashCcSapAction`（`RtiAction.h:110`）、`CastCrowdControlSpellAction`、`CastSnareSpellAction`、`CastProtectSpellAction`（`GenericSpellActions.h:402-439`）都是 None，闷棍另有显式放行（`:261`）。**控制链首控、补控不会被挡。** 打断、进攻驱散、惩击、神圣之火走默认的 Single（`GenericSpellActions.h:29`），在"自己不在战斗"时被挡。治疗加一口血就进战斗，随即放行，和改之前一样。 |
| `InvalidTargetValue.cpp:41` | 只在 `!bot->IsInCombat()` 时生效。被拦的 bot 若拿着目标，判无效，`drop target` 把它送回非战斗引擎（不在战斗时没有同 tick 接管），不形成循环。 |
| `PlayerbotAI.cpp:616` 停魔杖 | 只影响"不在战斗却还在自动射击"的瞬间，无害。 |

`HasPullStarted()` 会不会一直为真：

- `pullStartTime` 只在 `OnPullEnded()` 清零（`PullStrategy.cpp:170-176`），由领队自己的 `pull end` 触发器驱动。战斗和非战斗引擎都挂着 `pull`（`AiFactory.cpp:390、565`），两边都会判。
- 领队死亡：死亡引擎不判 `pull end`，`pullStartTime` 留着。`PullHoldsFire` 有 `leader->IsAlive()` 兜住；复活后第一个 tick 以 `gone` 结束（死亡时目标已清，`PlayerbotAI.cpp:2009`）。**已查，未发现问题。**
- 领队掉线或换图：`ObjectAccessor::GetPlayer(*bot, …)` 只找同地图，返回空，不拦。**已查，未发现问题。**
- 真人队长：`GET_PLAYERBOT_AI(leader)` 为空，不拦。`dungeon run` 只由 raidtest（`mod-raidtest/src/Orchestrator/AttemptRunner.cpp:1530`）或手动命令加上，`AiFactory` 不加。**真人带队和普通团队副本不受 `CanAssistTarget` 这半边影响。**
- 领队被控、被魅惑时引擎是否还在判触发器，我没有逐行确认。15 秒上限靠领队自己的 tick 才生效，见 S2。

**S1（建议改）拉怪目标还没进战斗时也在拦。** `PullHoldsFire` 的条件是"目标的受害者为空或是领队"，不问这只怪是不是这次拉来的。坦克走向出手位的几秒里（`reach pull`）被巡逻怪打上：巡逻怪的受害者是领队，不在战斗的队员全被拦。坦克自己的动作又被 `PullMultiplier` 清零（`PullStrategy.cpp:180-202`），于是最多 15 秒没有任何人打这只巡逻怪。改之前队员会打它。修改是一个条件：

```cpp
Unit* pulled = pull->GetTarget();
if (!pulled || !pulled->IsInCombat())
    return false;  // 这次拉怪还没打出去，打在领队身上的不是它拉来的
```

**S2（建议改）给 `PullHoldsFire` 自带墙钟上限。** 加 `time(nullptr) - pull->GetPullStartTime() < PullStrategy::GetMaxPullTime()`。领队 AI 因任何原因没 tick 时，队员不会被一直拦着。

### 2. "不在战斗就继续跟随"是否成立

- 对**不在战斗**的队员成立。引擎同步只在 `bot->IsInCombat()` 时把人切进战斗引擎（`PlayerbotAI.cpp:2038`，`HasFight()` 第一句），不在战斗的人留在非战斗引擎跟随。回撤时怪群会从他们中间穿过；已在战斗的怪不会因距离再拉人，这一点和改之前一样。
- 对**已在战斗**的队员不成立，见 M1 和 R4。
- 宠物：`PullStartAction` 只把拉怪者自己的宠物设成被动（`PullActions.cpp:147-155`）。队员宠物在防御姿态不先手；宠物被范围伤害打到会把主人拉进战斗，随后放行。当前阵容没有常驻宠物。**已查，未发现问题。**
- 团队副本里有人带 `dungeon run`：只有手动加。没有路线文件时触发器不亮，但 `HasStrategy` 为真；此时对该队长用聊天命令 `pull`，全团不在战斗的人会等到拉怪结束。语义一致。可接受。
- 连续拉怪：领队只在"自己不在战斗或 `attackers` 为空"时才推进（`DungeonRunActions.cpp:50-51`），`GroupReady` 又在任何队员"在战斗且有怪打他"时等待（`:1961`）。上一组的怪在打**队员**时，它的受害者是队员，不拦。它在打**领队**但领队看不见它（`attackers` 按视线过滤）时会拦，最多 15 秒；S1 的修改一并消掉。

### 3. `teammate-hit`

`getAttackers()` 的含义：`m_attackers` 是所有"当前受害者是我"的单位集合，只在 `Unit::Attack()` 和 `AttackStop()` 里增删（`core:Unit.h:2246-2247`，`Unit.cpp:7241-7244、7323`）。不限近战：施法怪走 `AttackStartCaster`，也在里面。补丁再用 `IsCreature && IsWithinMeleeRange` 过滤，结果是：

| 单位 | 算不算 |
|---|---|
| 贴身的近战怪、贴身的施法怪、敌方 NPC 的宠物 | 算 |
| 被魅惑的队友（玩家） | 不算，不是 Creature |
| 图腾 | 不算，图腾不调 `Attack()` |
| 怪在打队友的宠物 | **不算**，只遍历了队员本人。拉怪锁继续，宠物自己扛。可接受。 |
| 贴在队员身边、被妖术/束缚/昏迷/定身的怪 | **算**。被控不清受害者（见 M1 的依据）。 |

**S3（建议改）还没射出第一下就结束，会形成"发起、下一 tick 结束"的循环。** `RequestPull` 当场设置 `pullStartTime`（`PullStrategy.cpp:163`），`pull end`（107）比 `pull start`（106）先执行。`teammate-hit` 成立时这次拉怪一枪没放就没了。每次 `Pull()` 之前 `_pullAttempts[index]` 加一（`DungeonRunActions.cpp:1051-1052`），到 20 这一项被放弃（`ItemOpen`，`:2259-2260`）。

- 平时不会发生：`GroupReady` 先拦住了"有队员在挨打"。
- 路线层**明知有人挨打仍决定拉**的三条路会撞上：`pass` 段（闪电大厅 420–575 的 Slag，`data/dungeon-routes/602-halls-of-lightning.route:162`）、波次等待超时（`WAVE_WAIT_MS`，紫罗兰监狱）、`MemberHeldNotFighting`（45 秒）。
- 多数情况坦克下一 tick 用 `tank assist` 去打队友身上的怪，每只怪只耗一次尝试，结果反而好。
- 坦克**看不见**那只怪时（不在它的 `attackers` 里）才是真循环：约 3 个 tick 耗一次尝试，约 6 秒耗光 20 次。这一项被跳过，boss 项也一样会被跳。波次项不会被放弃，会一直转到那只怪离开。
- 同一个函数的注释里已经记过两次"拉怪在发起的那一 tick 就结束"（Urom 90 秒、Zuramat 从没被拉到，`PullTriggers.cpp:118-119、133-134`）。

最小修改（`PullTriggers.cpp:94` 和 `:53`）：

```cpp
if (target->IsInCombat() && MobInMeleeOfTeammate(bot))  // 打出去之后才算
    return end("teammate-hit");
```
```cpp
if (attacker->IsCreature() && attacker->IsAlive() && attacker->IsWithinMeleeRange(member) &&
    !TrashCcIncapacitated(attacker, bot))               // 被控住的不算在打人
```

代价：出手前队友被巡逻怪打上时，坦克会先把这一枪打出去再转身，晚一两秒。补丁要解决的 15 次嘲讽被清零都发生在出手之后，不受影响。

观测：`pull end … reason=teammate-hit engaged_ms=0` 的行数，以及紧跟其后的 `skip item`。前者连续出现三次以上就是这个循环。

**S4（建议改）跨地图实例读容器。** `MobInMeleeOfTeammate` 用 `GetMapId()` 判同图（`PullTriggers.cpp:48`），然后遍历 `member->getAttackers()`。同一 mapId 的不同实例在不同地图线程上，遍历别的线程正在改的 `unordered_set` 会崩。副本里一个队共用一个实例，实际很难撞上，现有代码也有同样写法（`DungeonRunActions.cpp:1946`）；但新代码可以直接写对：换成 `member->IsInMap(bot)`，`CastDivineShieldAction` 就是这么写的（`PaladinActions.cpp:426`）。

对真人带队的影响：聊天命令 `pull` 也走这条触发器。任何非坦克队友正被贴身打时，`pull` 会在出手前被静默取消。S3 的 `target->IsInCombat()` 一并解决。

开销：遍历队伍成员是 `.agents/docs/cpp-playerbots.md` 明文不让触发器做的事。这里前面有 `HasPullStarted()` 早返回，只在拉怪进行的十几秒内执行，有界。可接受，但 `PullTriggers.cpp:38` 那行注释应写明这是例外。

### 4. `tank swarmed`

- 取值开销：`attackers` 缓存 1 秒（`AttackersValue.h:21`）。`AI_VALUE(GuidVector, …)` 每 tick 拷一份向量再逐个 `GetUnit`，上界是全队仇恨表里的单位数。和矿坑的 `TankDefensiveTrigger`（`PoSTriggers.cpp:218-229`）同一写法，那个只在矿坑跑，这个对所有防骑每 tick 都跑。M2 的写法改用 `bot->getAttackers()`，不拷贝，上界是打我的怪数。
- 冷却或自律时会不会挤掉别的动作：不会。`CanCastSpell` 走 `Spell::CheckCast`，自律返回 `SPELL_FAILED_TARGET_AURASTATE`，落到 default 返回 false（`PlayerbotAI.cpp:3987-4016`）。`isPossible()` 为 false 的动作被跳过，循环继续取下一个（`src/Bot/Engine/Engine.cpp:186-251`），不吃 tick。**已查，未发现问题。**
- 和拉怪的关系：拉怪进行中 `PullMultiplier` 把它清零（动作名不在白名单，`PullStrategy.cpp:189-201`）。整本通关里它在拉怪结束那一 tick 才亮，时机是对的。
- 非拉怪场合（真人带队坦克冲进去、boss 召唤的小怪从远处跑来、矿坑伏击）：触发条件只看"受害者是我"，怪一仇恨上就满足，哪怕还在 40 码外。12 秒的墙会有几秒空放。M2 的写法里加了 `IsWithinMeleeRange`，一并解决。
- 重名：`tank swarmed` 只在 `PaladinAiObjectContext.cpp:153` 注册，全仓库 grep 没有别的同名触发器、动作或策略。**已查，未发现问题。**
- 非防护天赋误触发：触发器只挂在 `TankPaladinStrategy`（`AiFactory.cpp:390` 的 `prot`）。惩戒和神圣不会带，除非玩家手动加坦克策略。**已查，未发现问题。**
- 野外随机 bot、战场里的防骑也会触发，属于无害。

**S5（建议改）92 的相关性让第一个公共冷却给了圣佑术。** 拉怪结束那一 tick 正是第 3 项放队员开火的时刻。坦克此时对散怪只有复仇者之盾打到的三只有仇恨，奉献（52）被推后一个公共冷却。圣佑术在 3.3.5a 占不占公共冷却，我没有查 `Spell.dbc`（记忆里是占的），请核对 `StartRecoveryTime`。占的话，观测"拉怪结束到第一次奉献"的间隔和散怪第一个非坦克受害者（见 R1）。变差就把这一条降到奉献之后（51），代价是墙晚 1.5 秒。

哪些战斗里圣佑术或圣疗该留着：

| 位置 | 用法 | 受影响吗 |
|---|---|---|
| `Dungeon/AN/ANStrategy.cpp:61` | 践踏读条时开圣佑术 | 是，见 M2 |
| `Dungeon/PoS/PoSStrategy.cpp:89` `pos tank defensive` | 三只以上且低于 60% | 被新触发器提前覆盖。四只时新的先开；恰好三只时旧的仍在。验证后数旧的还触发几次，不触发就删。 |
| `GenericPaladinStrategy.cpp:25-26` | 25% 以下圣盾术（退到圣佑术）、对自己圣疗 | 是，自律期间两个都没有。见 R2。 |
| `Raid/TK/TKActions.cpp:634-635`、`Raid/ICC/Action/ICCActions_BQL.cpp:530` | 把圣盾术、圣佑术当机制减伤 | 只有带 `TankPaladinStrategy` 的防骑受影响，且之前 2 分钟内要有四只上身。可接受。 |
| `Raid/BT`、`Raid/Hyjal`、`Raid/SSC` | 圣盾术清减益或穿火 | 同上。海加尔山全程小怪波次，防骑坦克的自律会常驻。可接受，团队副本没有数据。 |

岩石大厅的 Tribunal 是长事件，每波四只以上精英。改之前圣佑术留到 25% 才开，改之后第一波就开，后段是否转好要看冷却（见 R2）。

### 5. 痛苦压制的门

- 法术号：圣佑术 498、盾墙 871、冰封之韧 48792，都是 3.3.5a 的唯一等级。**已查，正确。**
- 没覆盖的：熊坦的树皮术 22812、生存本能 61336，血 DK 的吸血鬼之血 55233、反魔法护罩。它们比不上"墙"，漏掉可以接受。另一位牧师的守护之魂 47788、牺牲之手 6940 也不在列，只在团队副本有意义。
- 25–45% 且带着圣佑术时不给痛苦压制：按计划里的爆发中位数（2 秒 12k，减半后 6k，约 15% 血量），从 26% 到 25% 放行后还有约 3 秒。**合理。**
- 被这条门破坏的机制读条：没有。冠军的试炼的标记保护走自己的动作 `toc protect marked`（`TOCActions.h:113`），矿坑的冰封走 `PoSTriggers.cpp:166-169`，都不经过这个触发器。**已查，未发现问题。**
- 另两条痛苦压制触发器（`DiscPriestStrategy.cpp:116-130`）：`critical health → pain suppression` 是给牧师自己；`protect party member → pain suppression on party` 的取值显式排除坦克（`src/Ai/Base/Value/PartyMemberToHeal.cpp:241-242`）。两条都不会绕过这道门去给坦克。它们和主坦克那条抢同一个冷却，这是原有行为。**已查，未发现问题。**
- 魔数：`{498u, 871u, 48792u}` 按 `.agents/docs/cpp-playerbots.md` 应是带 `SPELL_` 前缀的 `constexpr`。归入 S8。

### 6. `InvalidTargetValue` 与 `DropTargetAction`

`IsPolymorphed()` 的确切定义（`core:Unit.cpp:12848-12859`、`SpellInfo.cpp:2164-2165`）：当前变形光环来自法师家族、`SpellFamilyFlags[0] & 0x1000000` 且效果 0 是 `MOD_CONFUSE` 的法术。只有法师的变形术一族算。妖术、闷棍、束缚、怪物自己的变身都不算。所以"怪给自己上变形类光环"不会误中。

| 情形 | 结果 |
|---|---|
| 真人队长把骷髅标在羊上 | bot 会打破它。骷髅的通行语义就是"现在打这只"。可接受，见 R3。 |
| 被变形的是被精神控制的队友 | 紧跟着的 `IsCharmed() && IsPlayer()` 子句仍判无效（`InvalidTargetValue.cpp:47-48`）。**已查，未发现问题。** |
| 团队副本脚本 | 风暴要塞用变形术打断 Crimson Hand Centurion（`Raid/TK/TKActions.cpp:88-99`），打破正是想要的。安其拉对被魅惑玩家用变形（`Raid/Aq40/Aq40Actions.cpp:105`），由上一行兜住。**已查，未发现问题。** |
| 通用 `cc` 策略的法师羊了骷髅 | `CcTargetValue.cpp:36` 只排除法师自己的当前目标，不排除骷髅。法师的当前目标通常就是骷髅，所以很少发生。可接受。 |

**S6（建议改）骷髅可能在还有散怪活着时就落到羊上，现在的后果变成"提前破控"。** `AdvanceKillOrder`（`RtiAction.cpp:316-398`）第一步从**坦克的** `attackers` 里找没被控的怪。这个取值按坦克视线过滤（`AttackersValue::IsValidTarget`），又缓存 1 秒。散怪在拐角后面打治疗、或刚加进来还没进缓存时，第一步找不到，落到第三步"只剩被控的"，骷髅挪到羊上。

- 改之前：全队对着羊空转（就是这次要修的症状），羊还在。
- 改之后：全队把羊打醒，场上多一只怪，而那只散怪还在打治疗。

计划里引用的达克萨隆那次，两人死在 Shadow Void 里。如果当时施放它的怪还活着，那一场就是这个形状，根因在骷髅标错，不在判无效。**请核对那一场骷髅挪到羊上的时刻还有几只没被控的怪活着。** 修法在 `AdvanceKillOrder` 第三步前加一个不依赖坦克视线的检查（例如任一队员的 `getAttackers()` 里有没被控的活怪就不放），不在本补丁范围内，但后果是本补丁改出来的。

打破之后仇恨在谁身上：羊的仇恨表里只有法师（零仇恨）和打破它的人。坦克同样把骷髅当目标（坦克的 `InvalidTargetValue` 是同一份代码，改之前坦克也在空转），会一起上。先出手的多半是远程输出，怪先去找他，靠 `party member melee aggro → righteous defense on party`（55）接回。计划的风险一节已经写了，同意。

`next != target` 之后是否变成两 tick 周期：**是，对所有仍然"选得出来却判无效"的情形。**

- 甲 tick（当前目标为空）：`invalid target` 触发器对空目标也为真（`InvalidTargetValue.cpp:53` 的 `return !target`），但 `DropTargetAction::isUseful()` 在有战斗时为 false（`ChooseTargetActions.cpp:57-64`），不执行。这一 tick 空出来，`dps assist`（50）把同一只拿回。
- 乙 tick：判无效，`drop target`（99）。

对治疗职业：治疗相关性是 10–36（`ACTION_LIGHT_HEAL` 到 `ACTION_CRITICAL_HEAL + 6`，`DiscPriestStrategy.cpp:55-81`），低于 `dps assist` 的 50。甲 tick 仍被 `dps assist` 拿走，**治疗照样一口都加不上**。能挤进甲 tick 的只有 90 以上的动作：躲圈（90）、痛苦压制（92）。比改之前好一半，但没有根治。

仍然存在的分歧（补丁只消掉了"骷髅加变形"这一个）：

1. 目标被恐惧。`InvalidTargetValue.cpp:49` 的 `HasFearAura()` 判无效，`attackers` 不过滤恐惧（`AttackersValue.cpp:125-130`）。牧师一个心灵尖啸，全队对被恐惧的骷髅空转到恐惧结束。
2. `prioritized targets` 里的目标被变形但不是骷髅。
3. 骷髅刚出视线、刚变成不可选中：`attackers` 缓存 1 秒，最多空转 1 秒。

**S7（建议改）新日志行补一列。** `kept off` 只打了 `polymorphed` 和 `los`。两列都正常时分不出是不是恐惧，加一列 `fear={}`（`target->HasFearAura()`）。这一批的日志就能回答"36 场里还有多少不是羊"。根治要让选目标和判无效用同一个判据，下一轮再做。

日志会不会刷屏：每个处于分歧状态的 bot 每两个 tick 一行，100 ms tick 下每秒 5 行，只在分歧期间。`LOG_DEBUG` 的参数只在该级别打开时才求值，`IsWithinLOSInMap` 不会白算。作为这一批的诊断可以接受；往上游提交前删掉，或挂到 `LogInGroupOnly` 后面。

### 7. C++ 正确性

- 空指针：`PullHoldsFire` 里 `group` 由调用方 `:54` 的 `!bot->GetGroup()` 保证非空；`leader`、`leaderAI`、`pull` 都判了空；`target` 由 `:50` 保证。`MobInMeleeOfTeammate` 判了 `group` 和 `member`。`DropTargetAction` 的日志分支里 `next == target` 且 `next` 非空，所以 `target` 非空。**已查，未发现问题。**
- 悬垂指针：`target` 在 `Execute` 开头由 `current target` 取值按 GUID 解析，同一 tick 内不会被销毁；中间的 `AttackStop()`、`SetSelection()` 不删对象。**已查，未发现问题。**
- 线程：`ObjectAccessor::GetPlayer(*bot, guid)` 只返回同一 Map 对象里的玩家，读领队的策略对象在同一地图线程。`MobInMeleeOfTeammate` 用的是 `GetMapId()`，见 S4。
- 头文件：三处新增的 `#include` 都需要也都够。
- 注册与接线：`creators["tank swarmed"]`、工厂函数、`TriggerNode("tank swarmed", …)`、`NextAction("divine protection")`（已有，`PaladinAiObjectContext.cpp:265`）四处对得上。
- 规范："共享代码不按策略名分支"：`HasStrategy("dungeon run")` 写在策略自己的文件里，文档允许。

**S8（建议改，琐碎）**

- `PaladinTriggers.h:211-212`：新类插在了旧注释 `// 队友身上贴着近战小怪…` 和它说明的 `PartyMemberMeleeAggroTrigger` 之间，那行注释现在悬在新类头上。挪回去。
- `InvalidTargetValue.cpp:22` 的 `GetTargetIcon(7)`：用 `RtiTargetValue::skullIndex` 或 `TRASH_CC_ICON_SKULL`。
- `PriestTriggers.cpp:57` 的三个法术号：见第 5 条。
- `clang-format --dry-run`：`DungeonRunStrategy.cpp` 新增 2 处告警（`:36` 那个 `if` 的折行），`TankPaladinStrategy.cpp` 新增 2 处（`:189`）。其余文件告警数与 HEAD 相同。

### 8. 补丁没有解决它声称要解决的地方

1. **第 3 项对上过控制的人无效**（M1）。这是最大的一处。
2. **第 3 项只把"第一个产生仇恨的人"从输出换成了治疗**（R1）。散怪转向队员的根因是它们对坦克零仇恨（复仇者之盾只打三只）。输出停手后，回撤途中唯一产生仇恨的是治疗给坦克的那一口，治疗仇恨平分给所有在打坦克的怪，零仇恨的散怪会一起转向治疗。四只以上的怪组才有散怪。
3. **第 2 项不覆盖计划里那次团灭的第二轮。** 圣佑术 12 秒，第二轮在 13 秒后，圣佑术自己盖不到。真正起作用的是痛苦压制被留到了后面。验证时看的应该是"第二轮时痛苦压制还在不在"，不是圣佑术的次数。
4. **第 1 项只消掉一个分歧**，其余分歧从每 tick 空转变成隔 tick 空转，治疗仍加不上血（第 6 条）。
5. **第 1 项可能把"骷髅标错"的后果从空转变成提前破控**（S6）。

---

## 可接受的风险与观测办法

| 编号 | 风险 | 怎么观测 |
|---|---|---|
| R1 | 回撤途中散怪第一个转向的人变成治疗 | 每次拉怪里，受害者第一次变成非坦克时那个人是谁；`reason=teammate-hit` 时被打的是谁。牧师占比明显高于基线就要处理。 |
| R2 | 自律常驻：25% 兜底和对自己的圣疗在小怪之后 2–3 分钟内都没有 | 计划里已有"坦克死亡数、跌破 25% 次数不能升"。再加一条：**boss 战中**坦克低于 25% 且圣佑术在冷却的次数，按小怪和 boss 分开数坦克死亡。岩石大厅 Tribunal 单独看圣佑术的时间点和死亡时间点。 |
| R3 | 真人把骷髅留在羊上，bot 立刻打破 | 没有数据。真人实机时留意一次即可。 |
| R4 | 按 M1 修改后，已在战斗的法师和萨满停在出手点等拉怪结束，不跟坦克回撤 | `pullctx.py` 的"拉怪回撤、队员在出手点"仍会数到他们，但开火时刻应晚于 `pull end`。两个量分开报：开火早于 `pull end` 的次数应为 0；`pull end` 时队员离坦克的距离。 |
| R5 | boss 也走 `Pull()`，不拉全队进战斗的 boss 会让输出晚 3–15 秒 | 每场耗时；以 `cap` 结束的拉怪次数（计划里已有）。 |

## 没有核对的

- 没有编译，没有跑服；所有结论来自读代码和核心基础库的 SQL。本机实际世界库里的 `rank` 可能与基础库不同。
- 圣佑术是否占公共冷却、防骑天赋有没有点 Sacred Duty（决定冷却是 2 分钟还是 3 分钟），没有查 DBC 和天赋模板。
- 领队被魅惑或昏迷时引擎是否还在判触发器，没有逐行确认（S2 的墙钟上限就是为这个留的）。
- 被妖术的怪是否会跑到萨满身边，是按"妖术只是沉默加缴械、不禁移动"推断的，没有回放佐证。
- M1 里"那 29 次有多少是上过控制的人"需要用现有数据数一次，我没有数。
