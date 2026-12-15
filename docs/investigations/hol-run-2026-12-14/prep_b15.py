import re
p = "run.py"; s = open(p).read()
old = "b14+: same binary + route V4 (replaces V3): 655 after 627; leader waits for the patrol on the top at 1355,-201, group held at node 602."
assert s.count(old) == 1
s = s.replace(old, old + "\nb15+: same binary + route V5: packs 1143 fought at the 1160 hold, 1205/1221 at node 1168 (off the Vanguard patrols).")
sha = open("/private/tmp/hol-ro-2XFfA64O/v5.sha").read().split()[0]
s, n = re.subn(r'^PLAYERBOTS_DIFF_SHA = "[0-9a-f]{64}"', f'PLAYERBOTS_DIFF_SHA = "{sha}"', s, flags=re.M)
assert n == 1
open(p, "w").write(s)
c = open("chain7.sh").read()
for a, b in [("b14 and b15 (ws-hol-t1 + G1 S1 R1 V1 V2 V4)", "b15 and b16 (ws-hol-t1 + G1 S1 R1 V1 V2 V4 V5)"), ("for batch in b14; do", "for batch in b15 b16; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain8.sh", "w").write(c)
open("PLAN.md", "a").write("""
## b15、b16：同一二进制 + 路线 V4 + V5（playerbots diff %s…）

b14：8/8 击杀，3 死，全死在泰坦神铁先锋手下。V4 达标（`v3check` 非坦克 0、连拉 0）。

| 项 | 改动 | 只有它影响的计数 | 基线 | 期望 |
|---|---|---|---|---|
| V5a | 1143 两只构造体从 (1072,-232) 拉回 1160 集合点 (1072,-245) 打 | `python3 hold1160.py <批>`：1160 先开到非坦克的场次 | b11–b14 共 32 场 2 场（都死） | 0 |
| V5b | 1205、1221 拉回节点 1168 打 | `python3 p1205.py <批>`：1230 巡逻在 1205 开打后 40 秒内被拉起 | b9–b14 共 48 场 3 场（1 死） | 0 |

视线（realm 8，两遍法）：from 点到各目标、集合点到 from 点都是 true。
熔渣坑没动：坡脚 (1343,-203) 一带坑面 z 23.2 缺地板，往下落到 z 20.14 那一层，坦克会在下面看不见上面的熔渣。下一项处理。
""" % sha[:8])
