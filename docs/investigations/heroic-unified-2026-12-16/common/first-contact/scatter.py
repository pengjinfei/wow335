"""How far followers settle from a standing leader, out of combat (each second the tank has stood 4 s and the member 2 s).
usage: scatter.py <batch>..."""
import collections, gzip, math, sys
from pathlib import Path
D = Path("/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16")
hist = collections.Counter(); n = 0
for b in sys.argv[1:]:
    for lane in sorted((D / b).glob("realm*")):
        tank = None; pos = collections.defaultdict(dict); fight = {}
        for line in gzip.open(lane / "events.tsv.gz", "rt"):
            p = line.rstrip("\n").split("\t", 7)
            if len(p) < 8 or p[1] != "state": continue
            t = int(p[0]) // 1000; text = p[7]
            if text.startswith("tank_state:") and tank is None: tank = p[2]
            elif text.startswith("pos:"): pos[p[2]][t] = tuple(map(float, text[4:].split(",")))
            elif text.startswith("team_stage:"): fight[t] = text.startswith("team_stage:fighting")
        if not tank: continue
        tp = pos[tank]
        for m, mp in pos.items():
            if m == tank: continue
            for t, q in mp.items():
                if fight.get(t, True) or any(fight.get(t - k, True) for k in range(1, 5)): continue
                if any(t - k not in tp or math.dist(tp[t - k][:2], tp[t][:2]) > 0.3 for k in range(1, 5)): continue
                if any(t - k not in mp or math.dist(mp[t - k][:2], q[:2]) > 0.3 for k in range(1, 3)): continue
                d = math.dist(tp[t][:2], q[:2])
                if d > 40: continue
                hist[min(20, int(d))] += 1; n += 1
acc = 0
for k in sorted(hist):
    acc += hist[k]; print(f"{k:>3} yd  {hist[k]:>7}  {100*hist[k]/n:5.1f}%  cum {100*acc/n:5.1f}%")
