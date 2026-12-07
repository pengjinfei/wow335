# VH · Xevozz 冒烟：当前二进制下隔离/提前放出 Xevozz（2026-12-07）

## 结论（2026-12-07 15:25 修订：列位存疑，只剩第 3 条与击杀速度）

1. ~~在 hero 下，Xevozz 对同一目标的混合法术伤害远高于 10-07 记录的 0–9k**：单次伤害 7.3k（约 20 秒，开战后）、
   8.8k（约 40 秒），和"整本 18–21k"同量级。因此"整本里球先合体导致弹幕 18–21k、隔离 0–9k"这个二分**站不住**：
   差距不来自"整本 vs 隔离"，而是**打得够不够快**——两场都在 45–52 秒击杀。
2. **开战 20 秒后非坦克大量掉血、42 秒起坦克每 5 秒掉 5–7k**：伤害归属不清（见上表），机制上**没有找到**能
   持续对全队造成伤害的 Xevozz 技能（弹幕是离散的 AOE，Buffet 是单体）。要查清得在核心/raidtest 加法术或光环
   trace（需要编译），或直接读 `boss_xevozz.cpp` 的 Buffet 脚本与 DBC 54226 的触发。
3. 隔离场景的构建方式与此前认识一致：instance 直接 `SpawnCreature`，**不用 Spawn 法术**（核心对
   `SPELL_EFFECT_SPAWN` 是空实现），所以 raidtest 不用改。

## 用的什么

- 二进制 `var/build/obj/src/server/apps/worldserver`（RELEASE 构建，2026-12-07 14:19；core 5d31ffab0、playerbots
  f26850f2、raidtest 6545497 工作树干净）。运行配置按测试环境默认：`DynamicReactDelay=0`、
  `CombatReactDelayWithoutMaster=100`、`AutoAvoidAoeWithoutMaster=1`。
- 场景 `heroic-vh-xevozz-h5g`（fixture 持久数据槽 1 = XEVOZZ，zone 内 DoAction 3 放出，pull 开战），roster
  heroic5gear-n5talents-v2（ilvl 200）：Nfive-Tank（防骑）、Nfive-Heal、Nfive-Rogue、Nfive-Mage、Nfive-Shaman。
- 车道 2（端口 45001、`acore_characters2`），trace 配置只在本次运行的副本里，跑完删除。

| 目录 | 场次 | 结果 | 用时 | 死亡 |
|---|---|---|---|---|
| `smoke-xevozz-A` | 1 | kill | 49.2 s | 1（法师，37.4 s，秒杀） |
| `smoke-xevozz-B` | 1 | wipe（4 人 37.9 s 同 tick，坦克 47.8 s） | 44.9 s | 5 |
| A/B 第 2 场 | | aborted：`pull failed (boss missing during pull retry)` | | 场景夹具只放一次，第二场没有 boss（原先约定 attempt 间隔里 boss 应重生，但 `StartBossEncounter` 只在 `_waveCount==6` 放 FIRST_BOSS，下一场 `_waveCount` 已是 0 → DoAction 3 放 SECOND_BOSS/BOSS 不存在） |

4 场里 2 场把 boss 打到 45–52 秒；对照 10-07 隔离战 4/5（57–59 秒），**击杀速度没有变慢**。

## 需要重测的观察（2026-12-07 15:20 追加）

同一次冒烟工具跑的 `heroic-vh-cyanigosa-h5g`（1/1 击杀、47.7 秒、0 死）暴露出**同一枚坦克在**伤害事件里的
`actor_entry` 列不是施法怪物，而是**受击者的职业技能 id**（例如防骑的审判 53595、奉献 48819、格挡 61411）。
按列位读事件会把「旗帜/图腾/宠物」误当成伤害来源。因此：

- Xevozz 冒烟里按受击者合成的"来源 29266 伤害"（15 s/35 s 的 8–9k）**可能包含了宠物/图腾的伤害**，
  需要用带来源 guid 的对照组重新核对，才能说"不是坦克/非坦克吃弹幕"。坦克开战前读的血量
  （24524/24524）与 Xevozz 二连 7.4k 不死的事实都对得上，但**具体谁吃了多少、什么技能打谁，暂不下结论**。
- 可以下的结论只有：**两场都在 45–52 秒击杀**，这个击杀速度下队伍会死 1–5 人；对照 10-07 隔离 57–59 秒 4/5，
  **击杀速度不是变慢**。伤害归属这条线等重测。



按受击者（来源 entry 29266 = Xevozz 本体；成员法术 id 保留原样，entry 0 的刀刃/自动攻击无法配对）：

| 成员 | 总承伤 | Xevozz 命中时刻（每 5 s 桶） | 最大单次 |
|---|---:|---|---:|
| 851 坦克 | 96k | 0, 15 (8.7k), 20, 30, 35, 40, 45 | 7.4k@40 s |
| 852 治疗 | 6.6k | 15 (8.9k), 35 (8.1k) | 8.9k@15 s |
| 853 盗贼 | 99k | 15 (8.0k), 35 (8.2k) | 8.2k@35 s |
| 854 法师 | 103k | 15 (9.1k), 35 (8.8k) | 9.1k@15 s |
| 855 萨满 | 146k | 35 (8.2k) | 8.2k@35 s |

- 括号里是那一 5 秒桶内、来源是 Xevozz 本体的伤害合计；其余承伤是成员自己的技能 id（entry 0，无法配到原目标的
  自动攻击/刀刃，**不分归属**）。
- Xevozz 的命中节奏是 **15 s 一波、约 20 s 一波**：第一次在 15–17 s（第一次弹幕 volley，4 人各 1 次，合计约 35k），
  第二次在 35–37 s（4 人各 1 次，合计约 33k），对象都是**非坦克**；坦克 40 s 才第一次吃到 7.4k。
- **4 人致死都在 37.9 s，正好是第二次 volley 之后**。A 场只死法师一人（37.4 s），坦克活到最后（49.2 s），
  boss 52 s 死亡。
- 结论：**Xevozz 的失败是"球合体后的伤害 × 次数"，不是控制问题**。要赢，要么让球不在他身边（历史上带球离身
  三种写法全负），要么在 2 次 volley 内打死（45–52 秒不够，需要 35 秒左右），要么发现 2k/s 光环的来源并处理。

## 缺的证据（下一步）

1. **伤害归属**：需要 `OnDamage` 里带法术/光环的 trace（事件流里 Boss 侧没有法术事件，成员侧只有攻击者自己的
   技能 id）。raidtest 没有现成钩子，要加就需要编译——排在整本基线之后。
2. **`pull failed (boss missing during pull retry)`**：场景只能跑一场，这是 `xevozz-h5g` 夹具与
   instance `StartBossEncounter` 的关系；整本不受影响，但隔离场景要每场手动巡检，或者用 `--attempts 1` 每场
   重开服务（每场多 90 s）。
3. **Cyclone 类问题不在此次**：本轮没有跑整本。

## 变量

- A、B 两场 ST 不同（B 多了 `Logger.raidtest=Debug,Console`），事件内容是否因此变化未核验；B 的 `spell` 事件
  里没有 boss 侧条目，A 也没有，两场都没有新增。所以**A/B 合并看**的三次都是同一个二进制的相同行为。
- 日志里的 `Duplicate key name 'Name'` 是 roster 文件格式的正常报警，服务照常加载。
