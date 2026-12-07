# VH 整本基线 · 逐场失败分析（2026-12-07 16:17–16:52，8 路）

数据：`vh_wave/vh-full-baseline/realm*/`（`events.tsv.gz`、`Playerbots.txt.gz`、`runtime.txt`、`terminal.tsv`）；
回放 `replay/`。二进制 `var/build/obj/src/server/apps/worldserver`（core 5d31ffab0 / playerbots f26850f2 /
raidtest 6545497），100 ms、`DynamicReactDelay=0`。场景 `heroic-vh-run-h5g`，
roster `heroic5gear-n5talents-v2`（防骑 1111、神牧 1112、刺杀贼 1113、火法 1114、元素萨 1115）。

## 1. 结果

| lane | 结果 | 时长 s | 死亡（时刻） |
|---|---|---|---|
| 1 | 团灭 | 265 | 盗贼58 牧师64 萨满172 法师172 萨满186 坦克265 |
| 2 | **kill（存疑，见 §1.1）** | 1046 | 0 |
| 3 | 团灭 | 350 | 盗贼330 萨满331 法师332 坦克348 萨满350 牧师350 |
| 4 | 无进展中止 | 1301 | 2 |
| 5 | 无进展中止 | 507 | 0 |
| 6 | 团灭 | 529 | 萨满58 萨满237 牧师240 盗贼445 坦克523 法师529 |
| 7 | 无进展中止 | 1228 | 0 |
| 8 | 团灭 | 919 | 法师896 萨满900 牧师902 萨满905 盗贼917 坦克919 |

### 1.1 lane 2 的 kill 不能当通关

Observatory 以 `instance->GetBossState(KillOnBossState=2)`（`DATA_CYANIGOSA`）为 DONE 判 kill。lane 2 的日志：
`kill confirmed (boss state 2 DONE)`，但同一次 attempt 里 **`boss_hp_min=100%`、`creature_engage` 86 次全部是
`Entry: 31011 Teleportation Portal (Intro)` 召唤的传送门小怪**，最后的 `combat_end` 只有 `bus end`。
即：**没有击杀任何 boss**，也没有走到 Wave 18。`instance_violet_hold.cpp` 的 `SetBossState(DATA_CYANIGOSA, DONE)`
只在 Cyanigosa 死亡时调用——所以这个 DONE 要么是 `InstanceCleanup()` 的副作用（它会把 `_waveCount` 复位，
但不应置 boss state），要么是 raidtest 侧读错。**在确认之前，本批基线是 0 杀 / 4 灭 / 3 中止**。
这个问题本身也需要修：它以"通关"的形式给出了假阳性。

## 2. 无进展中止（lane 4、5、7）——机制已闭合到动作层

三场在波次清空后停在中央 (1892.3,805.7,38.4)，场上只剩放出的牢房 boss。lane 5 的 `Playerbots.txt` 直接给出根因：

```
dungeon-run bot=… wave item=2 left: Xevozz entry=29266 at (1908.4,845.8,38.7) dist=43.3 seen=true attackable=false combat=false
dungeon-run bot=… wave item=2 left: Erekem entry=29315 … attackable=false
dungeon-run bot=… wave item=2 left: Ichoron / Lavanthor / Moragg / Zuramat … attackable=false
dungeon-run bot=… waiting for the next wave of item=2
```

- **放出来的 6 个牢房 boss 全是 `attackable=false`**：`StartBossEncounter` 只 `RemoveUnitFlag(NON_ATTACKABLE)` +
  `SetImmuneToPC(false)`——playerbots 的 `bot->IsValidAttackTarget()` 在本仓库里**不检查顶点免疫**，所以 false 来自
  `Creature::CanStartAttack` 链（`Unit::_IsValidAttackTarget` → `CanCreatureAttack` → `Creature::CanStartAttack`）：
  最后一步 `!IsWithinDistInMap(who, GetAggroRange(who) + m_CombatDist)` **必然为假**（Xevozz 77 级，骑乘 80 级，aggr
  ≈ 17 码，而队伍在 43 码外；`Erekem Guard` 只因被放到 40 码内才 `attackable=true` 而没有拉起来）。
- 于是 `NearestLivingMember()` 找不到目标 → `summoned 91` 条目"没怪" → 领队每 tick 只发
  `PUSH:pull action (default)` → `A:pull action - USELESS`（lane 5 共 175 次）→ 在集合点等下一波。
