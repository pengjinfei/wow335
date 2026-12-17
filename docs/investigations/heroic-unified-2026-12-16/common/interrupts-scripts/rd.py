"""Righteous Defense (31789) casts: how many mobs each took (31790 rows), and what happened in its 8 s cooldown:
melee damage on non-tank members from mobs it did not take, and whether Hand of Reckoning (62124, 8 s) was also down.
usage: rd.py <data dir>
"""
import gzip, json, sys, bisect
from pathlib import Path
from collections import defaultdict, Counter
root = Path(sys.argv[1]); T = defaultdict(Counter)
for lane in sorted(root.glob("*/realm*")):
    ev = lane / "events.tsv.gz"
    if not ev.exists(): continue
    g = "base" if lane.parent.name.startswith("r") else "fix"
    scen = json.load(open(lane / "terminal.json"))["scenario"].replace("heroic-", "").split("-run")[0]
    tank = None; members = set(); rd = []; took = []; hor = []; melee = []
    for line in gzip.open(ev, "rt", errors="replace"):
        p = line.rstrip("\n").split("\t", 7)
        if len(p) < 8: continue
        t, kind, src, dst, spell, entry, amount, text = p; t = int(t)
        if kind == "state":
            if text.startswith("tank_state:"): tank = tank or src
            elif text.startswith("resource:"): members.add(src)
        elif kind == "spell" and entry == "0":
            if spell == "31789": rd.append((t, dst))
            elif spell == "31790": took.append((t, dst))
            elif spell == "62124": hor.append(t)
        elif kind == "damage" and entry != "0" and spell == "0": melee.append((t, src, dst, int(amount)))
    mt = [m[0] for m in melee]
    for k in ((g, scen), (g, "ALL")):
        c = T[k]; c["runs"] += 1
    for t, who in rd:
        n = len({d for (tt, d) in took if abs(tt - t) <= 200})
        taken = {d for (tt, d) in took if abs(tt - t) <= 200}
        a = bisect.bisect_left(mt, t + 300); b = bisect.bisect_right(mt, t + 8000)
        late = defaultdict(int)
        for (tt, src, dst, amt) in melee[a:b]:
            if dst != tank and dst in members and src not in taken: late[src] += amt
        gap = sum(late.values())
        hor_down = any(t - 8000 < h <= t + 1500 for h in hor)
        for k in ((g, scen), (g, "ALL")):
            c = T[k]; c["rd"] += 1; c[f"took{min(n,3)}"] += 1
            c["gap4k"] += gap >= 4000; c["gap8k"] += gap >= 8000
            c["gap4k_took1"] += gap >= 4000 and n <= 1
            c["gap4k_hor_down"] += gap >= 4000 and hor_down
print("group scen runs rd took0 took1 took2 took3 | cd内未接走的怪近战非坦≥4k ≥8k | 其中只接走≤1只 | 其中制裁之手也在冷却")
for k in sorted(T):
    c = T[k]
    print(k[0], k[1], c["runs"], c["rd"], c["took0"], c["took1"], c["took2"], c["took3"], "|", c["gap4k"], c["gap8k"], "|", c["gap4k_took1"], "|", c["gap4k_hor_down"])
