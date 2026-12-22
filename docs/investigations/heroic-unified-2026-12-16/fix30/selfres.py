"""Self-resurrection episodes in complete heroic runs with a recorded death; times are event milliseconds."""
import gzip
import json
from pathlib import Path
import sys


def check(lane):
    roster = [dict(line.split('\t',1) for line in f.read_text().splitlines() if '\t' in line)
              for f in lane.glob('rosters/*-slot-*.tsv')]
    shaman = [r['guid'].split()[-1] for r in roster if r['spec'].startswith('shaman_')]
    if not shaman:
        return
    assert len(shaman) == 1
    guid = shaman[0]
    deaths, revived, heals = [], [], []
    with gzip.open(lane/'events.tsv.gz','rt') as events:
        for line in events:
            t,kind,a,b,sid,entry,value,detail = line.split('\t',7)
            if a == guid and kind == 'death':
                deaths.append(int(t))
            if a == guid and kind == 'spell' and sid == '21169':
                revived.append(int(t))
            if b == guid and detail.startswith('heal:') and int(value)>0:
                heals.append(int(t))
    for t in revived:
        prior = [d for d in deaths if d <= t]
        assert prior, (lane,t)
        again = next((d-t for d in deaths if d > t), None)
        heal = next((h-t for h in heals if t < h and (again is None or h-t<again)), None)
        yield (t, t-prior[-1], again or '-', heal or '-')


if __name__ == '__main__':
    print('batch lane run scenario reviveMs delayMs nextDeathMs firstHealMs'.replace(' ','\t'))
    for f in sorted(Path(sys.argv[1]).glob('*/realm*/terminal.json')):
        lane = f.parent
        if len(sys.argv) > 2 and lane.parent.name not in sys.argv[2:]:
            continue
        j = json.loads(f.read_text())
        if (not j.get('closed') or not j['scenario'].startswith('heroic-') or not (lane/'events.tsv.gz').exists()
                or int(j['terminal_row'].split('\t')[5]) == 0):
            continue
        for row in check(lane):
            print(lane.parent.name,lane.name,j['run'],j['scenario'],*row,sep='\t')
