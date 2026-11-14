# 达克萨隆要塞 heroic-dtk-run-h5g 回归（ws-hos-nochase-1115，D5 不追走开的巡逻怪）

二进制 sha256 fb8f25fd2667590e9b336fdfb122dff2a1f72ee245fd5e3b35360c7d7cfab94e，入口整本 5 场。

    CLOSED 1 2519	2026-11-15 01:50:56	1788429742	kill	1748647	1	boss state completion
    CLOSED 2 2497	2026-11-15 01:50:25	1788429720	kill	1709717	0	boss state completion
    CLOSED 3 2511	2026-11-15 01:54:27	1788429734	kill	1945234	1	boss state completion
    CLOSED 4 2513	2026-11-15 01:50:04	1788429737	kill	1672462	0	boss state completion
    CLOSED 5 2475	2026-11-15 01:50:45	1788429698	kill	1701508	0	boss state completion

- 结果 5/5 击杀（列：realm、run、结束时间、kill、时长 ms、死亡数）。
- 五个 realm 的 Playerbots.txt.gz 里 `route stalled` 都是 0，没有拉怪超时后的卡住。
- 历史基线：入口整本 4/4；这次没有退化。
- 没有做的：没有逐条统计连带开怪，也没有逐条对照 `pull action - FAILED` 的历史计数（这是每 tick 的重试行，量级和场次长度相关）。
