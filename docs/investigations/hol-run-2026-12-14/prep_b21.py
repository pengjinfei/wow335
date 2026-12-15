import re, subprocess, hashlib
p = "run.py"; s = open(p).read()
old = [l for l in s.splitlines() if l.startswith("b20+:")]
assert len(old) == 1
s = s.replace(old[0], old[0] + "\nb21+: same + route V7 (579 hold onto the ramp; pack 655 fight= at node 619).")
pb = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots"
sha = hashlib.sha256(subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=pb)).hexdigest()
s, n = re.subn(r'^PLAYERBOTS_DIFF_SHA = "[0-9a-f]{64}"', f'PLAYERBOTS_DIFF_SHA = "{sha}"', s, flags=re.M); assert n == 1
open(p, "w").write(s)
c = open("chain13.sh").read()
for a, b in [("V4' reverted + navmesh", "V4' reverted, V7 + navmesh"), ("for batch in b20 b21; do", "for batch in b21 b22; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain14.sh", "w").write(c)
open("PLAN.md", "a").write(f"""
## b21、b22：b20 的输入 + V7（playerbots diff {sha[:8]}…）

| 项 | 改动 | 只有它会动的计数 | 基线 | 期望 |
|---|---|---|---|---|
| V7a | 579 集合点和节点 549 从 1340.7 西移到 1339.0（坡道网格东边缘外 0.1 码，新网格把人吸到坡下 z 20.1） | 579 集合点附近 z<25 停留超过 10 秒的场次：`python3 pitdrop.py <批> \\| grep -c "to=(13[34][0-9]\\.[0-9],-212\\.[0-9],20"` | b18 2、b19 1（旧网格 b12–b17 都是 0） | 0 |
| V7b | 655 加 fight=节点 619（离 602 集合点 16 码，和 627 的间距相同） | 巡逻 126954/5 的蒸汽冲击打中非坦克：`python3 /private/tmp/hol-ro-2XFfA64O/steamsrc.py <批>` 里 spawn 126954/126955 的合计 | b16–b19 每批 31/41/38/42 | <15 |
""")
