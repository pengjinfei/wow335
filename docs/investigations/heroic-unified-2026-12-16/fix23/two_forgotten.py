#!/usr/bin/env python3
"""Ahn'kahet: at the pull of the first Forgotten One (spawn 132299), is a second one engaged within 15 s, how (Avenger's Shield jump or not), and where it stood. usage: two_forgotten.py <data dir> <batch glob>..."""
import gzip, sys, glob, os, json, re
D=sys.argv[1]; n=0; two=0; shield=0; dead=0
for f in sorted(x for g in sys.argv[2:] for x in glob.glob(D+"/"+g+"/realm*/terminal.json")):
    if 'ak' not in json.load(open(f)).get('scenario',''): continue
    lane=os.path.dirname(f); tank=None; eng=[]; hits={}; deaths=[]
    for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
        c=line.rstrip("\n").split("\t")
        if len(c)<8: continue
        if tank is None:
            if c[7].startswith("pos:"): tank=int(c[2])
            continue
        t=int(c[0])/1000
        if c[5]=="30414" and c[7].startswith("creature_engage"):
            m=re.search(r"pos=([-\d.]+),([-\d.]+)",c[7]); eng.append((t,c[2],float(m.group(1)),float(m.group(2))))
        if c[1]=="damage" and c[2]==str(tank) and c[4] in("48827","48826","32700"): hits.setdefault(c[3],t)
        if c[1]=="death" and c[2].isdigit() and tank<=int(c[2])<=tank+4: deaths.append(t)
    if not eng: continue
    n+=1; t0=eng[0][0]
    extra=[e for e in eng[1:] if e[0]-t0<15]
    if extra:
        two+=1; e=extra[0]; by=abs(hits.get(e[1],-99)-e[0])<1.5; shield+=by
        d=[x for x in deaths if t0<=x<=t0+90]; dead+=bool(d)
        print(f"  {lane[len(D)+1:]} first at ({eng[0][2]:.0f},{eng[0][3]:.0f}) second +{e[0]-t0:.1f}s at ({e[2]:.0f},{e[3]:.0f}) shield jump={by} deaths within 90 s={len(d)}")
print(f"runs that reached the Forgotten Ones={n} two engaged together={two} of those by Avenger's Shield jump={shield} with a death={dead}")
