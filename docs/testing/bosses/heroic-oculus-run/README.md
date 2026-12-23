# 英雄魔环 / 整本通关 / `heroic-oc-run-h5g`

[第 63 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round63.md) 六场全部零死亡通关。闪现规则没有遇到边缘样本，H5-62 未验证。

[第 62 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round62.md) 四场三场零死亡通关。realm6 法师在乌洛姆第二平台背对怪闪现，掉到下层 411 码，全队等待后中止，见 H5-62。

[第 60 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round60.md) 新落点奥爆 0/45，旧落点对照 9/40，战后冰伤仍超标。第 381 组牧师走近后阵亡，同波四死。对照有一次入口桥盗贼坠落。

[第 59 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round59.md) 六场通关，五场战后冰伤，法师一死。初次奥爆时法师和萨满穿冰去另一根柱子。

[第 58 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round58.md) 四场均有战后伤害，队伍场均 23043。hfull583/realm8 盗贼在伊洛姆死后 4.776 秒遭时间炸弹击杀。取消充能皮肤六次，零提前脉冲。

[第 56 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round56.md) 取消八次，无构造体提前命中。

[第 55 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round55.md) 6 场全击杀，零死亡。脱战成功取消 14 次，未见提前脉冲。

[第 54 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round54.md) 落地前法师偷到充能皮肤，落地时自动命中两只构造体后被击杀。

[第 52 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round52.md) 四场零死亡，入口桥无坠落，出发等待 3542–4548 毫秒。

[第 47 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round47.md) 四场过桥未见坠落，等待 2264–4555 毫秒。

2026-12-21 [第 38 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round38.md) hn2/realm8 零死亡击杀，5 人过桥，无桥上读条。

2026-12-21 [统一回归第 37 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS.md) 2/2 零死亡击杀，10 人均过入口桥，桥上无读条，保留跟踪。

2026-12-21 [统一回归第 36 轮](../../../investigations/heroic-unified-2026-12-16/fix29/FINDINGS-round36.md) 4 场零死亡击杀。入口桥 20 人全部通过，最晚 25.027 秒，未见坠落或跟随被拒。伊洛姆战后仍场均受伤 14915，最晚 +47 秒。

2026-12-16 [英雄魔环入口复验](../../../investigations/oc-run-2026-12-16/FINDINGS.md)通过。WSL 同版 18/18，零死亡、无中止、尾王战中零脱骑。翡翠龙最低采样 43.7%。

设计：[08-整本通关与AI带队](../../../08-整本通关与AI带队-设计.md)。逐 boss 隔离记录见 [heroic-oculus](../heroic-oculus/README.md)。

**2026-12-12 home-mbp 稳定通关**：ws-oc-1212p 连续 16 场全击杀、零死亡、无中止（oc_full8g + oc_full8h，每场约 16 分钟）。阵容 ilvl 200 档。
检查点场景 `heroic-oc-run-from-varos-h5g`：Drakos、Varos 与环上 26 只怪预置已死，从 Varos 台出发，Eregos 死了算通关。

## 打法

- 精华：Drakos 死后直接发到背包（等价于找 NPC 对话）。
- 龙技能只能打 Azure Ring Captain/Guardian、Greater Ley-Whelp、Eregos（`conditions`）：构造体、Ring-Lord、Varos、Urom 都下龙步行打，龙只用来转场和打 Eregos。
- 路线 `mod-playerbots data/dungeon-routes/578-the-oculus.route`（生成：`tools/route-gen/routegen.py 578 1837,1064,937 ... --skeleton/--overrides 578-the-oculus.txt`）：
  大厅 Drakos → 飞内环东侧、步行清内环四组 → 飞外环南台、北台 → Varos 台 → 台中部 `wait` 后上龙 → Urom 外环三台（`summoned entry=27655` 开怪）→ 中心台 Urom → 上龙打 Eregos。
- 新路线能力：`fly`（组长上龙、等队员、直飞、全队下龙）；`fight=x,y,z`（坦克接怪点，放在 `hold=` 集合点前方，配合 `stay=1`）。
- 完成判据：Eregos 死亡。

## 遗留

- Eregos 战中组长偶发丢龙（约 3/100），龙单位不在采样里，原因未查明；翡翠龙低血保护试过无效已撤。下一步先补载具单位采样。
- Varos（Arcane Beam + Energize Cores）、Eregos（坦克被 Arcane Barrage 打死）各有过 1 次偶发死亡。

证据与逐批记录：[oc-run-2026-12-12](../../../investigations/oc-run-2026-12-12/FINDINGS.md)。
