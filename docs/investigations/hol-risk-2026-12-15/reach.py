"""700 pull gate at the two surveyed points. Count pre-engage samples, not unique pulls."""
import csv
import gzip
import math
import re
import sys
from pathlib import Path


def distances(path):
    starts, positions, fire = {}, [], None
    steam, recent = [], []
    with gzip.open(path, 'rt') as lines:
        for line in lines:
            t, k, src, dst, spell, entry, value, x = line.rstrip('\n').split('\t', 7)
            if k == 'damage' and spell == '59141' and int(value) > 0:
                steam.append((int(t), dst))
            if x.startswith('creature_engage:'):
                spawn = int(re.search(r'spawn_id=(\d+)', x)[1])
                if spawn in (126947, 126948, 126959, 126982):
                    if spawn == 126982 and spawn not in starts:
                        recent = [int(t) - ms for ms, who in steam if who == dst and 0 <= int(t) - ms <= 2000]
                    starts.setdefault(spawn, int(t))
                    if spawn == 126959:
                        fire = src
                    if len(starts) == 4:
                        break
            elif entry == '28584' and x.startswith('unit:pos=') and 'alive=true combat=false' in x:
                positions.append((src, int(t), tuple(map(float, x[9:].split()[0].split(',')))))
    assert len(starts) == 4, path
    left = min(starts[126947], starts[126948], starts[126959]) - 3000
    right = min(starts[126959], starts[126982])
    pts = [p for s, t, p in positions if s == fire and left <= t < right]
    result = [int(starts[126959] > starts[126982]), len(pts)]
    # Object.cpp GetDistance subtracts both combat reaches. Neither line of sight nor spell range is tested.
    for spot in ((1340.7, -127.6, 56.71), (1332, -131, 56.09)):
        ds = [math.dist(spot, p) - 1.5 - 1 for p in pts]
        result.extend([round(min(ds), 2) if ds else '', round(max(ds), 2) if ds else '',
                       sum(d <= 42 for d in ds)])
    return result + [len(recent), min(recent) if recent else '']


if __name__ == '__main__':
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow('batch realm fire_after_boss samples old_min old_max old_in west_min west_max west_in steam2s last_ms'.split())
    for batch in map(Path, sys.argv[1:]):
        for p in sorted(batch.glob('realm*/events.tsv.gz')):
            out.writerow([batch.name, p.parent.name, *distances(p)])
