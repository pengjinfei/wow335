"""AN encounter counters from observer events, times in seconds."""
import gzip
from math import dist
from pathlib import Path
import sys

def count(path):
    start = tank = None
    doors, casts, pound, deaths = [], set(), [], []
    closest = 999
    with gzip.open(path / 'events.tsv.gz', 'rt') as stream:
        for row in stream:
            t, kind, src, dst, spell, entry, amount, detail = row.split('\t', 7)
            t = int(t) / 1000
            if detail.startswith('tank_state:'):
                tank = src
            if kind == 'death':
                deaths.append(round(t))
            if entry == '28922' and detail.startswith('creature_engage:') and start is None:
                start = t
            if start and detail.startswith('creature_engage:') and entry in {'29062','29063','29064','29096','29097','29098'}:
                doors.append(t - start)
            if start and entry == '28921' and detail.startswith('unit:pos=') and t-start < 130:
                pos = tuple(map(float, detail[9:].split()[0].split(',')))
                closest = min(closest, dist(pos, (530.42,560.003,733.225)))
            if entry == '29120' and kind == 'spell' and spell == '59432':
                casts.add(round(t, 1))
                if dst != tank:
                    pound.append((round(t,1),dst))
    print(path.parent.name, path.name, 'closest', round(closest,1), 'last/adds after 130s',
          round(max(doors, default=0)), sum(t>130 for t in doors), 'Pound',len(casts),pound,'deaths', deaths)

for arg in map(Path, sys.argv[1:]):
    for lane in sorted(arg.glob('realm*')) or [arg]:
        count(lane)
