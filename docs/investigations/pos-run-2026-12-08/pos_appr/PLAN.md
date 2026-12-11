# pos_appr：Tyrannus 远程绕开冰面回到射程（2026-12-09，home-mbp）

- 依据：萨满 Rimefang 冰面死亡 pos_conf r8（×2）、pos_merge r4（×2）、r7：Forceful Smash 把坦克击退约 20 码、Tyrannus 跟过去，萨满离坦克 30–45 码，直线走回射程穿过冰面（69628，减速 76%、约 2.5k/s），16k 血 8 s 内死；复生在冰面里再死。
- 改动（唯一变量，TyrannusAction::ApproachAroundPatches）：远程离 Tyrannus（治疗离主坦克）超过射程（SpellDistance/HealDistance − 4，再 +3 余量）且直线落点或路线穿过冰面时，在射程边缘 ±120° 内找落点与路线都离冰面 ≥8.5 码的最近点走过去；直线无冰面或找不到时不改变行为。
- 输入：ws-pos-appr（sha a8d87ba7…）= ea97d327 + 本改动；路线 1f19fe44…。
- 指标：Rimefang 段远程（M/S/P）冰面跳数与伤害（icy.py）、冰面死亡；Tyrannus 段远程离 boss 距离；整本击杀与零死亡（对比合并后 15/16、9/16）。
- 风险：绕路更久离开射程，输出/治疗下降；落点在坦克另一侧被 Forceful Smash 波及。
