# pos_appr2：Tyrannus 远程回射程走穿越冰面最少的路（2026-12-09，home-mbp）

- 依据：合并后 Tyrannus 段死亡几乎都是远程离 Tyrannus 30–56 码、站在冰面场里（10 s 吃 17–25k）：pos_dflos r7、pos_dflos2 r1、pos_glac r6/r7、pos_glac2 r7。38cbd472 的绕行只在找到完全不碰冰面的路时生效，冰面连片时退回默认直线穿越。
- 改动（唯一变量，ApproachAroundPatches）：候选落点扩到射程边缘、−6、−12 码三圈，±180° 每 15°；落点在冰面里的跳过；按"穿越冰面数 ×100 + 路程"取最小；直线无冰面时不改变行为。
- 输入：ws-pos-appr2（sha 39a25493…）= a3868277 + 本改动；路线 1f19fe44…。
- 指标：Tyrannus 段远程死亡（tyrdeath.py）、远程冰面跳数（icy.py，对比 pos_glac/glac2）；整本击杀与零死亡。
- 风险：落点频繁改变来回走；走到坦克另一侧。
