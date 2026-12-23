"""Check the priest's approach to the tank in the 381 pack, independently of combat flag."""
import math
import gzip
import sys
from pathlib import Path

def measure(lane):
    tank, priest, start = None, None, None
    tracks, health, hits, moves = {}, [], [], []
    with gzip.open(lane/'events.tsv.gz','rt') as f:
        for line in f:
            t,kind,who,dst,spell,_,amount,msg=line.split('\t',7)
            t=int(t)
            if msg.startswith('tank_state:'):
                tank=who
            if msg.startswith('heal_actions:'):
                priest=who
                if 'reach party member to heal - OK' in msg:
                    moves.append(t)
            if start is None and msg.startswith('creature_engage:') and 'spawn_id=101903 ' in msg:
                start=t
            if start is None:
                continue
            if t>start+60000 or msg.startswith('team_stage:out_of_combat'):
                break
            if msg.startswith('pos:') and who in (tank,priest):
                tracks.setdefault(who,{})[t]=tuple(map(float,msg[4:].split(',')[:3]))
            if who==priest and msg.startswith('resource:hp='):
                a,b=map(int,msg.split('=')[1].split()[0].split('/'))
                health.append(100*a/b)
                if a==0:
                    break
            if kind=='damage' and dst==priest and spell in ('59277','61402','59278'):
                hits.append((t,int(amount)))
    if not start or not health:
        return
    d=[]
    for t,p in tracks[priest].items():
        k=min(tracks[tank],key=lambda k:abs(t-k))
        if abs(t-k)<100:
            d.append((t,math.dist(p,tracks[tank][k])))
    moves=[m for m in moves if m>=start]
    close=[(m,t) for m in moves for t,z in d if m<=t<=m+3000 and z<=2 and
           any(0<=m-t0<=1200 and z0>5 for t0,z0 in d)]
    burst=max((sum(n for t,n in hits if a<=t<=a+250) for a,_ in hits), default=0)
    if lane.parent.name=='hdrop60' and lane.name=='realm4':
        assert close and burst==12209 and min(health)==0
    print(lane.parent.name,lane.name,start,len(moves),close[0][0] if close else '-',
          round(min((z for t,z in d),default=-1),1),round(min(health),1),burst,sep='\t')

print('batch lane pullMs reach movedCloseMs minGap minHp max250ms'.replace(' ','\t'))
for b in sys.argv[2:]:
    for p in sorted((Path(sys.argv[1])/b).glob('realm*/terminal.json')):
        if 'heroic-oc-run-h5g' in p.read_text():
            measure(p.parent)
