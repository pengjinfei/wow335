import gzip,sys,math
# episodes: tank stationary (<2 yd over 6 s), member out of combat walks so that its distance to tank grows by >=12 yd within 6 s
for d in sys.argv[1:]:
    pos={}; comb={}
    for l in gzip.open(d+"/events.tsv.gz","rt"):
        r=l.rstrip("\n").split("\t")
        if r[1]!="state": continue
        t=int(r[0])//1000
        if r[7].startswith("pos:") and r[6]=="574":
            x,y,z=map(float,r[7][4:].split(",")); pos.setdefault(t,{})[r[2]]=(x,y,z)
        elif r[7].startswith("resource:"):
            comb.setdefault(t,{})[r[2]]="in_combat=true" in r[7]
    eps=[]; last={}
    ts=sorted(pos)
    for t in ts:
        if t-6 not in pos: continue
        a,b=pos[t-6],pos[t]
        if "1051" not in a or "1051" not in b: continue
        if math.dist(a["1051"][:2],b["1051"][:2])>2: continue
        for m in b:
            if m=="1051" or m not in a: continue
            if comb.get(t,{}).get(m): continue
            g0=math.dist(a[m][:2],a["1051"][:2]); g1=math.dist(b[m][:2],b["1051"][:2])
            if g1-g0>=12 and t-last.get(m,-99)>20:
                last[m]=t; eps.append((t,m,round(g0),round(g1),tuple(round(v) for v in b["1051"][:2]),tuple(round(v) for v in b[m][:2])))
    print(d.split("investigations/")[-1], len(eps)); [print("   ",e) for e in eps]
