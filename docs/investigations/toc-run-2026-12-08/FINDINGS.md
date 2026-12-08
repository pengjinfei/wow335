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
