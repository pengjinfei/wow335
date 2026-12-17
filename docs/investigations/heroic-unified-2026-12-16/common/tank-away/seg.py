#!/usr/bin/env python3
"""Second-by-second view of one stretch: tank and healer position, health, combat flag, the healer's engine and what its
sampled ticks did. usage: seg.py <run dir> <start s> <end s> [--step N]"""
import gzip, math, re, sys
from pathlib import Path
import scan

rd, a, b = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
step = int(sys.argv[sys.argv.index("--step") + 1]) if "--step" in sys.argv else 1
spec = scan.roster(rd)
tank = next(g for g, s in spec.items() if s == "paladin_prot")
healer = next(g for g, s in spec.items() if s == "priest_disc")
pos, res, acts, engine, heals, hits, changes = {}, {}, {}, {}, {}, {}, []
for line in gzip.open(rd / "events.tsv.gz", "rt"):
    r = line.rstrip("\n").split("\t", 7)
    if len(r) < 8:
        continue
    s = int(r[0]) // 1000
    if s > b:
        break
    t = r[7]
    if r[1] == "state" and r[2] == healer and t.startswith("heal_strategies:0:"):
        changes.append((s, "nc" if re.search(r"[ ,]nc(,|$)", t) else "combat", "stay" if re.search(r"[ ,]stay(,|$)", t) else ("follow" if "follow" in t else "-")))
    if s < a:
        continue
    if r[1] == "damage" and r[3] == tank and r[2] not in spec:
        hits[s] = hits.get(s, 0) + int(r[6] or 0)
    elif r[1] == "state" and r[2] in spec:
        if t.startswith("pos:"):
            pos[(s, r[2])] = tuple(float(v) for v in t[4:].split(","))
        elif t.startswith("resource:"):
            m = scan.RES.search(t)
            res[(s, r[2])] = (int(m.group(1)), m.group(3) == "true", m.group(4) == "true")
        elif t.startswith("heal_actions:") and r[2] == healer:
            acts[s] = acts.get(s, "") + t.split(":", 2)[2]
        elif t.startswith("heal:") and r[2] == healer:
            heals[s] = heals.get(s, 0) + int(r[6] or 0)
print("engine changes up to the end:", [c for c in changes if c[0] >= a - 30])
eng = lambda s: next((c[1] + "/" + c[2] for c in reversed(changes) if c[0] <= s), "?")
for s in range(a, b + 1, step):
    tp, hp = pos.get((s, tank)), pos.get((s, healer))
    tr, hr = res.get((s, tank)), res.get((s, healer))
    if not (tp and hp and tr and hr):
        continue
    done = sorted(set(re.findall(r"A:([^|]+?) - OK", acts.get(s, ""))))
    tried = sorted(set(x for x in re.findall(r"A:([^|]+?) - (?:FAILED|IMPOSSIBLE|USELESS)", acts.get(s, "")) if x in
                       ("reach party member to heal", "follow", "drop target", "reach spell", "combat formation move", "move to position", "stay")))
    others = " ".join(f"{spec[g][:3]}{math.dist(pos[(s, g)], tp):.0f}" for g in spec if g not in (tank, healer) and (s, g) in pos)
    print(f"{s:5d} tank ({tp[0]:.0f},{tp[1]:.0f},{tp[2]:.0f}) hp={tr[0]:5d} {'C' if tr[1] else '-'} hit={hits.get(s, 0):5d} | healer ({hp[0]:.0f},{hp[1]:.0f},{hp[2]:.0f}) "
          f"d={math.dist(tp, hp):5.1f} {'C' if hr[1] else '-'} {eng(s):13s} healed={heals.get(s, 0):5d} ok={done} not={tried} | {others}")
