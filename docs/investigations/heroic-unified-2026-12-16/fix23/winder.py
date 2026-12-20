#!/usr/bin/env python3
"""Ahn'kahet, the pack after 245 (Web Winder spawn 131867 + swarmers): how far the tank stood from the Web Winder while it hit a non-tank, and what that cost. usage: winder.py <data dir> <batch glob>... [--list]"""
import gzip, sys, glob, os, json, re, math
D=sys.argv[1]; L="--list" in sys.argv; n=0; on=0; low=0; dead=0; far=0
for f in sorted(x for g in sys.argv[2:] if g!="--list" for x in glob.glob(D+"/"+g+"/realm*/terminal.json")):
    if 'ak' not in json.load(open(f)).get('scenario',''): continue
    lane=os.path.dirname(f); tank=None; t0=None; w=None; pos={}; hp={}; hits=[]; deaths=[]; minhp=1.0; gap=[]
    for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
        c=line.rstrip("\n").split("\t")
        if len(c)<8: continue
        x=c[7]
        if tank is None:
            if x.startswith("pos:"): tank=int(c[2])
            continue
        t=int(c[0])/1000
        if t0 is None:
            if x.startswith("creature_engage") and "spawn_id=131867 " in x: t0=t; w=c[2]
            else: continue
        if t>t0+60: break
        if x.startswith("pos:") and c[2].isdigit() and tank<=int(c[2])<=tank+4:
            p=x[4:].split(","); pos[int(c[2])-tank]=(float(p[0]),float(p[1]))
        elif c[1]=="damage" and c[2]==w and c[3].isdigit() and tank<int(c[3])<=tank+4 and c[4]=="0":
            r=int(c[3])-tank; hits.append((t,r,int(c[6])))
            if 0 in pos and r in pos: gap.append(math.dist(pos[0],pos[r]))
        elif x.startswith("resource:hp=") and c[2].isdigit() and tank<int(c[2])<=tank+4 and hits:
            a,b=x[12:].split(" ")[0].split("/"); minhp=min(minhp,int(a)/max(int(b),1))
        elif c[1]=="death" and c[2].isdigit() and tank<=int(c[2])<=tank+4: deaths.append(int(c[2])-tank)
    if t0 is None: continue
    n+=1
    if hits:
        on+=1; low+=minhp<0.5; dead+=bool(deaths); g=sorted(gap)[len(gap)//2] if gap else -1; far+=g>10
        if L: print(f"  {lane[len(D)+1:]} +{hits[0][0]-t0:.0f}s melee hits on non-tanks={len(hits)} dmg={sum(h[2] for h in hits)} victims={''.join(sorted(set('TPRMS'[h[1]] for h in hits)))} tank median {g:.0f} yd from the victim, lowest {minhp:.0%}, deaths={''.join('TPRMS'[d] for d in deaths)}")
print(f"runs={n} Web Winder meleed a non-tank={on} tank over 10 yd away={far} someone under 50%={low} with a death={dead}")
