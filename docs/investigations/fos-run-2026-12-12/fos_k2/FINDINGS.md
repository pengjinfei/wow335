# fos_k2（ws-fos-1212h：K2 Wailing 正面者等距绕行，每步 60°）2026-12-13

8/8 击杀，0 团灭，6 次死亡事件（realm5 4、realm6 2）。

- Wailing：4 次，被点名者 3/2/5/5 跳，死 2 次（realm5、realm6）；其他人全部 0 跳。K2 没修好。
  - realm6 被点名者在 32 码处，开扫后每秒只移动约 2 码（应为 7 码/秒），光束同向转、追上他。
  - realm5 被点名者在 7.1 码处，开扫后 2 秒原地不动。
  - 两人的动作记录都是开扫时一次 `devourer of souls - OK`，之后每 tick `FAILED`，中间穿插施法（lava burst 这类读条法术能放出去，说明当时没在移动）。
  - boss 身上 68875/68899 光环在扫的全过程都存在（events aura:on），所以不是"没识别到 Wailing"。FAILED 的具体分支看不出来 → 下一批加临时诊断 fos-wail-diag（MoveTo 结果、isMoving、CanMove、当前法术、上次移动的剩余等待时间）。
- Bronjahm：realm5 治疗 1127 在离 boss 2–4.2 码之间来回挪了 8 秒、一个法术没放（50% 血），被 Magic's Bane 10.3k 打死；随后两个 DPS 在没治疗的情况下死于 Magic's Bane。
  - 原因：L 每 tick 把人拉回 4 码内，治疗的 flee（离贴身敌人远一点）再把他推出去；全场治疗 flee OK 62 次。L 引入的抖动。
  - → M：风暴阶段屏蔽 FleeAction。计数：stackosc.py 的 out_of_stack（非坦克未被恐惧时离 boss >4 码的 1 秒样本），本批 41/324。
- Magic's Bane 是全队伤害（每次 5 人都挨，7.5–11k），每 10–15 秒一次。
