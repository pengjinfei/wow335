# 英雄冠军的试炼整本（map 650），2026-12-08

分支：管理库 / playerbots / raidtest 均为 `backlog/toc`（playerbots 自 main `044f3192`、raidtest 自 dev `463455c`），core 不动。

## 改动

- 路线 `mod-playerbots/data/dungeon-routes/650-trial-of-the-champion.route`（新）：入口 → 播报员 Arelas（35005），三段各点一次 gossip（menu 10614：option 3 跳过开场 / 1 银色北伐军挑战 / 2 黑骑士）。
- 场景 `mod-raidtest/conf/mod-raidtest-scenario-heroic-toc5-run-h5g.conf.dist`（新）：从入口开始，`KillOnBossState = 2`（上游 963d6948c 起 ToC 用 boss state，黑骑士 DONE 即进度 9）。
- playerbots `DungeonRunAdvanceAction`（共享层，未提交）：路线 gossip 先查该选项的 DB 条件（`gossip_menu_option` + `conditions` type 15），玩家看不到的选项不点。播报员 option 3 要求光环 Ride Vehicle（67830）。CoS 的 Arthas 选项是脚本菜单、无 DB 条目，行为不变。
- 二进制 `var/bin/ws-toc-1208a`（sha256 `f264567c…`）= playerbots main `044f3192` + 上一条。

## toc-1208a（冒烟，realm 1–3；realm 4 未开）

| realm | run | 结果 | 时长 | 说明 |
|---|---|---|---|---|
| 1 | 2580 | 中止 | 658 s | 大勇士段过；士兵中+西两组同拉打赢；东组无人拉，领队守在播报员 (735.8,661.9)，无进展 300 s |
| 2 | 2565 | 中止 | 719 s | 同 realm 1 |
| 3 | 2576 | 团灭 | 479 s | 大勇士段过；士兵中组开打 3 s 后西组被带进来（坦克追到西组 15 码内），5 只同打全灭 |

- 领队到播报员身边时已经骑上马（`wotlk-toc` 的拿枪/上马优先于路线动作），option 3 第一次就点上，条件检查没拦过（`not offered` 0 次）。
- 大勇士段（骑乘三波 + 三冠军骑乘 + 地面）3/3 通过，地面三冠军约在 180–206 s 开打。
- 士兵（`npc_argent_soldier`）：gossip 后 4 s 从大门 (746.7,684) 召出、走到西 (716–720,647–651) / 中 (742–751,650) / 东 (772–778,646–652) 三组，12.5 s 后才可攻击；组间约 27 码。英雄牧师会精神控制，武僧 1 血时神圣之盾 + 最终冥想。
- 第二段 gossip 带 `until=4:8` 会把领队一直拴在播报员身边，播报员第二段开始后走到 (735.8,661.9)，离东组 40 码，东组永远不进战斗。

## toc-1208b（realm 1,2,3,5,6,7,8；同一二进制，只改路线）

- 第二段 gossip 去掉 `until`（团灭即结束本场，不需要重点）；
- `wait` 25 s 等士兵就位（`summoned` 条目在怪出现前会被判为已清）；
- 中、西、东三组各一个 `summoned` 条目（radius 8），各自从南半场 `from=`（离下一组 37+ 码）`pull=28` 拉。

结果：**7/7 击杀**（run 2581/2566/2577/2536/2504/2525/2505，718–812 s），共 6 人次死亡（按 realm 1/2/3/5/6/7/8：1/0/0/0/2/1/2）。

| 段 | 时间（各场） | 说明 |
|---|---|---|
| 大勇士（骑乘+地面） | 地面三冠军 182–210 s 开打 | 7/7 过 |
| 士兵 | 中组 302–363 s → 西组 361–427 s → 东组 423–490 s | 7/7 逐组拉，组间 50–65 s，没有再连带 |
| 银色挑战 boss | Eadric 4 场 / Paletress 3 场 | 7/7 过 |
| 黑骑士 | 结束于 718–812 s | 7/7 击杀；死亡多在此段（714–793 s 4 人次） |

### 死亡逐条（6 人次）

| realm | 时间 | 死者 | 段 | 原因 |
|---|---|---|---|---|
| 1 | 735 s | 萨满 1180 | 黑骑士 P3 | 726 s 被标记，死亡之咬 7.2k/10.4k/10.7k/11.3k |
| 6 | 306 s | 法师 1179 | 士兵中组 | 等待时站在坦克前 9 码、离士兵 17.8 码，士兵可攻击后**自己扑上来**，三只同一刻打法师 17.4k，0.07 s 内死 |
| 6 | 733 s | 萨满 1180 | 黑骑士 P3 | 724.5 s 被标记，咬 8.8k/3.1k/9.6k |
| 7 | 714 s | 法师 1179 | 黑骑士 P3 | 707 s 被标记，咬 10.5k/8.0k/11.2k |
| 8 | 568 s | 盗贼 1178 | Paletress | 记忆 35039 的 DoT 每秒 1.8k+1k，牧师同时中 67677（4 s 失控）5 s 没出手，Paletress 补 5.6k |
| 8 | 793 s | 法师 1179 | 黑骑士 P3 | 788.7 s 被标记，咬 6.5k/10.2k |

