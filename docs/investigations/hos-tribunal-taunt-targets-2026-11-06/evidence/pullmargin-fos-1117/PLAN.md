# 拉怪射程余量回归 fos（2026-11-17）

唯一变量：PullActions.cpp GetPullReachDistance 再减 1 码（ws-pullmargin-1117），见 ../pullmargin-nexus-1117/PLAN.md。
指标：整本击杀数与团灭段（segments.py）对比 regress-fos-1117；单次拉怪 reach pull 连续失败 ≥5 次的处数；新增连带拉怪（拉怪点前移 1 码的风险）。
