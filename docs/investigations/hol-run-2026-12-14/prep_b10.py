import re
p = "run.py"; s = open(p).read()
old = "b8+: same binary + route V1: fight= for packs 579 (node 567), 627 and 655 (1355,-201) - Steam Blast cone off the group."
assert s.count(old) == 1
s = s.replace(old, old + "\nb10+: same binary + route V2: packs 627/655 fight= node 602, hold= node 583 - off pack 655's patrol.")
s, n = re.subn(r'^PLAYERBOTS_DIFF_SHA = "[0-9a-f]{64}"', 'PLAYERBOTS_DIFF_SHA = "6cf678f09960feb4a045c75a96d3645de25a69b64027de4dd8ac9019fe1734a6"', s, flags=re.M)
assert n == 1
open(p, "w").write(s)
c = open("chain4.sh").read()
for a, b in [("b8 and b9 (ws-hol-t1 + G1 S1 R1 V1)", "b10 and b11 (ws-hol-t1 + G1 S1 R1 V1 V2)"), ("for batch in b8 b9; do", "for batch in b10 b11; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain5.sh", "w").write(c)
open("PLAN.md", "a").write("""
## b10、b11：同一二进制 + 路线 V2（playerbots diff 6cf678f0…）

| 项 | 改动 | 只有它影响的计数 | 基线 | 期望 |
|---|---|---|---|---|
| V2 | 627/655 fight=节点 602 (1349.2,-210.0,48.8)，hold=节点 583 (1348.6,-226.0,39.6) | `python3 p655.py <批>`：655 直接开到非坦克身上的场次 | b2–b9 共 8/72（b8–b9 3/16） | 0 |
| V2 | 同上 | `python3 steam.py <批>`：583–655 段非坦克被蒸汽冲击命中 | b8 23、b9 54（583/619/635/655 合计） | 不升 |

视线：583→602 true（b8 后探针）。巡逻线 1% 分位距离：近战站位 @T 19.3 码，@602 23.0 码。连续 16 场从 b10 重新算。
""")
