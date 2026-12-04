# 拉怪射程余量（2026-11-17）

依据：regress-1117-FINDINGS.md「根因追查（B）」——坦克靠近到 29.501 码停下，IsWithinPullRange 要求 ≤29.5，reach pull 目的地重复被拒，拉怪死循环；魔枢 644 卡住期间队伍惊动 726，0/5。
改动（唯一变量）：PullActions.cpp GetPullReachDistance 再减 1 码，靠近终点落在射程内。二进制 ws-pullmargin-1117。
指标：644 在 726 之前被开（坦克首个拉怪技能命中 644 的时间、726 首次 engage 时间）；单次拉怪 reach-pull 连续失败 ≥5 次的处数（回归批魔枢有 407/644）；整本击杀数（参考）。
风险：所有副本拉怪点前移 1 码，可能更靠近相邻组；之后对 AN/HoL/FoS/UP 各 5 场回归。
