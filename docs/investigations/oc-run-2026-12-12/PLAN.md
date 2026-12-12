# 英雄魔环整本（heroic-oc-run-h5g）— 计划

2026-12-12 home-mbp，分支四库 `oc-2026-12-12`（自远程主干：管理库 23cf725e、core b852136f6、playerbots d29fdfec、raidtest dev 4875f35）。

## 为什么是魔环
16 个 WotLK 五人本里唯一没有整本路线的。Drakos 之后全程骑龙：Varos 的 10 个离心构造体和 Varos、Urom 的平台间转场、Eregos 都在龙上；现有 playerbots 的无主人骑龙只在 Eregos 250 码内生效，路线层（DungeonRunActions）全是地面逻辑。

## 打法（2026-12-12 更正）
- 用户最初选“Varos 段骑龙打，先修核心”，依据是我说构造体和 Varos 要在龙上打。**这个前提错了**：世界库 conditions（SourceType 17/13）把龙的五个单体技能和 Stop Time 的目标限定为 Azure Ring Captain 28236、Azure Ring Guardian 27638、Greater Ley-Whelp 28276、Eregos 27656。oc_smoke 里对构造体和 Ring-Lord 的龙技能全部 BAD_TARGETS（结果码 12）。所以设计打法和真人打法都是：龙只负责在平台之间运人，构造体、Ring-Lord、Varos 都下龙步行打；龙只打空中小怪和 Eregos。
- 核心 `oculus.cpp` 的改动已撤回（`git checkout`）。“打中不会飞的就杀骑手”在这些条件下永远触发不到，留着无害。
- 精华沿用 playerbots 现有做法：Drakos DONE 后直接发放，等价于找给龙 NPC 对话（用户确认）。

## 导航网格实测（realm 3，`.raidtest path`）
- 内环 z≈432.5 全程可走：A→B 50.6、B→C 134.2、C→D 55.1 码（完整路径）。
- 以下各段步行都不通，只能靠龙：Drakos 大厅→内环（缺口 83.6）、内环→外环（缺口 92 到 93）、外环南台↔北台↔Varos 台（缺口 253 到 266）。

## 分阶段
1. **阶段 1（本轮）**：入口 → Drakos（地面）→ 飞到内环东侧 → 步行打内环 4 组 → 飞外环南台 → 飞北台 → 飞 Varos 台。检查点场景 `heroic-oc-run-from-drakes-h5g`：Drakos 记 DONE、删掉他的刷新点、从他的大厅出发，Varos DONE 算通关。
2. 阶段 2：Urom 三个外环台加内环，平台间骑龙转场。
3. 阶段 3：Eregos（已有隔离场景 2/5）接进路线。
4. 整本入口场景连续 16 场全击杀零死亡。

## 阶段 1 改动（ws-oc-1212b；ws-oc-1212a 是骑龙打的失败尝试）
- 路线新条目 `fly <along> x y z`（DungeonRouteMgr 解析；`DungeonRunAdvanceAction::FlyOver`）。流程：
  1. 组长要龙（`WantsToFly`），OC 策略给它上龙；
  2. 等队员跟着上龙，最多 30 秒；
  3. 直线飞到落点（设 CanFly，MoveTo 对会飞的载具不寻路）；
  4. 等队员的龙到 20 码内，最多 30 秒，然后下龙；
  5. 组长下龙后（`Landing`），队员飞到组长身边 5 码内再下龙；
  6. 全队落地后，路线回到地面逻辑。
- OC 策略（无主人时）：
  - 上龙条件改为 `OccMasterlessWantsDrake`：Eregos 在附近，或者组长在 fly 条目里（`WantsToFly`），或者组长已经在龙上；
  - 下龙条件是 `OccMasterlessLanding`；
  - 队员的龙跟组长的龙飞。
- 撤掉 1212a 里的 `OccMasterlessDrakeStretch` 和 Pull 里的“载具上开怪”分支。
- 路线 `578-the-oculus.route`：
  - 骨架 `tools/route-gen/skeletons/578-the-oculus.txt`：大厅三点加内环路径探针点；
  - `overrides/578-the-oculus.txt`：4 个 fly 条目，Urom 本阶段去掉；
  - `routegen.py` 认 `fly`。

## 指标
- 冒烟（oc_smoke2，2 路）：四次 fly 都全员落地、内环 4 组和外环 2 组打完、构造体计数到 10、Varos 可打并击杀。
- 之后每批 8 路：Varos 击杀率、死亡数、卡点（route_progress）、fly 条目耗时。

## 风险
- 直线飞行不避碰撞：内环东侧落点从大厅直飞过去，可能撞环体；落点到下一组 60 码。
- 龙下龙后会消失，再次上龙要重新用精华。现有 MountDrakeAction 每次都 AddItem，Drakos DONE 后可以反复拿。
- 落地期间如果被怪打，队员在空中等，组长在地面单独挨打。
