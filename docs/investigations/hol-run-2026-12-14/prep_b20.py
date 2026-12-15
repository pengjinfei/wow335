import re, subprocess, hashlib
p = "run.py"; s = open(p).read()
old = [l for l in s.splitlines() if l.startswith("b19+: ws-hol-t2")]
assert len(old) == 1
s = s.replace(old[0], old[0] + "\nb20+: same + route V4' reverted (pack 655 group hold back to node 602).")
pb = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots"
sha = hashlib.sha256(subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=pb)).hexdigest()
s, n = re.subn(r'^PLAYERBOTS_DIFF_SHA = "[0-9a-f]{64}"', f'PLAYERBOTS_DIFF_SHA = "{sha}"', s, flags=re.M); assert n == 1
open(p, "w").write(s)
c = open("chain12.sh").read()
for a, b in [("b19 and b20 (ws-hol-t2 + routes up to V6 + navmesh 602 walkableHeight 13)", "b20 and b21 (ws-hol-t2 + routes up to V6, V4' reverted + navmesh 602 walkableHeight 13)"), ("for batch in b19 b20; do", "for batch in b20 b21; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain13.sh", "w").write(c)
open("PLAN.md", "a").write(f"""
## b20、b21：b19 的输入 + 撤回 V4'（playerbots diff {sha[:8]}…）

独立判读（子 agent，b14–b18）结论：
- 非坦克先挨打的 6 例，机制相同。627 打完、全队脱战时 ReleaseGroup 解除集合点。集合点在 583 时，领队要先走 22 码下去，队员就在这段时间里上坡拾取或跟随，撞上回来的巡逻。集合点在 602 时（b14），离 627 打完的位置只有 5 码，当场就能重新钉住，0/8。
- 连拉的 3 例：领队在 627 的拉怪点 (1346,-206) 等巡逻走远，这里离游荡的火元素 126964 只有约 18 码，被它激怒了（b14 是 0/8，b15–b18 是 13/32）。要把拉怪点挪远，需要空闲 realm 测视线，下一批再做。

| 项 | 改动 | 只有它影响的计数 | 基线 | 期望 |
|---|---|---|---|---|
| V4r | 655 的集合点从 583 改回 602 | `python3 v3check.py <批>` 的 nontank | b14（602）0/8；b15–b18 共 6/32 | 0 |
""")
