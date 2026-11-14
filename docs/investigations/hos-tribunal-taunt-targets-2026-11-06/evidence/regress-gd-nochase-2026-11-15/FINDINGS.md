# 古达克 heroic-gd-run-h5g 回归（ws-hos-nochase-1115，D5 不追走开的巡逻怪）

二进制 sha256 fb8f25fd2667590e9b336fdfb122dff2a1f72ee245fd5e3b35360c7d7cfab94e，入口整本 5 场。

    CLOSED 1 2518	2026-11-15 01:19:45	1788429741	kill	1899882	1	boss state completion
    CLOSED 2 2496	2026-11-15 01:18:08	1788429719	kill	1793563	0	boss state completion
    CLOSED 3 2510	2026-11-15 01:20:28	1788429733	kill	1922072	0	boss state completion
    CLOSED 4 2512	2026-11-15 01:18:58	1788429736	kill	1820066	0	boss state completion
    CLOSED 5 2474	2026-11-15 01:21:26	1788429697	kill	1957313	0	boss state completion

- 结果 5/5 击杀（列：realm、run、结束时间、kill、时长 ms、死亡数）。
- 五个 realm 的 Playerbots.txt.gz 里 `route stalled` 都是 0，没有拉怪超时后的卡住。
- 历史基线：入口整本 7 次击杀；这次没有退化。
- 没有做的：没有逐条统计连带开怪，也没有逐条对照 `pull action - FAILED` 的历史计数（这是每 tick 的重试行，量级和场次长度相关）。