- **根本缺陷**：VH 的 boss 站立不动、不主动进战；路线的 `summoned` 条目完全依赖"可攻击"的召唤物被看见。
  当 boss 不在任何人的近距离内，流程就死锁在这里，没有看门狗（每次 tick 都"无事可做"但也不算卡住）。
- lane 2（被记为 kill 的那场）没有停在这里，是因为它的 `unit 88` 采样显示有一个 12600 血的怪（Moragg？Erekem？）
  从 (1897,805) 走到 (1926,768) 并在被接住——**boss 会走进房间时这个死锁就不发生**，所以是"boss 类型 + 位置"决定。

**结论**：无进展中止 = 牢房 boss 放出后静止在远处 + 队伍不会主动走过去打 + 没有"boss 不可攻击"的看门狗。
不是波次没开、也不是寻路错误。

## 3. 团灭

### 3.1 lane 3（Xevozz 本体战）

- 全程只承受 Xevozz（29266）与以太球（29271）的伤害，20 秒一次 volley；坦克血量 271–313 s 稳定 28894，
  319→27471、325→26277、331→20322、337→7227、348→0；330–332 s 盗贼/萨满/法师同秒死。
- 关键：**boss 站了 330 秒没死**（对照 10-07 隔离战 57–59 秒）。球合体后的 volley 伤害随时间累积，
  击杀时间被拉长 5–6 倍是直接原因。需要量"这个 lane 的输出去了哪里"（见 DESIGN 第三轮）。

### 3.2 lane 1、6、8（波次垃圾战）

| lane | 首次死亡 | 直接原因 | 之后 |
|---|---|---|---|
| 1 | 58 s 盗贼、64 s 牧师 | 盗贼吃 Azure Invader(30661) 9.7k + Spellbreaker(30662) 5.2k；牧师吃 Spellbreaker(30961) 10.6k + Invader 6.6k | 172 s 萨满+法师同秒死；184 s 起坦克 245–1338；265 s 坦克死 |
| 6 | 58 s 萨满 | Azure Captain(30666) 10.7k + Raider(30668) 4.8k | 237/240 s 萨满、牧师再死；244 s 坦克首次 <50%；445/523/529 s 盗贼、坦克、法师 |
| 8 | 896 s 法师 | 最后 30 秒 Spellbreaker(30962) 对每人 5–10k；坦克吃 Mage Slayer(30664) 13k + Spellbreaker 10k + Slayer 8.5k per 10 s | 23 秒内 5 人全灭，坦克 890–918 s 从 28894→1430 |

共同点：
1. **非坦克扛不住 3–5 只 Azure 小怪的集火**（单只 5–10k，法/牧/萨 13–17k 血量）。
2. **坦克本身能撑**（lane 6/8 在 50% 以下坚持 5–8 分钟），拐点是队伍减员后其余人扛不住。
3. **没有恢复手段**：死后无撤退/脱战复活，少一个就少一个到本波结束。

## 4. 观察层的问题

- 路线 `summoned` 永远 repeat，`route_progress` 在 VH 永远是 `along=84`，不能当进度用；无进展判据靠内容信号（正确）。
- 事件表 `actor_entry`（攻击者生物 entry）在部分行里串位（同一列既出现坦克职业技能 id 又出现生物 entry）；
  本报告伤害来源全部按 `source_guid` + creature 名对表。
- **`KillOnBossState` 的 DONE 需要一个独立确认**（见 §1.1），否则以后还会出现"假通关"。

## 5. 下一步

1. 先修/查 §1.1 的假 kill（不影响 VH 原因分析，但影响以后所有整本批次的可信度）。
2. DESIGN 第一轮：`StartBossEncounter` 让 boss 到达后给最近队员加威胁（令其主动进战），并给"boss 不可攻击且
   队伍脱战"加看门狗（例如 60 s 内无人可打则领队走向 boss 的最终位置）。
3. 第二轮：AoE 集火（玩家打法）与脱战复活。
4. 第三轮：Xevozz 输出量。

## 文件

- 每场 `terminal.tsv`、`events.tsv.gz`、`Playerbots.txt.gz` 在 `vh_wave/vh-full-baseline/realm*/`。
- 回放：`replay/realm4.html`、`realm6-529s.html`、`realm8-919s.html`。
