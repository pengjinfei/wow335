"""Compare 1205 completion and 1230 charge direction to the first contact with the next two groups."""
import gzip
import json
from pathlib import Path
import re
import sys


def inspect(lane):
    opens, tank_pos, charges, deaths, melee = {}, [], [], [], []
    tank, sham = [next(line.split()[-1] for line in next((lane/'rosters').glob(f'*-slot-{i}.tsv'))
                      .read_text().splitlines() if line.startswith('guid\t')) for i in (0,4)]
    nova = {}
    with gzip.open(lane/'events.tsv.gz', 'rt') as events:
        for line in events:
            t,kind,a,b,sid,entry,val,x = line.split('\t',7)
            t = int(t)
            if x.startswith('creature_engage:'):
                match = re.search(r'spawn_id=(\d+)', x)
                if match:
                    opens.setdefault(int(match[1]), t)
            elif x.startswith('pos:') and a == tank:
                tank_pos.append((t, float(x.split(',')[1])))
            elif kind == 'damage':
                if b == tank and sid == '58619' and re.search(r'spawn_id=12693[56]\b', x):
                    charges.append(t)
                if a == sham and sid in ('61654','59159') and int(val) > 0:
                    nova.setdefault(t, (sid, set()))[1].add(b)
                if b == sham and sid == '0' and int(val) > 0:
                    melee.append((t,a))
            elif kind == 'death':
                deaths.append(t)
    patrol = min((opens[n] for n in (126935,126936) if n in opens), default=None)
    wave = min((opens[n] for n in (126920,126934,126903,126904,126921) if n in opens), default=None)
    def drift(t):
        before = [y for u,y in tank_pos if t-1250 <= u < t]
        after = [y for u,y in tank_pos if t <= u <= t+3000]
        return max(after)-before[-1] if before and after else 0
    chained = int(wave is not None and any(0 <= wave-t <= 3000 for t in charges))
    casts = [(t,mobs) for t,(s,mobs) in nova.items() if s == '61654' and len(mobs)>=2
             and any(0 < u-t <= 2000 and spell == '59159' and len(targets & mobs)>=2
                     for u,(spell,targets) in nova.items())]
    struck = sum(any(t <= u <= t+5000 and m in mobs for u,m in melee) for t,mobs in casts)
    return [opens.get(126913,'-'),opens.get(126944,'-'),patrol or '-',wave or '-',len(charges),
            round(max(map(drift,charges),default=0),1),chained,len(casts),struck,len(deaths)]


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('batch lane rune vanguard patrol next charges north3 next3 combo hit5 deaths'.replace(' ', '\t'))
    for b in sys.argv[2:] or sorted(p.parent.name for p in root.glob('*/closure.json')):
        for f in sorted((root/b).glob('realm*/terminal.json')):
            if json.loads(f.read_text())['scenario'] != 'heroic-hol-run-h5g' or not (f.parent/'events.tsv.gz').exists():
                continue
            row = inspect(f.parent)
            if (b, f.parent.name) == ('lpit48','realm7'):
                assert row[4] == 2 and row[6:] == [1,1,1,3], row
            if (b, f.parent.name) == ('hpit48','realm5'):
                assert row[0] == '-' and row[1] == 1972677
            print(b,f.parent.name,*row,sep='\t')
