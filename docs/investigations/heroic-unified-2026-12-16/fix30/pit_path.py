"""Track the first southbound crossing of the pit by each player, and all low positions in that area."""
import gzip
import json
import sys
from collections import defaultdict
from pathlib import Path


def inspect(lane):
    roles = {}
    for f in lane.glob('rosters/*-slot-*.tsv'):
        data = dict(line.split('\t',1) for line in f.read_text().splitlines() if '\t' in line)
        roles[data['guid'].split()[-1]] = data['spec'].split('_')[0]
    points = defaultdict(list)
    with gzip.open(lane/'events.tsv.gz','rt') as events:
        for line in events:
            t,k,a,b,sid,e,v,x = line.split('\t',7)
            if a not in roles or not x.startswith('pos:'):
                continue
            px,py,pz = map(float,x[4:].split(','))
            if 1320 < px < 1370 and -215 < py < -130 and 17 < pz < 26:
                points[roles[a]].append((int(t),px,py,pz))
    for role, path in sorted(points.items()):
        low = [p for p in path if p[3] < 22]
        cross = None
        for a,b in zip(path,path[1:]):
            if b[0]-a[0] <= 1250 and a[2] > -164.4 >= b[2]:
                cross = a[1]+(b[1]-a[1])*(-164.4-a[2])/(b[2]-a[2])
                break
        yield [role, round(cross,2) if cross is not None else '-', len(low), *(low[0] if low else ['-']*4)]


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('batch lane role x500 lowCount firstMs lowX lowY lowZ'.replace(' ', '\t'))
    for b in sys.argv[2:] or sorted(p.parent.name for p in root.glob('*/closure.json')):
        for f in sorted((root/b).glob('realm*/terminal.json')):
            if json.loads(f.read_text())['scenario']!='heroic-hol-run-h5g' or not (f.parent/'events.tsv.gz').exists():
                continue
            rows = list(inspect(f.parent))
            if (b,f.parent.name) == ('wpit48','realm6'):
                assert any(r[0]=='paladin' and r[2:4]==[7,708397] for r in rows)
            for row in rows:
                print(b,f.parent.name,*row,sep='\t')
