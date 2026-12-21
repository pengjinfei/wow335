"""Measure DTK's second pull, Gundrak and Oculus crossings, and CC in archived runs."""
import gzip
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

HALL = {127429, 127439, 127607, 127569, 127606, 127559, 127571, 127403}
POLY = {12826, 118, 12824, 12825, 28272, 61305, 28271, 61721, 61780}


def inspect(lane, key):
    roles = {}
    for file in lane.glob('rosters/*-slot-*.tsv'):
        fields = dict(line.split('\t', 1) for line in file.read_text().splitlines() if '\t' in line)
        roles[fields['spec']] = int(fields['guid'].split()[-1])
    tank, shaman = roles['paladin_prot'], roles['shaman_elemental']
    group, hits, turned, water = set(), {}, set(), set()
    poly, pos = defaultdict(list), {}
    start = rhino = None
    gap, near = [], None
    with gzip.open(lane / 'events.tsv.gz', 'rt', errors='replace') as stream:
        for line in stream:
            t, kind, src, dst, spell, _, value, x = line.split('\t', 7)
            t, src, dst, spell = map(int, (t, src, dst, spell))
            if x.startswith('creature_engage:'):
                spawn = re.search(r'spawn_id=(\d+)', x)
                if key == 'dtk' and spawn and int(spawn[1]) in HALL:
                    if int(spawn[1]) == 127607 and start is None:
                        start = t
                    group.add(src)
                if key == 'gd' and 'spawn_id=127207 ' in x:
                    rhino = rhino or t
            if x.startswith('pos:'):
                pos[src] = tuple(map(float, x[4:].split(',')[:3]))
                if start and start+5000 <= t <= start+15000 and src == shaman and tank in pos:
                    gap.append(math.dist(pos[tank], pos[shaman]))
                if rhino and rhino <= t <= rhino+90000:
                    a, b, z = pos[src]
                    if 1750 <= a <= 1810 and 730 <= b <= 765 and z < 114:
                        water.add(src)
            if rhino and near is None and t >= rhino+8000:
                near = sum(pos[v][0] < 1760 for v in roles.values())
            if kind == 'spell' and spell in POLY:
                poly[dst].append(t)
            if start and t < start+25000:
                if kind == 'damage' and src == shaman and spell == 59159 and dst in group and int(value)>0:
                    hits[dst] = t
                if x.startswith('unit:pos=') and src in hits and dst == shaman and t-hits[src] <= 2000:
                    turned.add(src)
    log = gzip.open(lane / 'Playerbots.txt.gz', 'rt', errors='replace').read()
    span = max((v[-1]-v[0] for v in poly.values()), default=0)
    print(lane.parent.name, lane.name, key, 'poly_ms', span, 'skull', log.count('cc skull:'), end=' ')
    if key == 'dtk':
        print('pack', len(group), 'min_gap', round(min(gap), 1) if gap else '-', 'hits', len(hits), 'on_sham', len(turned))
    elif key in ('gd','oc'):
        cross = re.search(r'cross item=\d+ setting out after', log)
        window = log[cross.start():].split('setting out after', 2)[1].split('dungeon-run bot=', 1)[0] if cross else ''
        falls = re.findall(r'gravity bot=.*? falls from z=([\d.]+).*? at \(([\d.]+),([\d.]+)\)', window)
        print('cross', int(bool(cross)), 'yield_follow', window.count('generator=8 issuer=follow intent=1 result=yield'),
              'falls', len(falls), 'west', near, 'under', len(water))
    else:
        print()


if __name__ == '__main__':
    root = Path(sys.argv[1])
    for batch in sys.argv[2:]:
        for file in sorted((root / batch).glob('realm*/terminal.json')):
            key = json.loads(file.read_text())['scenario'].split('-')[1]
            if key in ('gd','dtk','oc'):
                inspect(file.parent, key)
