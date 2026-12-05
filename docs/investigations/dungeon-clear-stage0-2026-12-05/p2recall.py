"""Recall of routecheck --estimate on chain pulls seen in archives (oracles pulls: route packs whose first contacts are <= 3 s apart). Run from the repo root: p2recall.py <route> <map> <ro defaults> <batch dir>..."""
import sys, collections, itertools
from pathlib import Path
sys.path.insert(0, 'tools/runlab')
import routecheck, segments, oracles
route, map_id, defaults, *batches = sys.argv[1:]
packs = routecheck.parse_route(route)
owner = {g: p["key"] for p in packs for g in p["spawns"]}
pred = collections.defaultdict(set)
size = {}
for p, counted, weight, patrols in routecheck.estimate(packs, routecheck.map_creatures(defaults, map_id)):
    pred[p["key"]] = {owner[g] for g in counted | patrols if g in owner} - {p["key"]}
    size[p["key"]] = (len(counted), weight)
by_spawn, by_entry, along = segments.load_route(route)
seen = collections.Counter()
for b in batches:
    for ev in sorted(Path(b).glob('realm*/events.tsv.gz')):
        o = oracles.scan(ev)
        for pl in o["pulls"]:
            items = {by_spawn.get(o["spawn"].get(e, ("0", ""))[0]) or by_entry.get(o["spawn"].get(e, ("", ""))[1]) for e in pl["enemies"]}
            routed = sorted(i for i in items if i and i.startswith(("pack ", "boss ")))
            for a, c in itertools.combinations(routed, 2):
                seen[(a, c)] += 1
hit = 0
for (a, c), n in sorted(seen.items(), key=lambda kv: -kv[1]):
    ok = c in pred[a] or a in pred[c]
    hit += ok
    print(f"{a} + {c}: {n} fights, predicted={'yes' if ok else 'NO'}")
print(f"recall {hit}/{len(seen)} pairs")
flagged = sum(1 for k in pred if pred[k])
print(f"packs with a predicted chain: {flagged}/{len(pred)}")
tot = sum(seen.values()); got = sum(n for (a, c), n in seen.items() if c in pred[a] or a in pred[c])
print(f"weighted by pulls: {got}/{tot}")
