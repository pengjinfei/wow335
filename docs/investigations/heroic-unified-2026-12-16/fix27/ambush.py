#!/usr/bin/env python3
"""Pit of Saron: the tank's lowest health in the two ambushes. usage: ambush.py <data dir> <batch>...

One JSON line per run (lo, up: lowest tank health %, 101 = ambush not reached), then a summary of the second (upper) one.
"""
import gzip, sys, math, json, os, glob
D=sys.argv[1]
res=[]
for f in sorted(x for g in sys.argv[2:] for x in glob.glob(D+"/"+g+"/realm*/terminal.json")):
    j=json.load(open(f))
    if 'pos' not in j.get('scenario',''): continue
    lane=os.path.dirname(f)
    tank=None; t0={}; mn={'lo':101,'up':101}; mnt={}; dead={}; cur=None; last_dmg=None; deaths=[]
    for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
        c=line.rstrip("\n").split("\t")
        if len(c)<8: continue
        x=c[7]
        if tank is None:
            if x.startswith("pos:"): tank=int(c[2])
            continue
        t=int(c[0])/1000
        if c[1]=='death' and c[2].isdigit() and tank<=int(c[2])<=tank+4: deaths.append((round(t),'TPRMS'[int(c[2])-tank]))
        if x.startswith("creature_engage") and c[5] in("36841","36842") and "spawn_id=0 " in x:
            y=float(x[x.find("pos=")+4:].split(" ")[0].split(",")[1])
            k='up' if y<-30 else 'lo'
            if k not in t0: t0[k]=t; cur=k
        if cur and t-t0[cur]>90: cur=None
        if cur and x.startswith('resource:hp=') and int(c[2])==tank:
            a,b=x[12:].split(" ")[0].split("/"); p=100*int(a)/max(int(b),1)
            if 'in_combat=true' in x or int(a)==0:
                if p<mn[cur]: mn[cur]=p; mnt[cur]=round(t-t0[cur])
            elif t-t0[cur]>8: cur=None
    tr=j.get('terminal_row','').split('\t')
    r=dict(lane=lane[len(D)+1:], res=tr[3] if len(tr)>3 else '?', t0={k:round(v) for k,v in t0.items()}, lo=round(mn['lo']), up=round(mn['up']), at=mnt, deaths=deaths)
    res.append(r); print(json.dumps(r), flush=True)
up=[r for r in res if 'up' in r['t0']]
print(f"runs={len(res)} reached the upper ambush={len(up)} tank under 30% there={sum(r['up']<30 for r in up)} "
      f"under 15%={sum(r['up']<15 for r in up)} wipes={sum(r['res']=='wipe' for r in res)}")
