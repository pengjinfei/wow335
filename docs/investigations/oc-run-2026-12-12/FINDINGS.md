# 魔环英雄整本（home-mbp，2026-12-12）

分支 `oc-2026-12-12`（四库自远程主干）。场景 `heroic-oc-run-h5g`（入口起，ilvl 200 档），检查点 `heroic-oc-run-from-varos-h5g`（Drakos、Varos 与环上 26 只怪预置已死，从 Varos 台出发）。
结项：oc_full8g + oc_full8h 连续 16 场全击杀、零死亡、无中止（ws-oc-1212p）。提交版本 = ws-oc-1212q（p 删掉两条临时诊断日志），确认批 oc_final8 7/8、7 场零死亡，跨副本回归 25/26。

## 真人打法与 bot 的差距

- 龙技能被 `conditions` 限定只能打 Azure Ring Captain/Guardian、Greater Ley-Whelp、Eregos：构造体、Ring-Lord、Varos、Urom 都是**下龙步行打**，龙只用来在平台间转场和打 Eregos。
  一开始按"骑龙打 Varos、先修核心"做过核心改动，第一轮冒烟龙技能全部 `BAD_TARGETS`，核心改动已撤回，核心干净。
- 精华沿用现有做法：Drakos 死后直接发到背包（等价于找 NPC 对话）。
- 地形：内环四组之间能走；大厅→内环、内环→外环、外环南台→北台→Varos 台、→Urom 外环三台→中心台都必须骑龙。

## 改动

共享层（playerbots `DungeonRunActions`、`DungeonRouteMgr`）：
- 路线 `fly` 条目：组长上龙、等队员上龙（≤30 s）、直线飞到落点（核心 MovePoint 永远寻路，龙用直线移动）、等队员的龙到 20 码内再全体下龙，落地后回到地面拉怪逻辑。
- 路线 `fight=x,y,z`：坦克的接怪点，放在集合点（`hold=`）前方；只在路线写了的条目生效。原因：在集合点上接怪时，怪贴着治疗，110% 仇恨门槛+嘲讽冷却下治疗被打死（oc_full8e realm 8）。
- Pull() 对已在战斗中的目标直接 Attack（原先挂起拉怪，拉怪乘数把坦克冻住）。
- PullEnd 只把战斗中的目标的引导施法当作已开战。
- 副本里拾取目标超过 2×LootDistance 就放弃（拾取目标留在上一个平台，队员会走下平台）。
- 路线生成器（管理库 `tools/route-gen/routegen.py`）输出 `stay=1` 和 `fight=`。

魔环层（`src/Ai/Dungeon/OC/`）：
- 没有真人带队时，上龙、下龙跟着组长和路线走（删掉按副本进度上龙与龙上开怪的分支）。
- Urom 乘数放行组长的 "pull action"；龙上丢弃死目标。
- 上龙去 Eregos 前等全队脱战且没人挂着 Frostbomb（精华战斗中用不了，曾有队员被留在 Urom 台上被 Arcane Volley 打死）。
- Eregos 在战斗中时队员不跟组长下龙。
（试过翡翠龙低血保护，没有效果，已撤回，见下文。）

路线（`tools/route-gen/overrides/578-the-oculus.txt` → 未纳入 git 的 `578-the-oculus.route`）：
- 内环 D 组集合点；Varos 台中部 `wait` 后再上龙（边缘召出的龙会掉到下层、带走骑手，oc_full8b realm 8）；
- 南台 pack 793、北台 pack 1129（3 构造体）用 `hold=` + `stay=1` + `fight=`（集合点前 12 码）；
- Urom 外环三台：飞上去后 `summoned entry=27655 radius=20` 开怪，Urom 传走即完成；中心台打本体；最后 Eregos。

## 批次

