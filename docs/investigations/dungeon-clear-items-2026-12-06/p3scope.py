#!/usr/bin/env python3
"""Which chain pulls could a pull-chase leash (doc 09 P3) touch?

For every fight (segments.fights), the route items engaged after the first one are "chained". For each chained item
report: seconds after the opener, who it engaged on (tank or not), and whether the tank logged "reach pull" (walking
at a pull target that is out of range) in the 3 s before. P3 only governs that walk; a chain with no reach pull in the
window came from the fight itself (knockback, chasing a mob in combat, a member walking close).

usage (repo root): p3scope.py --route <file.route> <batch dir>...
"""
import argparse
import bisect
import collections
import gzip
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/runlab"))
import segments  # noqa: E402

WINDOW_MS = 3000


def reach_in_window(times, t):
    i = bisect.bisect_left(times, t - WINDOW_MS)
    return i < len(times) and times[i] <= t


assert reach_in_window([1000, 5000], 3500) and not reach_in_window([100, 5000], 3500)


def run(events, by_spawn):
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events, "rt")]
    tank = next((r[2] for r in rows if r[1] == "state" and r[7].startswith("tank_state:") and " mt=true" in r[7]), None)
    tank_name = None
    reach, first = [], {}
    for r in rows:
        if r[1] != "state":
            continue
        if r[2] == tank and r[7].startswith("tank_actions:") and "A:reach pull" in r[7]:
            reach.append(int(r[0]))
        elif r[7].startswith("creature_engage"):
            m = segments.SPAWN.search(r[7])
            item = by_spawn.get(m[1]) if m else None
            if item and item not in first:
                victim = r[7].split("victim=", 1)[1].split(" ", 1)[0]
                first[item] = (int(r[0]), victim)
    # the tank's name: the victim most often named in engages that happened during a reach pull
    names = collections.Counter(v for t, v in first.values() if reach_in_window(reach, t))
    tank_name = names.most_common(1)[0][0] if names else None
    out = []
    for start, end, items, _ in segments.fights(events, by_spawn, {}):
        inside = sorted((first[i][0], i) for i in items if i in first)
        for t, item in inside[1:]:
            out.append((inside[0][1], item, (t - inside[0][0]) / 1000, first[item][1] == tank_name,
                        reach_in_window(reach, t)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--route", required=True)
    ap.add_argument("batches", nargs="+")
    args = ap.parse_args()
    by_spawn, _, _ = segments.load_route(args.route)
    for batch in args.batches:
        files = sorted(Path(batch).glob("realm*/events.tsv.gz"))
        rows = [x for ev in files for x in run(ev, by_spawn)]
        rp = [x for x in rows if x[4]]
        print(f"\n## {batch} ({len(files)} runs): chained {len(rows)}, reach pull in the 3 s before {len(rp)}")
        for o, k, dt, on_tank, _ in sorted(rp, key=lambda x: (x[0], x[1])):
            print(f"  {o} -> {k}  +{dt:.1f}s  on {'tank' if on_tank else 'other'}")


if __name__ == "__main__":
    main()
