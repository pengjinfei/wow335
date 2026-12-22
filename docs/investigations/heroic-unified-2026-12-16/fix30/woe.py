"""Woe Strike on the tank and recorded dispel attempts. Read one row per Ingvar fight."""
from pathlib import Path
from collections import Counter
import gzip
import json
import sys


def timings(hits, casts, damage, end):
    """One spell window ends at refresh, expiry or the end of the fight."""
    for start, stop in zip(hits, hits[1:] + [end + 1]):
        stop = min(start + 10000, stop)
        first = next((t for t in casts if start <= t < stop), None)
        yield [start, stop - start, first - start if first is not None else '-',
               sum(v for t, v in damage if start <= t < stop)]


def examine(lane, by_hit=False):
    roles = {}
    for f in lane.glob('rosters/*-slot-*.tsv'):
        r = dict(line.split('\t',1) for line in f.read_text().splitlines() if '\t' in line)
        roles[r['spec'].split('_')[0]] = r['guid'].split()[-1]
    tank, priest, mage = (roles[k] for k in ('paladin','priest','mage'))
    damage, dispels, curse, dead = [], [], [], []
    hits, casts = [], []
    with gzip.open(lane/'events.tsv.gz','rt') as stream:
        for line in stream:
            t,k,a,b,spell,e,v,x = line.split('\t',7)
            t = int(t)
            if k=='state' and a==tank and spell=='59735' and x.startswith('aura:'):
                curse.append((t,x.startswith('aura:on')))
            if k=='spell' and a==mage and b==tank and spell=='475':
                dispels.append(t)
                if ' miss=0 ' in x:
                    casts.append(t)
            if k=='spell' and b==tank and spell=='59735' and ' miss=0 ' in x:
                hits.append(t)
            if k=='damage' and b==priest and spell=='59736' and int(v)>0:
                damage.append((t,int(v)))
            if k=='death' and a==priest:
                dead.append(t)
    if by_hit:
        end = int(json.loads((lane/'terminal.json').read_text())['terminal_row'].split('\t')[4])
        return timings(hits, casts, damage, end)
    if not curse:
        return
    first = curse[0][0]
    failed = Counter()
    with gzip.open(lane/'Playerbots.txt.gz','rt',errors='replace') as log:
        for line in log:
            if 'spellid: 475,' in line and 'CanCastSpell Check Failed' in line:
                failed[line.rsplit(': ',1)[-1].strip()] += 1
    intervals = list(zip(curse,curse[1:]))
    long = sum(on and not after and end-start>=6000 for (start,on),(end,after) in intervals)
    return [sum(on for t,on in curse), long, sum(t>first-1200 for t in dispels),
            failed['67'],sum(failed.values())-failed['67'],len(damage),sum(d for t,d in damage),
            sum(t>first for t in dead)]


if __name__=='__main__':
    by_hit = '--hits' in sys.argv
    if by_hit:
        sys.argv.remove('--hits')
        assert list(timings([0, 8000, 20000], [7999, 18000], [(8000, 1)], 20100)) == [
            [0, 8000, 7999, 0], [8000, 10000, '-', 1], [20000, 101, '-', 0]]
        print('batch lane hitMs windowMs first475Ms priestDamage'.replace(' ', '\t'))
    else:
        print('batch lane on long6 remove475 failed67 otherFailure feedback positiveDamage priestDeath'.replace(' ','\t'))
    root=Path(sys.argv[1])
    for f in sorted(root.glob('*/realm*/terminal.json')):
        lane=f.parent
        if len(sys.argv)>2 and lane.parent.name not in sys.argv[2:]:
            continue
        if json.loads(f.read_text())['scenario']!='heroic-uk-run-h5g' or not (lane/'events.tsv.gz').exists():
            continue
        stats=examine(lane, by_hit)
        if by_hit:
            for row in stats:
                print(lane.parent.name,lane.name,*row,sep='\t')
        elif stats:
            print(lane.parent.name,lane.name,*stats,sep='\t')
