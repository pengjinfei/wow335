#!/usr/bin/env python3
"""Violet Hold: how long after a Portal Guardian or Keeper appears the tank has it, and what its squads do meanwhile.
usage: keeper.py <data dir> [batch glob] [--list]
Per keeper: seconds from its first sample to its first engage. Squads stepping out before that (20 s, 40 s, ...) meet
a group still walking in: per such squad, whether its first victim was the tank; non-tank deaths within 6 s."""
import collections, glob, gzip, json, sys
KEEPERS = {"30660", "30695", "30893"}
ADDS = {"30661", "30961", "30662", "30962", "30663", "30918", "30664", "30963"}
args = [a for a in sys.argv[1:] if not a.startswith("--")]
tot = collections.Counter(); delays = []
for lane in sorted(glob.glob(f"{args[0]}/{args[1] if len(args) > 1 else '*'}/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
            continue
    except (OSError, ValueError, KeyError, IndexError):
        continue
    tot["runs"] += 1
    tank, seen, engaged, eng, deaths = None, {}, {}, [], []
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        t = int(c[0]) / 1000
        if c[7].startswith("pos:") and tank is None:
            tank = int(c[2])
        elif c[5] in KEEPERS and c[7].startswith("unit:"):
            seen.setdefault(c[2], t)
        elif c[5] in KEEPERS and c[7].startswith("creature_engage:"):
            engaged.setdefault(c[2], t)
        elif c[5] in ADDS and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
            eng.append((t, int(c[3])))
        elif c[1] == "death" and tank is not None and c[2].isdigit() and tank < int(c[2]) <= tank + 4:
            deaths.append(t)
    for k, t0 in seen.items():
        t1 = engaged.get(k)
        if t1 is None:
            continue
        d = t1 - t0
        delays.append(d)
        tot["keepers"] += 1
        late = d >= 15
        tot["keepers engaged 15 s or later"] += late
        # squads of this keeper before it was engaged or within 3 s after
        first = {}
        for t, v in eng:
            n = int((t - t0 + 3) // 20)          # which 20 s squad
            if n >= 1 and t <= t1 + 3:
                first.setdefault(n, (t, v))
        for n, (t, v) in first.items():
            tot["squads out before the keeper was held"] += 1
            tot[".. first on non-tank"] += v != tank
            died = any(0 <= x - t < 6 for x in deaths)
            tot[".. non-tank death within 6 s"] += died
            if "--list" in sys.argv:
                print(f"{'/'.join(lane.split('/')[-2:])} keeper at {t0:.0f} s held after {d:.0f} s, squad {n} engaged {t:.1f} s on {'tank' if v == tank else 'abcde'[v - tank] if 0 <= v - tank < 5 else '?'}{' DIED' if died else ''}")
delays.sort()
print(" ".join(f"[{k}]={v}" for k, v in tot.items()))
if delays:
    print("seconds to hold a keeper: median %.0f, p90 %.0f, max %.0f" % (delays[len(delays)//2], delays[int(len(delays)*.9)], delays[-1]))
