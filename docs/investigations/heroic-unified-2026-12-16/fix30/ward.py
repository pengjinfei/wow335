"""Fear Ward availability and first fear of the priest in Bronjahm's storm."""
import gzip
import json
import math
import sys
from pathlib import Path


def inspect(lane):
    role = {}
    for f in lane.glob('rosters/*-slot-*.tsv'):
        fields = dict(x.split('\t', 1) for x in f.read_text().splitlines() if '\t' in x)
        role[int(fields['guid'].split()[-1])] = fields['spec']
    priest, = [g for g, r in role.items() if r == 'priest_disc']
    start = boss = fear = storm = death = 0
    last = 0
    own = 0
    bane = 0
    pos = {}
    dist = '-'
    with gzip.open(lane/'events.tsv.gz', 'rt', errors='replace') as log:
        for row in log:
            t, k, u, v, s, e, a, x = row.split('\t', 7)
            t, u, v = int(t), int(u), int(v)
            if x.startswith('pos:'):
                pos[u] = tuple(map(float, x[4:].split(',')[:3]))
            if e == '36497' and x.startswith('creature_engage:'):
                start, boss = t, u
            if start and u == boss and 'alive=false' in x:
                break
            if s == '6346' and k == 'spell' and u == priest and 'miss=0' in x:
                if not start and role.get(v) == 'paladin_prot':
                    last = t
                    if priest in pos:
                        dist = round(math.dist(pos[priest], (5297.92, 2506.698, 686.068)))
                if start and v == priest:
                    own += 1
            if not start:
                continue
            if u == priest and s == '68950' and x.startswith('aura:on'):
                fear += 1
            if k == 'damage' and v == priest and u == boss:
                if s == '69049':
                    storm += int(a)
                if s == '69050':
                    bane = max(bane, int(a))
            if k == 'death' and u == priest:
                death += 1
    print(lane.parent.name, lane.name, round((start-last)/1000) if last else '-', dist, own, fear, storm, bane, death)


if __name__ == '__main__':
    for batch in sys.argv[2:]:
        for p in sorted((Path(sys.argv[1])/batch).glob('realm*/terminal.json')):
            if json.loads(p.read_text())['scenario'].startswith('heroic-fos-'):
                inspect(p.parent)
