"""First aggro on Gundrak slope, and whether Krystallus engages with pack 504 still active."""
from pathlib import Path
import gzip
import json
import re
import sys
import math

def inspect(p,key):
    tank, first, boss, reset = None, None, None, None
    pack, seen, roles = set(), set(), {}
    since = {}
    for f in p.glob('rosters/*slot-*.tsv'):
        r=dict(line.split('\t',1) for line in f.read_text().splitlines() if '\t' in line)
        roles[r['guid'].split()[-1]]=r['spec'].split('_')[0]
    assert len(roles)==5
    targets = {127201,127202,127203} if key=='gd' else {126732,126776,126777,126778}
    hold = (1675.3,937.3,115.94) if key=='gd' else (986.2,800.1,197.61)
    with gzip.open(p/'events.tsv.gz','rt') as events:
        for line in events:
            ms,kind,src,dst,spell,entry,n,x=line.split('\t',7)
            t=int(ms)
            if x.startswith('tank_state:'):
                tank=src
            if x.startswith('pos:'):
                since[src]=tuple(map(float,x[4:].split(',')[:3]))
            if x.startswith('creature_engage:'):
                s=re.search(r'spawn_id=(\d+)',x)
                if s and int(s[1]) in targets:
                    pack.add(src)
                    seen.add(int(s[1]))
                    if not first:
                        assert tank in since and roles[tank]=='paladin'
                        first=(t,roles.get(dst,'other'),*since[tank][:2],
                               round(max(math.dist(hold,v) for u,v in since.items() if u!=tank and u in roles),1))
                if key=='hos' and entry=='27977' and not boss:
                    boss=(t,roles.get(dst,'other'),len(pack),len(seen))
            if x.startswith('team_stage:out_of_combat'):
                if first and reset is None:
                    reset=t
                pack.clear()
            if src in pack and x.startswith('unit:') and ('alive=false' in x or 'combat=false' in x):
                pack.discard(src)
    if key=='hos' and p.parent.name=='hfocus59' and p.name=='realm5':
        assert boss[1]=='rogue' and boss[2] and first[0]==901640
    if key=='gd' and p.parent.name=='hfocus59' and p.name=='realm4':
        assert first[1]=='mage' and first[0]==1482639
    print(p.parent.name,p.name,key,*(first or ['-']*5),reset or '-',*(boss or ['-']*4),sep='\t')

print('batch lane dungeon pullMs first tankX tankY maxPartyToHold firstExitMs bossMs bossFirst active504 seen504'.replace(' ','\t'))
for batch in sys.argv[2:]:
    for f in sorted((Path(sys.argv[1])/batch).glob('realm*/terminal.json')):
        key=json.loads(f.read_text())['scenario'].split('-')[1]
        if key in ('gd','hos'):
            inspect(f.parent,key)