**黑骑士 P3：死亡标记（英雄 67882，魔法易伤 +200%，持续 10 s，每 9 s 换人）× 死亡之咬（全体，每 2–4 s，平时 ~3k）。**
- 4 次 P3 死亡全部是被标记者，死在标记后 4–9.5 s；P3 没被标记的人 0 死。15 个非坦克 ≥5 s 的标记窗口里死 4 个；标记窗口承伤 17–40k，远程满血 16.5–17.2k。
- 被标记者一口咬 7–11k（p90 8–9.6k），两口超过血上限。治疗当时蓝 13–17k/21k，有空档（`casting=0`），却把真言术：盾按“血量% + 距离”轮流套给 64–83% 的队友，被标记者在 56–70% 时没被优先。realm1 733.6 s：萨满 56%、牧师 64% → `PreferSelfWhenHealerIsWounded` 让牧师先给自己套盾，0.6 s 后萨满被咬死。
- 真人打法：治疗盯被标记的人（盾 + 大治疗），被标记的人开减伤。
- 候选改法（共享层 `PartyMemberToHeal` + 队友血量触发器，未编译）：受伤害倍率 ≥2（aura 87 合计）且血量 < 85% 的队友，按“血量 ÷ 倍率”参与排序和触发判断；被标记者 56% 视同 19%，走 critical 的盾/苦修/快速治疗，也不会被“治疗先奶自己”抢走。倍率 <2 时行为不变。

**士兵自己扑人（realm 6 306 s）**：21 次士兵开打里 3 次是士兵先动手（realm3 402 s、realm8 400/444 s 打坦克，无害），只有这一次落在 18 码内的法师身上。等待点 (746,624) 离中组 26 码，队员散开 ±9 码。只有一例，暂不改；若再出现，把等待点南移到 ~35 码。

**Paletress 记忆（realm 8 568 s）**：牧师中 67677 失控 4 s，属单次偶发，不改。

## toc-1208c (realm 4 only; raidtest roster fix)

- Binary `ws-toc-1208c` = `ws-toc-1208a` + raidtest `RosterManager` (now committed `d954ae2`): the mapping is written and deleted with `DirectExecute`, and `EnsureRoster` drops a mapping whose character no longer exists.
- **Roster fix verified**: realm 4 logged `slot 3 maps to missing character guid=1179 - dropping the mapping and creating the slot again`, then slots 3 and 4 were ensured. The run logged in and started normally.
- Run 2574 was **aborted** at 725 s: no progress for 300 s, with the tank at the herald (735.8, 661.9). The heroic Priestess (35307) cast Mind Control 67229 on the tank/leader at 339 s and 398 s. While charmed, `DungeonRunAdvanceAction` judged the soldiers invalid targets (`IsValidAttackTarget` false), so `NextItem` marked the remaining `summoned` groups `_summonedDone`. After the west group, the leader went straight to the herald for the third gossip, and the east group was never pulled. In toc-1208b, Mind Control hit 6 times in 7 runs, never on the leader.
- Fix (in toc-1208d): `isUseful` is false while the bot is charmed.

## 框架问题（未修）

- ~~raidtest `RosterManager::InsertMapping` race~~: fixed in `d954ae2` and verified by toc-1208c (above). The dangling row was cleaned up automatically by the new logic.
- 9 月的隔离场景（`heroic-toc5-*-h5g`）用旧的 SetData 编号（如 `11:0`），上游重构后编号已变（`DATA_GRAND_CHAMPION_DIED` 现为 10），这些场景的夹具大概率失效，未复核。

## toc-1208d (realm 1–8; heal the marked first + route does not run while charmed)

Binary `ws-toc-1208d` (sha256 `07fd0d9c…`) = `ws-toc-1208c` + two playerbots changes (committed after the batch as `0ef6e8c1` heal and `b2a9b11b` charm):
- Shared-layer heal target pick: `EffectiveHealthPct`. A member whose aura-87 damage-taken multiplier is at least 2 and whose health is below 85% is judged on health ÷ multiplier, both when picking the heal target (`PartyMemberToHeal`, including `PreferSelfWhenHealerIsWounded`) and in the party-member health triggers.
- `DungeonRunAdvanceAction::isUseful` returns false while charmed.

Result: **8/8 kills** (run 2582/2567/2578/2575/2537/2505/2526/2506, 716–801 s), **3 deaths** (realms 6 and 7; 1208b had 6 deaths in 7 runs).

| Metric | toc-1208b | toc-1208d |
|---|---|---|
| Marked non-tank P3 windows ≥5 s that ended in death | 4/15 | **1/22** |
| P3 deaths | 4 | 1 |
| Leader mind-controlled / soldier-stage stall | 0 / 0 (1208c: 2 / 1) | 2 (realm5 392 s, realm7 445 s) / **0** |

- realm 7, 721 s, mage: marked at 714 s while at 87% (above the 85% gate, so not yet prioritised). Bite 10.4k → 24%, and the priest cast Penance on it within 0.7 s back to full. A second bite of 9.7k → 41%; the priest was finishing a Flash Heal on the shaman (started when the mage was at full), then started Penance on the mage at 719.7 s. A third bite of 8.3k killed it at 721.2 s, before Penance landed. The response is far faster than in 1208b, but three bites in 7 s can still kill.
- realm 6, shaman died twice, both to the grand champion Zul'tore (35570):
  - 110 s, joust (mounted): two mount hits of 8.5k and 8k (68505). Single occurrence.
  - 232 s, ground fight: the shaman sat at 10–20% for 8 s while the priest had full mana, did not cast once and never entered a heal trigger (`heal_actions` showed only vampiric embrace / follow). The priest was at the herald (737,670) with the tank; the shaman was at (747,635), 36 yd away. This looks like the old "an unseen teammate does not exist" LOS problem (`party member to heal` checks LOS); not checked with a LOS probe. The new heal change can only lower the effective health of a member carrying ≥2× damage taken, so it would not make this member disappear. Unrelated to this batch's changes.
