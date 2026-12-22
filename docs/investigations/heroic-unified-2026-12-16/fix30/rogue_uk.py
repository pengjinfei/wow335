"""Two independent rogue risks in Utgarde Keep: early workshop detection and Ingvar's cone."""
import gzip
import json
from pathlib import Path
import re
import sys


def inspect(lane):
    roster = next((lane/'rosters').glob('*-slot-2.tsv'))
    rogue = next(line.split()[-1] for line in roster.read_text().splitlines() if line.startswith('guid\t'))
    first, sap, lethal, dead = None, None, [], []
    with gzip.open(lane/'events.tsv.gz','rt') as stream:
        for line in stream:
            ms,k,a,b,sid,e,v,x = line.split('\t',7)
            t = int(ms)
            if k=='death' and a==rogue:
                dead.append(t)
            if k=='damage' and b==rogue and sid=='59709' and int(v)>15000:
                lethal.append(t)
            if k=='spell' and a==rogue and sid in ('6770','2070','11297','51724') and not first:
                sap = t
            if (not first and x.startswith('creature_engage:') and
                    re.search(r'spawn_id=(125906|125900|125907)\b',x)):
                first = t,b
    return [first[0] if first else '-', int(bool(first and first[1]==rogue)), sap or '-', len(lethal),
            int(any(0 <= d-t <= 100 for t in lethal for d in dead)), ','.join(map(str,dead)) or '-']


if __name__=='__main__':
    root = Path(sys.argv[1])
    print('batch lane first114 rogueFirst priorSap smash15k smashDeath rogueDeadMs'.replace(' ', '\t'))
    for b in sys.argv[2:] or sorted(p.parent.name for p in root.glob('*/closure.json')):
        for f in sorted((root/b).glob('realm*/terminal.json')):
            if json.loads(f.read_text())['scenario'] != 'heroic-uk-run-h5g' or not (f.parent/'events.tsv.gz').exists():
                continue
            row = inspect(f.parent)
            if b=='hcure49' and f.parent.name=='realm2':
                assert row[3:5] == [1,1]
            if b=='hcure49' and f.parent.name=='realm8':
                assert row[:3] == [56738,1,'-']
            print(b,f.parent.name,*row,sep='\t')