| 批次 | 二进制 | 场景 | 结果（每场死亡） | 说明 |
|---|---|---|---|---|
| oc_smoke–smoke4 | 1212a–d | 入口 | 全灭/中止 | 骑龙打构造体前提错误（BAD_TARGETS）→ 改下龙步行 + fly |
| oc_smoke5 | 1212e | 入口到 Varos | 2/2，0 死 | |
| oc_varos8 | 1212e | 同上 | 8/8，2 死 | 两死都在内环 D 组 |
| oc_hold8 | 1212e | 同上 | 8/8，0 死 | D 组集合点 |
| oc_urom_* | 1212e–i | Varos 后 | 1/11 | Urom 段逐个修（见上） |
| oc_eregos8 | 1212j | 检查点 | 5/8 | |
| oc_eregos8b | 1212l | 检查点 | 7/8 | 2 场队员战斗中上不了龙 |
| oc_eregos8c | 1212m | 检查点 | 7/8，7 零死亡 | 组长中途丢龙团灭 1 |
| oc_eregos8d | 1212n | 检查点 | 8/8，0 死 | |
| oc_full8 | 1212n | 入口 | 8/8，3 死 | |
| oc_full8b | 1212o | 入口 | 7/8 + 中止 1 | Varos 台边缘召龙掉落 |
| oc_full8c | 1212o | 入口 | 8/8，0 死 | |
| oc_full8d | 1212o | 入口 | 8/8，5 死 | pack 793 治疗跟坦克走近（→ stay=1）；Varos、Eregos 各 1 |
| oc_full8e | 1212o | 入口 | 8/8，1 死 | 793 在集合点上接怪（→ fight=） |
| oc_full8f | 1212p | 入口 | 8/8，1 死 | 北台 1129 无集合点（→ 同 793） |
| **oc_full8g** | 1212p | 入口 | **8/8，0 死** | |
| **oc_full8h** | 1212p | 入口 | **8/8，0 死** | 连续 16 场，结项 |
| oc_final8 | 1212q（删诊断） | 入口 | 7/8，7 零死亡 | realm 4 Eregos 战组长丢龙→团灭 |
| oc_emerald8 b1 | 1212r（+翡翠龙保护+临时日志） | 入口 ×4 + DTK ×4 | 8/8，0 死 | 见下 |
| oc_final8s b1 | 1212s（1212r 去临时日志） | 入口 | 7/8，7 零死亡 | realm 4 又是组长丢龙 → 保护撤回 |

## 组长丢龙（未查明，遗留）

- 三次：oc_eregos8c realm 6、oc_final8 realm 4、oc_final8s realm 4，约 100 场 Eregos 里 3 次。Eregos 战中组长没有任何下龙动作，龙却突然没了
  （死亡还是消散分不清：采样不含龙单位，龙受到的伤害也不在事件里）；组长掉下去，其余人没坦克，被 Arcane Volley 打死。
- oc_final8s realm 4 的仇恨数据：组长的龙（单位 306）开打时是 Eregos 仇恨第一，908 s 被另一条龙超过；913 s 起 306 的仇恨不再增长，
  而组长的 "occ drake attack" 仍每 1.45 s 报 OK；919.5 s 组长落到 z 602 的平台上步行硬抗，963 s 死。
- 假设"翡翠龙自损技能把龙耗死"：ws-oc-1212r/s 加了保护（自己的龙 <50% 不放梦魇之触/梦境漏斗），临时日志确认翡翠龙会掉到 28–30%，
  但加保护后 12 场仍丢 1 次（之前约 88 场丢 2 次），没有证据说明有效，撤回；补丁在 `oc_final8s/playerbots-with-guard.diff`。
- 下一步：先在观察层补龙（载具）单位的血量与受到的伤害采样，再判断是被打死、出界消散还是别的原因。

## 跨副本回归

[regress-oc-2026-12-12](../regress-oc-2026-12-12/FINDINGS.md)（ws-oc-1212q）：25/26 击杀，团灭外 9 死（上次 26/26、15 死）。唯一团灭 DTK Trollgore 前尸鬼区连带拉怪，历史场次同一模式，判既有尾部；
oc_emerald8 b1 的 4 路 DTK 复查 4/4 零死亡。

## 遗留

- 组长丢龙的根因（龙单位不在采样里）；若再出现先补龙的血量采样。
- Varos（Arcane Beam + Energize Cores）、Eregos（坦克被 Arcane Barrage 打死）各 1 次偶发死亡（oc_full8d），未处理。
