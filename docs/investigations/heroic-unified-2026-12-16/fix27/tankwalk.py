#!/usr/bin/env python3
"""Pit of Saron: does the tank walk during the upper ambush? usage: tankwalk.py <data dir> <batch>...

A walk: 15 yd or more of path within 5 s, between 6 s and 45 s after the ambush starts (the pull itself is over by 6 s).
"""
import gzip, sys, json, os, glob, math
D=sys.argv[1]; n=0; walked=0; total=[]
for f in sorted(x for g in sys.argv[2:] for x in glob.glob(D+"/"+g+"/realm*/terminal.json")):
    if 'pos' not in json.load(open(f)).get('scenario',''): continue
    lane=os.path.dirname(f); tank=None; t0=None; pts=[]
    for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
        c=line.rstrip("\n").split("\t")
        if len(c)<8: continue
        x=c[7]
        if tank is None:
            if x.startswith("pos:"): tank=c[2]
            continue
        t=int(c[0])/1000
        if t0 is None and x.startswith("creature_engage") and c[5] in("36841","36842") and "spawn_id=0 " in x:
            if float(x[x.find("pos=")+4:].split(" ")[0].split(",")[1])<-30: t0=t
        if t0 is not None and c[2]==tank and x.startswith("pos:") and t0+6<=t<=t0+45:
            p=x[4:].split(","); pts.append((t,float(p[0]),float(p[1])))
    if t0 is None or len(pts)<2: continue
    n+=1; step=[(pts[i][0],math.dist(pts[i][1:],pts[i-1][1:])) for i in range(1,len(pts))]
    best=max(sum(d for t,d in step if a<=t<a+5) for a,_ in step); total.append(sum(d for _,d in step))
    walked+=best>=15
    if "--list" in sys.argv: print(f"  {lane[len(D)+1:]} longest 5 s path {best:.0f} yd, total {total[-1]:.0f} yd")
print(f"upper ambushes={n} with a walk={walked} tank path 6-45 s: median {sorted(total)[len(total)//2]:.0f} yd")
