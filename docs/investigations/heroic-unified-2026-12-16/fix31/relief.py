"""After a priest first death, check the interval before a tank death or group combat exit."""
import gzip
import json
import sys
from pathlib import Path

print("batch lane key priestMs until durationMs tankLowSamples shamanInCombatSamples fromShaman".replace(" ", "\t"))
for name in sys.argv[2:]:
    batch = Path(sys.argv[1])/name
    for run in json.loads((batch/'runs.json').read_text()):
        if not int(run['terminal_row'].split('\t')[5]):
            continue
        lane = batch/('realm'+str(run['realm']))
        roles = {}
        for path in (lane/'rosters').glob('*slot-*.tsv'):
            r = dict(line.split('\t', 1) for line in path.read_text().splitlines() if '\t' in line)
            roles[r['guid'].split()[-1]] = r['spec'].split('_')[0]
        assert len(roles)==5
        start = None
        low = combat = healed = 0
        with gzip.open(lane/'events.tsv.gz','rt') as f:
            for line in f:
                ms, kind, who, dst, _, _, n, info = line.split('\t',7)
                role = roles.get(who)
                if start is None:
                    if kind == 'death':
                        if role != 'priest':
                            break
                        start = int(ms)
                    continue
                if info.startswith('team_stage:out_of_combat') or (kind=='death' and role in ('shaman','paladin')):
                    end = 'exit' if kind != 'death' else role
                    if (name,lane.name)==('hdrop60','realm4'):
                        assert int(ms)-start==21343 and healed==0 and combat>10
                    print(name,lane.name,run['scenario'].split('-')[1],start,end,int(ms)-start,low,combat,healed,sep='\t')
                    break
                if info.startswith('resource:hp=') and 'in_combat=true alive=true' in info:
                    hp,full = map(int,info.split('=')[1].split()[0].split('/'))
                    low += role=='paladin' and hp*100 <= 65*full
                    combat += role=='shaman'
                if role=='shaman' and roles.get(dst)=='paladin' and info.startswith('heal:'):
                    healed += int(n)
