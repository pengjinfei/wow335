#!/usr/bin/env python3
"""Ahn'kahet Twilight hall, pack 1182 (spawn 131995, hold on the upper platform, stay=1): does the tank fight it on the platform, or go back down to it, and do packs 1280 (spawn 131940) and 1897 (spawn 132019) join the same fight. usage: twilight.py <data dir> <batch glob>... [--list]"""
import gzip, sys, glob, os, json
D=sys.argv[1]; L="--list" in sys.argv; n=down=j1280=j1897=dead=0
for f in sorted(x for g in sys.argv[2:] if g!="--list" for x in glob.glob(D+"/"+g+"/realm*/terminal.json")):
    if 'ak' not in json.load(open(f)).get('scenario',''): continue
    lane=os.path.dirname(f); tank=None; t0=None; z=[]; a=b=None; deaths=[]; end=None
    for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
        c=line.rstrip("\n").split("\t")
        if len(c)<8: continue
        x=c[7]
        if tank is None:
            if x.startswith("pos:"): tank=int(c[2])
            continue
        t=int(c[0])/1000
        if t0 is None:
            if x.startswith("creature_engage") and "spawn_id=131995 " in x: t0=t
            continue
        if x.startswith("team_stage:out_of_combat") and end is None and t>t0+8: end=t
        if end is not None and t>end: break
        if x.startswith("pos:") and c[2]==str(tank) and 8<=t-t0<=25: z.append(float(x[4:].split(",")[2]))
        if x.startswith("creature_engage") and "spawn_id=131940 " in x and a is None: a=t-t0
        if x.startswith("creature_engage") and "spawn_id=132019 " in x and b is None: b=t-t0
        if c[1]=="death" and c[2].isdigit() and tank<=int(c[2])<=tank+4: deaths.append("TPRMS"[int(c[2])-tank])
    if t0 is None: continue
    n+=1; d=bool(z) and min(z)<-29; down+=d; j1280+=a is not None; j1897+=b is not None; dead+=bool(deaths)
    if L and (d or a is not None or b is not None):
        print(f"  {lane[len(D)+1:]} tank lowest z {min(z) if z else 0:.0f}, fight {(end or 0)-t0:.0f}s, pack 1280 joined {'+%.0fs'%a if a is not None else 'no'}, pack 1897 joined {'+%.0fs'%b if b is not None else 'no'}, deaths={''.join(deaths)}")
print(f"runs={n} tank went back down within 25 s={down} pack 1280 joined the fight={j1280} pack 1897 joined={j1897} with a death={dead}")
