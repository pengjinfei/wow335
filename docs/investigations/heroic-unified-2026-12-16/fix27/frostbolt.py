#!/usr/bin/env python3
"""Pit of Saron: Wrathbone Coldwraith Frostbolts in the first 25 s of the two ambushes. usage: frostbolt.py <data dir> <batch>...

Per ambush: bolts that hit a member, casts interrupted by a member (Kick, Counterspell, Wind Shear and their kind landing
on a Coldwraith), and the seconds until the first interrupt. The Frostbolt ids are read from the damage rows of entry 36842.
"""
import gzip, sys, json, os, glob, statistics
D=sys.argv[1]; INT={"1766","2139","57994","72","6552","47528","48827","10308"}  # last two: Avenger's Shield, Hammer of Justice
rows=[]
for f in sorted(x for g in sys.argv[2:] for x in glob.glob(D+"/"+g+"/realm*/terminal.json")):
    if 'pos' not in json.load(open(f)).get('scenario',''): continue
    lane=os.path.dirname(f); tank=None; t0={}; cw=set(); ev=[]
    for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
        c=line.rstrip("\n").split("\t")
        if len(c)<8: continue
        x=c[7]
        if tank is None:
            if x.startswith("pos:"): tank=int(c[2])
            continue
        t=int(c[0])/1000
        if x.startswith("creature_engage") and c[5] in("36841","36842") and "spawn_id=0 " in x:
            y=float(x[x.find("pos=")+4:].split(" ")[0].split(",")[1]); t0.setdefault('up' if y<-30 else 'lo',t)
            if c[5]=="36842": cw.add(c[2])
        if c[1]=="damage" and c[5]=="36842" and c[4] not in("0","") and c[3].isdigit() and tank<=int(c[3])<=tank+4: ev.append((t,"hit",c[4],int(c[6] or 0),int(c[3])-tank))
        if c[1]=="spell" and c[4] in INT and c[2].isdigit() and tank<=int(c[2])<=tank+4 and c[3] in cw: ev.append((t,"int",c[4],0,int(c[2])-tank))
    for k,s in t0.items():
        w=[e for e in ev if s<=e[0]<=s+25]
        # Frostbolt is the spell with the most damage rows; Freezing Circle is the other one.
        ids={}
        for e in w:
            if e[1]=="hit": ids[e[2]]=ids.get(e[2],0)+1
        fb=max(ids,key=ids.get) if ids else None
        hits=[e for e in w if e[1]=="hit" and e[2]==fb]; ints=[e for e in w if e[1]=="int"]
        rows.append((lane[len(D)+1:],k,len(hits),sum(e[3] for e in hits),sum(1 for e in hits if e[4]),len(ints),round(ints[0][0]-s,1) if ints else None))
for k in("lo","up"):
    r=[x for x in rows if x[1]==k]
    if not r: continue
    fi=[x[6] for x in r if x[6] is not None]
    print(f"{k}: ambushes={len(r)} Frostbolt hits per ambush in 25 s: median {statistics.median(x[2] for x in r)} mean {statistics.mean(x[2] for x in r):.1f}; damage mean {statistics.mean(x[3] for x in r):.0f}; on non-tanks mean {statistics.mean(x[4] for x in r):.1f}; interrupts mean {statistics.mean(x[5] for x in r):.1f}; first interrupt median {statistics.median(fi) if fi else '-'} s; ambushes without one {len(r)-len(fi)}")
if "--list" in sys.argv:
    for x in rows: print(" ",*x)
