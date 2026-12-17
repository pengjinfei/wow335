"""Check pull origins against AI range, not the location of a mob at rest."""
import math,re,sys
from pathlib import Path
pb=Path(__file__).resolve().parents[3]/'azerothcore-wotlk/modules/mod-playerbots'
header=(pb/'src/Ai/Base/Strategy/PullStrategy.h').read_text()
limit=float(re.search(r'PULL_BACK_MAX_DISTANCE = ([\d.]+)f',header)[1])
bad=[]
for row in (pb/'data/dungeon-routes/576-the-nexus.route').read_text().splitlines():
    if not row.startswith(('pack ','boss ')):continue
    kind,key,x,y,z,*parts=row.split('#')[0].split()
    opts=dict(a.split('=',1) for a in parts if '=' in a)
    if not ('hold' in opts or 'fight' in opts):continue
    end=tuple(map(float,(opts.get('fight') or opts['hold']).split(',')))
    spot=tuple(map(float,opts['from'].split(','))) if 'from' in opts else None
    m=math.dist(list(map(float,[x,y,z])),end)
    if spot:
        dist=math.dist(spot,end)
        print(key,'explicit',round(dist,1),round(limit-dist,1))
        if dist>limit:bad.append(key)
    else:print(key,'no-spot',round(m,1),opts.get('pull','default'))
print('over:',*bad)
if '--check' in sys.argv:assert not bad,bad
