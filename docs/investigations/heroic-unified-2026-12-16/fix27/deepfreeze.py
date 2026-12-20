#!/usr/bin/env python3
"""Pit of Saron, Garfrost's Deep Freeze (72930, magic, 14 s stun, 70384 damage when it runs out): how many are removed before they expire, by whom, and what the ones that expire cost. usage: deepfreeze.py <data dir> <batch glob>... [--list]"""
import gzip, sys, glob, os, json
D=sys.argv[1]; L="--list" in sys.argv; runs=n=exp=dead=0; held=[]
for f in sorted(x for g in sys.argv[2:] if g!="--list" for x in glob.glob(D+"/"+g+"/realm*/terminal.json")):
    if 'pos' not in json.load(open(f)).get('scenario',''): continue
    lane=os.path.dirname(f); tank=None; on={}; got=False
    for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
        c=line.rstrip("\n").split("\t")
        if len(c)<8 : continue
        if tank is None:
            if c[7].startswith("pos:"): tank=int(c[2])
            continue
        t=int(c[0])/1000
        if c[4]=="72930" and c[7].startswith("aura:on") and c[2] not in on: on[c[2]]=t; n+=1; got=True
        elif c[4]=="72930" and c[7].startswith("aura:off") and c[2] in on: held.append(t-on.pop(c[2]))
        elif c[1]=="damage" and c[4]=="70384":
            exp+=1
            if L: print(f"  {lane[len(D)+1:]} {t:.0f}s Deep Freeze ran out on {'TPRMS'[int(c[3])-tank]} for {c[6]}")
        elif c[1]=="death" and c[2].isdigit() and tank<=int(c[2])<=tank+4 and c[2] in on: dead+=1
    runs+=got
held.sort()
print(f"runs with a Deep Freeze={runs} Deep Freezes={n} ran out (not dispelled)={exp} deaths under it={dead} held median {held[len(held)//2] if held else 0:.1f}s")
