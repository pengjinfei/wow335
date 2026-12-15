import re, subprocess, hashlib
p = "run.py"; s = open(p).read()
old = [l for l in s.splitlines() if l.startswith("b18: same binary and route + map 602 navmesh")]
assert len(old) == 1
s = s.replace(old[0], old[0] + "\nb19+: ws-hol-t2 = t1 + S2 (HoL layer: Spark dodge takes the most central of the steps 14 yd or more off the Sparks, not the farthest).")
s, n = re.subn(r'^BINARY = CORE / "var/bin/ws-hol-t1"', 'BINARY = CORE / "var/bin/ws-hol-t2"', s, flags=re.M); assert n == 1
s, n = re.subn(r'^BINARY_SHA = "[0-9a-f]{64}"', 'BINARY_SHA = "96b689499c9b839f38381c9bfa34ad35ec5e66bd4bc429fbaa67c200adb4d712"', s, flags=re.M); assert n == 1
pb = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots"
sha = hashlib.sha256(subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=pb)).hexdigest()
s, n = re.subn(r'^PLAYERBOTS_DIFF_SHA = "[0-9a-f]{64}"', f'PLAYERBOTS_DIFF_SHA = "{sha}"', s, flags=re.M); assert n == 1
open(p, "w").write(s)
c = open("chain11.sh").read()
for a, b in [("b18 alone (ws-hol-t1 + G1 S1 R1 V1 V2 V4 V5 V4' V6 + navmesh 602 walkableHeight 13)", "b19 and b20 (ws-hol-t2 + routes up to V6 + navmesh 602 walkableHeight 13)"), ("for batch in b18; do", "for batch in b19 b20; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain12.sh", "w").write(c)
open("PLAN.md", "a").write(f"""
## b19、b20：ws-hol-t2（t1 + S2）+ 路线到 V6 + 新导航网格（playerbots diff {sha[:8]}…）

b17（V6）：8/8 击杀，1 死（艾欧纳火花）。V6 达标：`first_open p1180` 为 0。
S2：b15 r4、b17 r1 两次火花死亡，倒推看是同一种情况（`sparkgeo.py`）。躲避每一步都选"离火花最远"的点，结果死者一路跑到大厅边界：b17 是北墙 y -240，b15 是南侧未清怪群 30 码禁区的边上 y -282。到了边界只能在东西 7–8 码里来回躲，又离治疗 43–55 码，挨烧的 8 秒里没加上血。
改法（只在 HoL 层，`DispersePositionAction`）：离火花 14 码以上的步子都算一样安全，在其中选最靠近牵引中心（治疗或艾欧纳）的一步，相当于绕着治疗兜圈子；只有没有哪一步能到 14 码时，才照旧选最远的。

| 项 | 改动 | 只有它影响的计数 | 基线 b12–b17 | 期望 |
|---|---|---|---|---|
| S2 | 火花躲避取点 | `python3 sparkfar.py <批>`：Arcing Burn 打中非坦克 / 其中离治疗超过 40 码的 | 42–201 / 5–73 | 后者明显下降，前者不升 |
""")
