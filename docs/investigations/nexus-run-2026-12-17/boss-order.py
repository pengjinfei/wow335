"""List route pairs whose pre-clear choice changes. ItemOpen and live spawns can only remove candidates."""
from pathlib import Path
import math,re
pb=Path(__file__).resolve().parents[3]/'azerothcore-wotlk/modules/mod-playerbots'
header=(pb/'src/Ai/Base/Actions/DungeonRunActions.h').read_text()
def limit(name):
    return float(re.search(r'BOSS_AREA_'+name+r' = ([\d.]+)f',header)[1])
ahead,near,far=map(limit,('AHEAD','MIN_RADIUS','RADIUS'))
seen,changes=[],[]
routes=sorted((pb/'data/dungeon-routes').glob('*.route'))
count=0
for route in routes:
    rows=sorted((l.split('#')[0].split() for l in route.read_text().splitlines() if l.startswith(('boss ','pack ','summoned '))),key=lambda a:float(a[1]))
    for i,b in enumerate(rows):
        if b[0]!='boss':continue
        count+=1
        x,y,z=map(float,b[2:5])
        options=dict(s.split('=',1) for s in b[5:] if '=' in s)
        for a in rows[i+1:]:
            if a[0]=='boss' or float(a[1])>float(b[1])+ahead or 'side=1' in a:continue
            ax,ay,az=map(float,a[2:5])
            if not near<=math.hypot(ax-x,ay-y)<=far or abs(az-z)>10:continue
            key=(int(route.name[:3]),int(b[1]),int(a[1]))
            seen.append(key)
            if options.get('stay')=='1' and 'fight' in options:
                fx,fy,fz=map(float,options['fight'].split(','))
                if math.hypot(ax-fx,ay-fy)>far:
                    changes.append(key)
                    print(key,round(math.hypot(ax-x,ay-y),2),round(math.hypot(ax-fx,ay-fy),2))
print(len(routes),'routes',count,'bosses',len(seen),'eligible',len(changes),'deferred')
assert changes==[(576,447,487),(576,447,495)],changes
assert (576,670,726) in seen and seen.count((602,1091,1143))==2
