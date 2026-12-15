import re
p = "run.py"; s = open(p).read()
old = "b16+: same binary + route V4' on top: pack 655's group hold 602 -> 583 (Steam Blast range)."
assert s.count(old) == 1
s = s.replace(old, old + "\nb17+: same binary + route V6 on top: pack 1180's group held at node 1168.")
sha = open("/private/tmp/hol-ro-2XFfA64O/v6.sha").read().split()[0]
s, n = re.subn(r'^PLAYERBOTS_DIFF_SHA = "[0-9a-f]{64}"', f'PLAYERBOTS_DIFF_SHA = "{sha}"', s, flags=re.M)
assert n == 1
open(p, "w").write(s)
c = open("chain9.sh").read()
for a, b in [("b16 and b17 (ws-hol-t1 + G1 S1 R1 V1 V2 V4 V5 V4')", "b17 and b18 (ws-hol-t1 + G1 S1 R1 V1 V2 V4 V5 V4' V6)"), ("for batch in b16 b17; do", "for batch in b17 b18; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain10.sh", "w").write(c)
open("PLAN.md", "a").write("""
## b17、b18：同一二进制 + V4 + V5 + V4' + V6（playerbots diff %s…）

b15（V5）：8/8 击杀，2 死。V5 两个计数都是 0（`hold1160` 先开到非坦克 0 场，`p1205` 连带 1230 0 场）。
- 死亡 1：艾欧纳的火花，跟着坦克走进火花里。b1–b15 只有这一次，不改，继续计数 `count.py` 的 arcing。
- 死亡 2：1180 开到了盗贼。

| 项 | 改动 | 只有它影响的计数 | 基线 | 期望 |
|---|---|---|---|---|
| V6 | 1180 加 `hold=` 节点 1168 和 `pull=30`，全队在节点 1168 等、坦克单独拉 | `python3 first_open.py p1180=126911,126928,126929 <批>` | b5–b15 共 88 场 5 场 | 0 |

连续 16 场从 b17 重新算。
""" % sha[:8])
