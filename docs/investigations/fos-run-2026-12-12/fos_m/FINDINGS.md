# fos_m（ws-fos-1212i：M 风暴阶段屏蔽 flee + Wailing 临时诊断）2026-12-13

8/8 击杀，0 团灭，1 人死亡（realm8 Devourer，非被点名者，挨 4 跳光束 + Well of Souls）。

- M：非坦克未被恐惧时离 boss >4 码的样本 10/346（fos_k2 41/324）；Bronjahm 段 0 死。保留。
- Wailing：6 次，被点名者 1–3 跳、0 死；其他人只有 realm4 1 跳、realm8 4 跳（死 1）。
- 诊断 fos-wail-diag：
  - 被点名者开扫后确实在移动（12 码处约 6 码/秒、每秒绕 30°），但在相对 boss 朝向 12–35° 时仍有命中记录；锥形是 5°（spell_cone，度数正确换算），68875/68899 没有 TRACK_TARGET 属性，光束不追踪人。Bot 侧 1 秒采样和毫秒命中对不齐，原因未定。
  - Wailing 期间离目标点 >2.5 码的移动请求有 40–65% 被"上一次移动还没走完"拒绝（同为 FORCED），但这时人一直在走旧目标，不是主因。
  → 下一批 fos_beam 在核心 Devourer 脚本加临时诊断 fos-wail-beam：每跳记录光束朝向和每个玩家相对光束的角度、距离（Server.log），用来对上命中。
