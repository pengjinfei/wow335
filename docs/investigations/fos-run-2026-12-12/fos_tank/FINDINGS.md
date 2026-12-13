# fos_tank（ws-fos-1212a，2026-12-12 22:05–22:34，home-mbp 8 路）

改动 A：Devourer Wailing Souls 坦克也绕到背后（FoSActions.cpp 去掉 !IsTank）。

- 整本 8/8 击杀、0 团灭、2 死（1267–1352 s）。
- **Devourer 0 死**（历史 16 场 8 场有死亡、17 死）。Wailing 只在 3 场出现（其余 65 s 前已击杀）：
  坦克吃 5 / 2 / 0 跳（基线 4 次 17–23 跳、3 死）；非坦克 1–3 跳，与基线持平。保留 A。
  realm2 坦克 5 跳（18k）略高于 ≤3 的目标，未细查。
- 死亡 1：realm1 Bronjahm 风暴阶段，治疗 1142 在 902.5 s 被 Fear 68950 从 7.6 码吓到 23 码，Soulstorm 10.9k + Magic's Bane 9.8k。
  与历史 5/5 同机制，下一批的战栗图腾（D）针对它。
- 死亡 2：realm6 573 s pack 732（坡道四守卫）盗贼 1123：Shield of Bones 5.1k + Bone Volley 4.4k + Drain Life 4.1k + Frost Nova 3.0k，
  距坦克 6 码不变。未查（待办）。
  复查：治疗不缺蓝（16–19k），在奶全队（坦克、自己、法师、萨满都在掉血），对盗贼 559.8、562.8 两次后下一次 571.0 才到；
  最后一击是 Bonecaster 骨盾破裂（70208，单体，target 6）5.1k，Bone Volley（70206，30 码群伤）两轮。
  历史 18 场 pack 732 零死亡，26 场仅此 1 次，按总量型尾部记录；复现再查“近战打破骨盾吃爆炸”是否可避。
