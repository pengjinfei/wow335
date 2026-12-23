"""Check the return distance and evade window on Utgarde Keep pack 725."""
import gzip
import math
from pathlib import Path
import sys

def inspect(p):
    start = mob = tank = None
    points, misses, damage, rec = [], [], [], []
    with gzip.open(p/'events.tsv.gz','rt') as events:
        for line in events:
            ms, kind, src, dst, spell, _, n, info = line.split('\t',7)
            t = int(ms)
            if info.startswith('tank_state:'):
                tank = src
            if start is None and info.startswith('creature_engage:') and 'spawn_id=125977 ' in info:
                start, mob = t, src
            if start is None:
                continue
            if t-start<9000 and src==tank and info.startswith('pos:'):
                points.append(tuple(map(float,info[4:].split(',')[:2])))
            if dst==mob and ' miss=6 ' in info:
                misses.append(t)
            if dst==mob and kind=='damage' and int(n)>0:
                damage.append(t)
            if src==mob and info.startswith('combat_holder:'):
                rec.append(t)
    if not points:
        return
    back = max(points)
    print(p.parent.name, p.name, start, *points[0], *back, len(misses),len(rec),
          damage[-1]-start if damage else '-',sep='\t')

print('batch lane start tankX tankY maxX atY evade holder lastDamageMs'.replace(' ','\t'))
for batch in sys.argv[2:]:
    for p in sorted((Path(sys.argv[1])/batch).glob('realm*/terminal.json')):
        if 'heroic-uk-run-h5g' in p.read_text():
            inspect(p.parent)
