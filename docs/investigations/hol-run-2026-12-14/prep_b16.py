import re
p = "run.py"; s = open(p).read()
old = "b15+: same binary + route V5: packs 1143 fought at the 1160 hold, 1205/1221 at node 1168 (off the Vanguard patrols)."
assert s.count(old) == 1
s = s.replace(old, old + "\nb16+: same binary + route V4' on top: pack 655's group hold 602 -> 583 (Steam Blast range).")
sha = open("/private/tmp/hol-ro-2XFfA64O/v4p.sha").read().split()[0]
s, n = re.subn(r'^PLAYERBOTS_DIFF_SHA = "[0-9a-f]{64}"', f'PLAYERBOTS_DIFF_SHA = "{sha}"', s, flags=re.M)
assert n == 1
open(p, "w").write(s)
c = open("chain8.sh").read()
for a, b in [("b15 and b16 (ws-hol-t1 + G1 S1 R1 V1 V2 V4 V5)", "b16 and b17 (ws-hol-t1 + G1 S1 R1 V1 V2 V4 V5 V4')"), ("for batch in b15 b16; do", "for batch in b16 b17; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain9.sh", "w").write(c)
open("PLAN.md", "a").write("""
## b16、b17：同一二进制 + V4 + V5 + V4'（playerbots diff %s…）

| 项 | 改动 | 只有它影响的计数 | 基线 | 期望 |
|---|---|---|---|---|
| V4' | 655 的集合点从节点 602 移到 583（离坦克等巡逻的位置 25.8 码，583 到 T 视线为 true） | `python3 steam655.py <批>`：655 巡逻的蒸汽冲击打中非坦克 | b10–b13 每批 9–18 次，b14 54 次 | ≤ 18 |

V5 的计数照旧（`hold1160.py`、`p1205.py`）。b15 只有 V5，没有 V4'。连续 16 场从 b16 重新算（b15 若零死亡也不计入）。
""" % sha[:8])
