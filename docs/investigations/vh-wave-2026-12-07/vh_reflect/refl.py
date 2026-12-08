import gzip, glob, sys, collections
for b in sys.argv[1:]:
    by=collections.Counter(); kinds=collections.Counter()
    for f in sorted(glob.glob(b+"/batch/realm*/events.tsv.gz")):
        aura={}  # unit -> list of (start,end)
        casts=[]
        for line in gzip.open(f,"rt"):
            c=line.rstrip("\n").split("\t")
            if len(c)<8: continue
            t=int(c[0])
            if c[1]=="state" and c[4]=="60158" and c[7].startswith("aura:on"):
                left=int(c[7].split("left=")[1].split()[0]); mx=int(c[7].split("max=")[1].split()[0])
                aura.setdefault(c[2],[]).append((t-(mx-left), t+left))
            if c[1]=="spell" and c[2] in ("1114","1115") and "miss=11" in c[7]:
                cm=int(c[7].split("cast_ms=")[1].split()[0])
                casts.append((t,c[3],c[4],cm))
        for t,dst,sp,cm in casts:
            w=aura.get(dst,[])
            on_at_start=any(s<=t-cm<=e for s,e in w)
            on_at_hit=any(s<=t<=e+500 for s,e in w)
            kinds[("aura at cast start" if on_at_start else "applied mid-cast" if on_at_hit else "no 60158 seen")]+=1
            by[sp]+=1
    print(b, dict(kinds), by.most_common(8))
