"""Defensive cooldowns relative to the upper wave start: Pain Suppression 33206, Divine Protection 498, Lay on Hands 48788, Divine Shield 642, Hand of Sac 6940, Guardian Spirit 47788, Power Word: Shield 48066, Heroism 32182/2825."""
import gzip, sys, math
from pathlib import Path
CD = {"33206": "PS", "498": "DP", "48788": "LoH", "642": "DS", "6940": "HoSac", "47788": "GS", "32182": "Hero", "2825": "BL", "48066": "PWS"}
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        at_up = t0 = None; ev = []; dead = None
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                t = int(p[0])
                if at_up is None and p[1] == "state" and p[2] == "1116" and p[7].startswith("pos:"):
                    x, y = map(float, p[7][4:].split(",")[:2])
                    if math.dist((x, y), (930.5, -18.0)) < 3: at_up = t
                if at_up and t0 is None and p[1] == "damage" and p[5] in ("36841", "36842") and t > at_up: t0 = t
                if p[1] == "spell" and p[4] in CD and at_up and t > at_up - 60000:
                    ev.append((t, CD[p[4]] + ("@T" if p[3] == "1116" else "")))
                if t0 and dead is None and p[1] == "death" and p[2] == "1116" and t < t0 + 90000: dead = t
        if t0:
            s = " ".join(f"{n}{(t-t0)/1000:+.0f}" for t, n in ev if t < t0 + 60000 and n != "PWS@T")
            pws = sum(1 for t, n in ev if n == "PWS@T" and t0 <= t < t0 + 30000)
            print(f"{b.split('/')[0]} {f.parent.name} {'TANKDEAD%+.0f' % ((dead-t0)/1000) if dead else 'ok'} pws30={pws} {s}")