- Not verified:
  - With 8 runs, the 1/22 vs 4/15 gap could still be noise (Fisher's one-sided p ≈ 0.08).
  - The heal change sits in the shared layer: it needs cross-dungeon regression (HoS/AK/HoL etc.) before merging.

## toc-1208e (realm 1–8; a healer keeps the combat engine while its group fights out of its sight)

**Root cause of the 1208d realm 6 idle healer (shaman died at 232 s).** Line of sight, though not the distance first suspected:
- The arena has an east–west line-of-sight wall at y≈667, x 708–784 (its north edge). `raidtest los` (two passes, real floor
  heights, realm 2) from the herald's spot (735.8,661.9) sees nothing north of it, even 6 yd away; bots walk through it.
  No gameobject sits there (`gameobject` map 650: Main Gate at (746.7,677.5) is off the line).
- The herald, so the tank and the grand champion ground fight, stands 5 yd south of it. The heroic mage champion Eressea
  (35569) polymorphs (68311) and then Blast Waves (68312, knockback) the priest north across it.
- With no attacker in sight, "attackers" is empty; `DropTargetAction` moved the priest to the non-combat engine and
  engine-sync never brought it back. That engine has no heals and no "reach party member to heal". 1208d realm 6:
  211–234 s, full mana, tank 32% unhealed for 7 s, shaman dead. Same in 1208b realm 5 (14 s north, tank down to 7%).
  The priest crossed the line in combat in 11/15 runs of 1208b+d, mostly 1–2 s.

**Change (playerbots, shared layer, uncommitted):** `PlayerbotAI::HasFight` - in combat with an attacker in sight, or,
for a healer, a group member within 2× heal distance on a threat list. Engine-sync and `DropTargetAction` use it; other
roles keep the old rule (a tank with no attacker in sight pulls from the non-combat engine, run 496).
Binary `ws-toc-1208e` (sha256 `46f23868…`) = playerbots `b2a9b11b` + this change.

Result: **8/8 kills** (run 2583/2568/2579/2576/2538/2506/2527/2507, 698–818 s), **5 deaths**.

| Metric | toc-1208b (7) | toc-1208d (8) | toc-1208e (8) |
|---|---|---|---|
| `healer_nc_engine` episodes (all fights) | 4 in 3 runs | 4 in 4 runs | **0** |
| Champion ground fight: healer in non-combat engine | 2 episodes, 14 s | 1 episode, 23 s | **0** |
| Champion ground fight deaths | 0 | 1 | 0 |
| P3 marked windows ending in death | 4/15 | 1/22 | 2/24 |
| Joust: runs with a member hit on foot / deaths | 0 / 0 | 2 / 1 | 3 / 3 |

- `tank_unhealed` realm 5, 198 s, 32 s at 45%: a false alarm. The joust was still on; the priest was mounted ("toc
  mounted" OK every tick) and the tank's health did not move (mounted, the mount takes the hits).
- P3: realm 1 mage (743 s) and realm 4 priest (747 s) died marked, both in the boss's last seconds.
- **Joust deaths (the largest source left, not caused by this change):** realms 2, 5, 7 at 122–131 s, all non-healers
  (mage, rogue, rogue) who had lost their mount: the mounted champions' Charge (63010, 8.5k), Trample stun (67867) and
  Thrust (68505, 8k) kill a 16–18k player in 1.3–4.5 s. Already in 1208d (realm 6, 110 s, shaman); 0 in 1208b. The
  change touches only the healers' engine. Not yet looked at: why the mount is lost and whether the bot remounts.
- Not verified: the north line was crossed only once in 1208e (realm 8, 1 s), so the "walk back into sight" path itself was
  barely exercised; the evidence is the missing non-combat episodes. Shared layer: needs the cross-dungeon regression.

### toc-1208e death causes (follow-up)

**P3, both deaths: the save-mana multiplier.** Priest mana 55-56% (< `SaveManaThreshold` 60), so
`HealerAutoSaveManaMultiplier` was on. For a non-tank its last rule zeroes every LOW-efficiency heal at any health
(the tank branch has a `LowHealth` floor, the non-tank branch has none), and it reads raw health, not the mark.
- realm 1: mage marked 739.1 s, 7156/16473 after a bite at 740.0 s (43% raw, 14% effective). Every GCD-free tick the
  trace shows "Multiplier save mana made action flash heal on party useless"; the priest shielded the rogue, tank and
  shaman (740.1/741.2/742.3 s), Renew on the mage at 743.4 s, mage dead at 743.9 s (bite 7749). The priest stood
  41.5 yd away: in Flash Heal range (core allows 40 + 3 + combat reach), so range was not the cause.
- realm 4: the priest itself, marked 737.5 s, 9036/17050 at 742.0 s; self Flash Heal blocked the same way every tick,
  GCDs went to shields on the rogue; dead at 747.4 s (bite 11272).
- Blocks per realm in the batch ("save mana made action flash heal"): 54/99/20/37/86/36/7/34.

**Change (playerbots shared layer, uncommitted, not built):** `ConserveManaStrategy.cpp` - judge by
`EffectiveHealthPct`, and below `LowHealth` let any heal through for a non-tank, as the tank branch already does.

**Joust deaths (3):** the dismounted rider is the champions' easiest target; `ToCJoustMultiplier` zeroes every action
but mount/lance/wipe while a spare mount is near, so Every Man for Himself (human rogue, trampled = 15 s stun), Ice
Block etc. never fire. realm 7 rogue: mount died 123.2 s, trampled at once, Charge 127.8/129.4 s, Thrust kill 132.0 s,
"every man for himself" USELESS by the multiplier, "toc mount" FAILED (stunned). realm 5 rogue: Charge + Thrust to
1744 HP within 3 s of the dismount, then trampled. realm 2 mage: not stunned, ran ~25 yd west to a free warhorse, killed
by Charge + Thrust in 3 s on the way. Defend stacks before a dismount: 0-1 stacks 46% of the time vs 10% overall.
Not done: why a mount reaches 0 (mount health is not sampled).

### Why joust mounts die (toc-1208b/d/e, `mount.py`)

Mount health is not sampled; reconstructed from the Defend aura rows (caster = mount, stack count) and the hostiles'
sampled threat target (`t1` = the mount guid).
- Numbers: Argent Warhorse 50000 HP (12600 x 3.97). Mounted champion/minion script: Charge 63010 (8500) every 4.5-6 s
  at a random player/mount 8-25 yd away, Shield-Breaker 68504 (2000, strips a stack) every 6-8 s at 10-30 yd, Thrust
  68505 (8000) every 3-5 s on its victim within 5.5 yd. Defend 66482: -30% damage taken per stack, 3 stacks, own
  cooldown 4 s, and it shares category 1244 (2 s) with the rider's Charge 68282.
- 17 mounts lost before the stage-wide dismount. In the 30 s before a loss: 0-1 stacks 53% of rider-seconds vs 11% for
  all mounted riders; 0-1 stacks with Defend apparently ready (no stack gained for > 4.5 s) **30% vs 4%**; a hostile within
  6 yd 0.34 vs 0.19 per second. Examples: 1208e realm 7 rogue 0 stacks from -15 s to -4 s, realm 7 mage 0 stacks for 13 of
  the last 21 s.
- Code: `ToCMountedAction::Execute` casts Defend only in `UseFillers` (Charge on cooldown, and not within 2 s of Charge
  coming back) or in the idle/trample branches. With Charge ready, `ChargeCycle` takes every tick (approach, charge, or
  flee when the target is inside 8 yd). Inferred, not traced: a rider with champions inside Charge range keeps fleeing
  with Charge ready and never re-shields; the trace shows only "toc mounted - OK" per tick, not which branch.
- Candidate (not applied; `joust-defend.patch`): before the charge cycle, cast Defend when below 2 stacks.

## toc-1208f

`ws-toc-1208f` (sha256 `2fdc0587…`) = 1208e + the save-mana change (effective health, low-health floor for non-tanks).
Result: **8/8 kills** (run 2584/2569/2580/2577/2539/2507/2528/2508, 698-769 s), **0 deaths**.

| Metric | toc-1208e (8) | toc-1208f (8) |
|---|---|---|
| Deaths | 5 | **0** |
| P3 marked windows ending in death | 2/24 | **0/20** |
| Priest ticks with "party member low health" and Flash Heal blocked by save mana | 41/48/6/26/10/31/1/7 | **0 in every realm** |
| Priest lowest mana in the last 200 s (%) | 40/47/40/(dead)/40/42/40/60 | 38/36/37/68/44/51/45/36 |
| Joust: mounts lost / trampled / died | 7 / 3 / 3 | 2 / 2 / 0 (both remounted, 17 s and 22 s) |
| `tank_unhealed` | 2 | 1 (2 s, Paletress) |

- The flash-heal blocks that remain (0-55 per realm) are all above low health, as intended.
- Mana: the priest's low point is a few points lower, no run went below 36%; no OOM.
- Joust: no change in this batch touched it; 2 losses vs 7 is chance with this sample. Before both losses the mount sat
  on 1 stack with Defend ready (56% of the 30 s), the same pattern as before (`mount.py`).
- Not verified: the cross-dungeon effect of the shared change (healers spend more mana below 60%).

## toc-1208g

`ws-toc-1208g` (sha256 `9d510721…`) = 1208f + joust Defend first below 2 stacks (`joust-defend.patch`).
Result: **8/8 kills** (run 2585/2570/2581/2578/2540/2508/2529/2509, 712-787 s), **3 deaths**, none in the joust.

| Metric | 1208f | 1208g |
|---|---|---|
| Mounted time at 0-1 Defend stacks | 8% | 7% |
| ... with Defend ready (`mount.py`) | 3% | 2% |
| Mounts lost before the stage dismount / joust deaths | 2 / 0 | 1 / 0 |
| Joust length (s) | 127-149 | 131-149 |

The patch barely moves the all-rider numbers (it only acts below 2 stacks); joust deaths across 1208f+g: 0 in 16 runs
(1208d+e: 4 in 16). Kept.

Deaths:
- realm 3, 510 s, mage, Paletress (24%, Reflective Shield up, group on her Memory): Holy Fire 1.8k + DoT 4k and two Holy
  Smites 5.8k/6.8k 1.3 s apart, 16.5k -> 0 in ~3 s. Smite is a random target every 3-4 s; nobody interrupts her while
  the group is on the Memory. Single case so far.
- realm 5, 757 s, rogue, marked at 75%: bite 11.6k -> 28%, one Flash Heal -> 55%, next bite 11.7k. PW:S impossible
  (Weakened Soul). Pain Suppression was ready (not used in the whole run) but "protect party member" needs a melee
  attacker and raw health < 30%; the bite is an area spell, so the marked never qualifies.
- realm 8, 702 s, mage, at 41% (unmarked bites) when marked, bitten 0.9 s later for 8.5k.
- Marked windows ending in death, 1208b..g: 9 of 97; by class mage 5/31, shaman 2/20, priest 1/24, rogue 1/22.

## toc-1208h

`ws-toc-1208h` (sha256 `67892447…`) = 1208g + Marked For Death defensives (mage Ice Block, rogue Cloak of Shadows on
themselves; disc priest Pain Suppression on the marked member). Result: **7/8 kills**, realm 4 wiped on Paletress
(run 2579, 568 s); realm 1 killed with 3 deaths (Paletress), realm 8 killed with 3 deaths (grand champions).

| Metric | 1208b-g | 1208h |
|---|---|---|
| P3 marked windows ending in death | 9/97 (mage 5/31) | **0/20** |

Defensives land within ~1 s of the mark: Pain Suppression 33206 in r1/r3/r5/r6/r7, Ice Block 45438 r1/r8, Cloak
31224 r2/r6. Kept.

Deaths (none in P3):
- **Paletress Memory phase** (realm 4 wipe, realm 1 3 deaths; also 1208g r3, 1208b r8). Deaths 4 of 24 Paletress
  fights in 1208b-h; all in the ~55 s Memory phase (Reflective Shield on her, group on the 485k Memory at ~8.7k DPS).
  - Holy Smite 67674 (1.25 s cast, 5.5-6.8k) on a random player within 50 yd. Targets are uniform (consecutive same
    target 22%), but 133 of 560 gaps are < 1.6 s: the BossAI scheduler keeps its clock running while she casts Holy
    Fire/Renew and `Repeat()` counts from the old due time, so overdue Smites fire back to back. Same semantics as
    TrinityCore's TaskScheduler; not treated as a bug.
  - She cannot be interrupted: `CreatureImmunitiesId -361` includes INTERRUPT and SILENCE (bots indeed never try).
  - Worst 3 s spike per non-tank (`spike.py`): deaths at 93-117% of max HP; several fights had 86-105% without death.
    Victims at spike start: priest 100% (3 Smites + Holy Fire in 3 s), mage 84% (Memory 4.6k + Smite 6.5k + Holy
    Fire 4k in 1 s), rogue 56% after ~15 s at 60-75% under the Memory's 1.8k/s DoT while the priest wanded at 73% mana
    ("party member medium health" is < 65%).
  - The priest already shields every ~4.6 s in that phase (10-13 PW:S, uptime 20-60% per member, `shup.py`).
- **Grand champions, realm 8** (204/244/247/250 s): the shaman, on foot after losing its mount in the joust, stood at
  the north edge next to the regrouping champions, took the mage champion's aggro and died at 204 s (Ankh); the group
  then lost the mage to an 11.7k Eviscerate and two more in Bladestorm/Blast Wave. Single case; ground-fight deaths in
  1208b-h: 1208b r6, 1208d r6, this one.

## toc-1208i (reverted)

`ws-toc-1208i` (sha256 `e457c7d3…`) = 1208h + during Paletress's Memory phase the healer Penances the lowest non-tank
below 85% (priority 14). Chosen with an independent sub-agent review. Result: **8/8 kills, 3 deaths** (run 2587 rogue
542 s, run 2580 shaman 560 s, both in the Memory phase; one grand-champion death).

| Memory phase, per Paletress fight | 1208f-h | 1208i |
|---|---|---|
| Penance on non-tanks | 1-6 | 4-6 |
| Non-tank average health (%) | 70-90 | 84-90 |
| Non-tank time below 70% | 8-42% | 11-23% |

No clear effect; both deaths were 6-7k spikes starting at 73-77% (Smite + Shadows of the Past in 1 s; Holy Fire + the
Memory's Old Wounds bleed 1.6k/s on the melee rogue, then a Smite). Reverted; diff kept as `playerbots-1208i.diff`.

Damage taken by non-tanks in the Memory phase (`memsrc.py`) is 1.6-2.5k/s in every batch from 1208d to 1208i, half
of it Holy Smite; Old Wounds (67679, bleed, not dispellable) is a 10 yd random target, so it lands on the rogue. About
200/s is Reflective Shield damage (33619) from the group's own spells hitting her (Chain Lightning bounces etc.).
1208d-f (0 of 14 Paletress fights with deaths) against 1208g-i (5 of 11) is therefore chance, not a regression.

## toc-1208j

`ws-toc-1208j` (sha256 `8d29b408…`) = 1208h + Heroism/Bloodlust only in Paletress's Memory phase or on the Black
Knight (`ToCHeroismMultiplier`; the shield node also pushes Heroism). Result: **8/8 kills, 2 deaths** (both P3).

| | 1208h | 1208j |
|---|---|---|
| Heroism cast at | 325-350 s (argent trash), 8/8 | Memory phase 487-511 s (3 Paletress runs); Black Knight 664-711 s (5) |
| Memory phase length | 53-63 s | **46-50 s** |
| Group DPS on the Memory | 6.7-8.5k | 9.8-10.6k |
| Paletress fights with deaths | 2/3 | 0/3 |

Deaths: realm 1 (priest, 720 s) and realm 3 (shaman, 715 s). In both the shaman was marked twice running
(698/707 s, 699/708 s); Pain Suppression went on the first mark, realm 3's shaman died on the second, realm 1's
priest was marked next with Pain Suppression on cooldown (bites 9.2k, 9.5k). Death's Bite has an unlimited radius.

## toc-1208k

`ws-toc-1208k` (sha256 `d421b480…`) = 1208j + the paladin covers a marked member that is 1.5 s into the mark with no
Pain Suppression / Ice Block / Cloak: Hand of Sacrifice, else Divine Sacrifice. Result: **8/8 kills, 1 death**.
P3: 0 deaths in 22 marked windows; Hand of Sacrifice in 6 runs and Divine Sacrifice in 4, each on a later mark after
Pain Suppression (e.g. realm 6 shaman: PS 694 s, HoS 702 s on its second mark).

Death: realm 3 rogue, 203 s, grand champions (mage, hunter, rogue): Blast Wave 4.6k, then Fan of Knives 4.4k +
Lightning Arrows 5.3k + Shoot 4.9k within 0.25 s from 75%. Champion damage on non-tanks across 1208b-k: warrior
Bladestorm on the rogue 20.6k per fight on average, the warrior's hits on Intercepted casters 12-16k, Blast Wave 11k.

## toc-1208l

`ws-toc-1208l` (sha256 `20f3ec8c…`) = 1208k + non-tanks step out of Bladestorm to 11 yd. Result: **8/8, 1 death**
(realm 6 mage, 213 s, champion fight: Poison Bottle DoTs then the warrior 8k). Bladestorm damage on non-tanks per
fight with the warrior: 21-23k (1208k 22-33k). The action runs, but the ground fight is at the north wall: ranged stood
3-7 yd from the warrior and had nowhere to step (priest y 665 -> 668). Kept for the rogue.

## toc-1208m

`ws-toc-1208m` (sha256 `7d1f72ed…`; playerbots diff `d97e71be…`) = 1208l + in the grand-champion ground fight,
non-tank ranged and the healer move to 28 yd from the champions' centroid (towards the arena centre, one bearing per
bot) whenever a champion on foot is within 20 yd. Result: **8/8 kills, 0 deaths** (712-789 s).

| Champion damage on priest + mage + shaman per run (k) | |
|---|---|
| 1208k | 63 68 38 66 80 69 50 75 |
| 1208l | 42 75 40 98 51 96 38 48 |
| 1208m | **19 35 17 39 43 40 20 45** |

## toc-1208n (repeat of 1208m)

Same binary. **8/8, 1 death**: realm 5 priest, Paletress Memory phase, 540 s: 100% -> 0 in 2.6 s (Holy Fire 2.5k, Smite
5.4k, Holy Fire DoT 3.7k, Smite 5.6k, Waking Nightmare 0.9k x2) at 24 yd from her, wanding before the first hit. The
Memory phase was 45 s with Heroism at 511 s.

## toc-1208o

`ws-toc-1208o` (sha256 `6e59f27d…`; playerbots diff `4b3eb213…`) = 1208m + the healer keeps 32+ yd from Paletress
(moves to 34 yd; Holy Fire is a random player within 30 yd). Result: **8/8 kills, 0 deaths** (712-771 s). Holy Fire on
the priest: 2 hits in 4 Paletress fights.

## toc-1208p (repeat of 1208o)

Same binary. **8/8, 2 deaths**, both joust: realm 2 and 3 mage lost its mount and died on foot 2.9 s / 7.3 s later
(Charge 8.5k, Thrust 8k). Before the loss: 2 stacks with two riders on it (realm 2); 0-1 stacks (realm 3).
Mount losses per batch 1208f-p: 4 3 3 2 3 4 3 3 3 3 4; deaths after a loss: 0 of 31 in 1208f-o, 2 of 4 here.

## toc-1208q

`ws-toc-1208q` (sha256 `33d7d84e…`; playerbots diff `dab418b0…`) = 1208o + in the joust Defend goes first below 3
stacks (was below 2). Result: **8/8 kills, 2 deaths**, **0 lost mounts** (1208f-p: 2-4 per batch). Joust 130-146 s
(1208p 116-184 s). Riders sat at 3 stacks 87% of mounted time.

Both deaths: rogue, Paletress Memory phase, Old Wounds bleed (1.8k/s) + Smite ~6k:
- realm 4, 557 s: 68% -> 0 in about 1.3 s (two Smites, 6.1k + 5.9k, plus the bleed). The priest was healing.
- realm 8, 568 s: 85% -> 0 in 4 s (17.5k). The priest stood at 32.6-33 yd from Paletress and ran
  `toc paletress range - OK` almost every tick from 555 s, moving < 1 yd. The straight-back point at 34 yd was outside
  the arena (Paletress 22 yd off centre), and clamping it to the rim put it back inside 32 yd, so the move re-ran in place
  and held the heals back for ~10 s.
  In-place range ticks: 1208o 8/24, 1208p 10/27, 1208q 12/18 (trace sampled).

## toc-1208r

`ws-toc-1208r` (sha256 `e496ea8b…`; playerbots diff `3bfdb52e…`) = 1208q + the range-move fix (rim point 34 yd from
Paletress, fail when no farther spot). Result: **8/8 kills, 1 death**, 0 lost mounts, joust 125-150 s. The priest no
longer stalls: near the wall it ends at 32.4-32.9 yd (the wall stops it short of the 39-yd rim) and re-moves only when
Paletress drifts inside 32 yd; heals ran throughout.
Death: realm 6 rogue, Memory phase, 565 s: Old Wounds bleed 1.8k/s took it to 68%, then Shadows of the Past 6.2k and
Smite 6.7k landed in the same second. The priest was healing (Renew on the rogue at 564 s). Same pattern as both
1208q deaths: the melee within 10 yd of the Memory bleeds, and two random spells line up.

## toc-1208s

`ws-toc-1208s` (sha256 `8d3b2464…`; playerbots diff `067197ac…`) = 1208r + Cloak of Shadows below 80% health in the
Memory phase. Result: **8/8 kills, 0 deaths** (728-803 s). Cloak in the Memory phase in 3 runs (516, 550, 579 s); realm
6's cloak at 711 s is the Black Knight mark. 1 lost mount (realm 1 shaman, 136 s), no death after it. Joust 127-152 s.

## toc-1208t (repeat of 1208s)

Same binary. **8/8, 3 deaths**:
- realm 1 shaman, joust, 124 s: lost its mount and died on foot 7.4 s later (Charge, Thrust, Charge). Its Defend stack
  was knocked off 1-3 s after every cast while it re-shielded only once per Charge cycle (about 5 s); the 20 s before
  the loss were at 0-1 stacks. No joust decision trace exists to say why it did not re-shield in between.
- realm 3 rogue, Memory phase, 556 s: healed to 100% at 552 s, then three Smites in a row (3.8k, 5.5k, 6.5k) plus Old
  Wounds 1.6k/s, 20.6k in 3.5 s against 18.5k max. Its Cloak was spent at 547 s on a bleed-only dip.
- realm 6 shaman, champions, 265 s: Mokra intercepted it and Bladestormed on top of it while the tank was polymorphed
  (Eressea, 68311, 4 s). The Bladestorm avoidance ran it 35 yd away from the tank with Mokra following at 1.5-4 yd.

Dips below 30% per batch (non-tanks, episodes; `dips.py`):

| Batch | Memory | Champions | Black Knight | Other |
|---|---|---|---|---|
| 1208q | 4 | 1 | 0 | 0 |
| 1208r | 4 | 2 | 1 | 2 |
| 1208s | 2 | 2 | 3 | 0 |
| 1208t | 2 | 3 | 3 | 2 |

The Memory dips halved with the Cloak; the rest are spread over three fights.
Joust note: the player's Defend (66482) has a 4 s cooldown of its own plus the 2 s category shared with Charge and
Shield-Breaker (Spell.dbc), so it adds at most one stack per 4 s. Each enemy Charge or Shield-Breaker hit takes one
off, so a rider focused by two riders cannot hold stacks; the re-shield logic is not at fault.

## toc-1208u (third batch of 1208s)

Same binary. **8/8, 0 deaths**, 0 lost mounts. Dips below 30%: Memory 2 (rogue), Black Knight 2.

## toc-1208v (fourth batch of 1208s)

Same binary. **8/8, 1 death**: realm 6 priest, Black Knight P3, 744 s. The rogue's mark (734 s) got the priest's Pain
Suppression; when it ran out at 742.3 s the tank spent Hand of Sacrifice on that mark with 1.8 s left (742.5 s). The
priest was marked at ~743 s at 54%, while the rogue's mark still ran: `FindUnprotectedMarkedMember` looked only at the
first marked member (the rogue, now under Hand) and returned nothing; Divine Sacrifice came at 744.2 s, the tick the
priest died (Death's Bite 8.1k). The priest's Pain Suppression was on cooldown.
Batches of the 1208s binary: deaths 0, 3, 0, 1 (32 runs, 4 deaths in 4 runs).

## toc-1208w

`ws-toc-1208w` (sha256 `925a7046…`; playerbots diff `29a59b4d…`) = 1208s + sacrifice target checks every marked
member, skips < 2 s left, grace 1.5 s only for mages/rogues. Result: **8/8, 2 deaths**; Black Knight dips 7 (1208s-v:
3, 3, 2, 2). Hand went on the priest's own marks at once (707, 730, 747, 747 s) alongside its Pain Suppression; realm 8
shaman marked at 746 s with Hand and Divine Sacrifice already spent (740/741 s on the rogue) died at 753 s (Death's
Bite 6.5k, 10.5k, 10.4k). Realm 7 rogue, champions, 249 s: two Mokra Intercepts 8.6k + 8.1k.

## toc-1208x

`ws-toc-1208x` (sha256 `5918981b…`; playerbots diff `17b2c6dd…`) = 1208w with a 0.5 s grace for every class.
Result: **8/8, 2 deaths**, both champions: realm 1 and 6 mages, Mokra's Intercept (8.4k / 10.0k) then Bladestorm and
melee. Black Knight: 0 deaths, 5 dips. Mokra's Intercept (every 7 s, the first player 8-25 yd away by map order, threat
reset) on non-tanks per batch: s 14, t 18, u 0 (no Mokra), v 22, w 6, x 20. Champion deaths t-x: 4.

## toc-1208y

`ws-toc-1208y` (sha256 `34056b36…`; playerbots diff `efd5f941…`) = 1208x + ranged/healer keep 31 yd from the warrior
champion on foot. Result: **8/8, 2 bots died** (3 death rows): champions 0 deaths, 1 dip (x: 5); Intercepts on
non-tanks 14 in the 5 runs with Mokra (x: 20).
- realm 7 shaman, joust: lost its mount at 111 s, then stood still at one spot for 19 s (only battleworgs were left and
  `toc mount near` wanted a warhorse and a battleworg within 100 yd), killed by a mounted champion at 130 s,
  Reincarnation at 131 s, killed again at 136 s.
- realm 6 shaman, Black Knight P3: three marks in 18 s (shaman 729, priest 738, shaman 747). Pain Suppression went on
  the first and Hand of Sacrifice on the second. Divine Sacrifice went at 742.7 s while the priest still had Hand, so
  not from the ToC rule: probably the paladin's generic strategy (tank at 63%). Nothing was left for the third mark.

## toc-1208z

`ws-toc-1208z` (sha256 `4a0aaace…`; playerbots diff `2b4982c6…`) = 1208y + re-mount on any free mount. Result:
**8/8 kills, 0 deaths** (724-766 s), 0 lost mounts (so the re-mount itself was not exercised). Dips: Black Knight 5
(priest 4), Memory 5, champions 0.

## toc-1209a (repeat of 1208z)

Same binary. **7/8 kills, 1 wipe** (realm 5, Paletress Memory phase): the rogue's Cloak went at 555.8 s (below 80%,
~6 s after the Memory appeared), the first Old Wounds landed on it at 563.9 s, and Smite 5.6k + bleed + Smite 5.7k
killed it at 565 s. Without it the Memory phase ran 83+ s (mage 823 dps on it, rogue 470): mage 583 s, priest 619 s,
shaman 634 s and tank 634 s followed (Shadows of the Past, Smite, Waking Nightmare, Holy Fire).
Old Wounds (67679: melee class, bleed, 12 s aura) on the rogue comes at ~13.5/25.5/37.5/49.5 s after the Memory spawns
(12 s period, random within 10 yd: tank or rogue). Rogue deaths in the Memory phase came 1-9 s after an Old Wounds
(q 45.6/33.2, r 42.3, t 47.0, 1209a 14.9 s); in t realm 3 and here the Cloak had gone before the bleed.

## toc-1209b

`ws-toc-1209b` (sha256 `68709715…`; playerbots diff `86dd15ae…`) = 1208z + Memory-phase Cloak on Old Wounds or < 50%.
Result: **8/8 kills, 0 deaths** (748-841 s). Cloak vs Old Wounds on the rogue (s after the Memory spawned): realm 1
24.9/25.0, realm 4 13.7/14.0, realm 6 5.7 (below 50%) with the bleed at 37.0, realm 7 40.1 vs 37.0. Two lost mounts
(rogues, 129 s and 155 s), no death after them. Dips: Memory 3, Black Knight 3, champions 2, joust 1.

## toc-1209c (repeat of 1209b)

Same binary. **8/8, 1 death**: realm 1 mage, champions, 224 s. It had moved out to 22 yd from Mokra and then stood
there 7 s with Visceri's poison (68316, 1.4-1.7k/s) ticking, and Mokra's Intercept (9.6k) finished it. 22 yd is inside
the 28 yd keep-away, so the spread should still have been running; there is no mage decision trace to say why it was
not.
Intercepts on non-tanks per run with the warrior present: x 4.0, y 2.8, z 0.5, 1209a 1.0, b 1.75, c 2.0. On
ranged/healer only: x 3.2, y 1.6, z 0.5, 1209a 0.17, b 1.25, c 1.0.

## toc-1209d (third batch of 1209b)

Same binary. **8/8, 0 deaths**, 0 lost mounts. Dips: Black Knight 6 (shaman 4, priest 2), Memory 2.

## toc-1209e (fourth batch of 1209b): stop criterion met

Same binary. **8/8, 0 deaths**, 0 lost mounts (723-770 s). 1209d and 1209e are two consecutive 8/8 zero-death batches.
`ws-toc-1209b` over four batches (b, c, d, e): 32/32 kills, 1 death (1209c realm 1 mage, champions).
Committed 2026-12-09 as playerbots `33eee60f` (HasFight), `d705e37b` (save-mana floor) and `f6d89371` (ToC); their
combined diff from `b2a9b11b` equals `playerbots-1209b.diff` (sha256 `86dd15ae…`), the tree the batches ran.

### Overnight changes (2026-12-08/09), Trial of the Champion only unless noted

| Batch | Change | Result |
|---|---|---|
| 1208j | Heroism/Bloodlust held for the Memory phase or the Black Knight | Memory-phase deaths 0 in 3 fights |
| 1208k | Paladin Hand/Divine Sacrifice on an unprotected Marked For Death member | P3 marked deaths 0/22 |
| 1208l | Non-tanks step out of Bladestorm (11 yd) | - |
| 1208m | Ranged/healer 28 yd from the ground champions' centroid | ranged champion damage roughly halved |
| 1208o | Healer keeps 32+ yd from Paletress (Holy Fire 30 yd) | |
| 1208q | Joust: Defend first below 3 stacks | lost mounts 2-4/batch -> 0-2 |
| 1208r | Fix 1208o: rim point at 34 yd, fail instead of re-moving in place | healer no longer stalls 10 s |
| 1208s/1209b | Rogue Cloak in the Memory phase; 1209b: on Old Wounds or < 50% | Memory rogue deaths 4 (q-t) -> 0 (b-e) |
| 1208w/x | Sacrifice target: every marked member, skip < 2 s left, 0.5 s grace | |
| 1208y | Ranged/healer 31 yd from the warrior champion (Intercept band) | ranged intercepts 3.2/run -> 0.2-1.6 |
| 1208z | Dismounted rider re-mounts any free mount | re-mounts seen in 1209b (5 s, 22 s) |

Not verified: the shared-layer changes carried in this tree (`PlayerbotAI::HasFight`, the save-mana floor in
`ConserveManaStrategy`, the target change in `ChooseTargetActions`, and the committed 0ef6e8c1 heal priority) have not
been regressed on other dungeons. Residual ToC risk seen in b-e: a mage standing 22 yd from Mokra for 7 s (no decision
trace), Black Knight marks outnumbering protection cooldowns (three marks in 18 s, 1208y), and the Memory-phase chain
(one DPS death stretches the phase; 1209a wiped that way before the Cloak fix).
