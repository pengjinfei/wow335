import re
p = "run.py"; s = open(p).read()
old = "b12+: same binary + route V3: the patrol pack 655 pulled first (along 624) from (1330,-178) at 12 yd."
assert s.count(old) == 1
s = s.replace(old, old + "\nb14+: same binary + route V4 (replaces V3): 655 after 627; leader waits for the patrol on the top at 1355,-201, group held at node 602.")
sha = open("/private/tmp/hol-ro-2XFfA64O/v4.sha").read().split()[0]
s, n = re.subn(r'^PLAYERBOTS_DIFF_SHA = "[0-9a-f]{64}"', f'PLAYERBOTS_DIFF_SHA = "{sha}"', s, flags=re.M)
assert n == 1
open(p, "w").write(s)
c = open("chain6.sh").read()
for a, b in [("b12 and b13 (ws-hol-t1 + G1 S1 R1 V1 V2 V3)", "b14 and b15 (ws-hol-t1 + G1 S1 R1 V1 V2 V4)"), ("for batch in b12 b13; do", "for batch in b14 b15; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain7.sh", "w").write(c)
open("PLAN.md", "a").write("""
## b14、b15：同一二进制 + 路线 V4（替换 V3；playerbots diff %s…；用户 12-14 选了方案 B）

| 项 | 改动 | 只有它影响的计数 | 基线 b8–b13 | 期望 |
|---|---|---|---|---|
| V4 | 655 放回 627 之后；hold=节点 602 (1349.2,-210.0,48.8)、stay=1；from=(1355,-201,52)、pull=35、spotwait=90，不设 fight= | `python3 v3check.py <批>`：655 先打到非坦克、和 627 混在同一场 | 见 b8–b13 的 v3check | 0、0 |
| V4 | 同上 | `python3 steam.py <批>`：619/655 段非坦克被蒸汽冲击命中 | b10–b12 每批 619 段 7–16 次、655 段 5–14 次 | 不升 |

连续 16 场从 b14 重新算。
""" % sha[:8])
