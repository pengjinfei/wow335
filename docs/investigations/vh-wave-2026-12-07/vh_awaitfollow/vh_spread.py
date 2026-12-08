import gzip, glob, sys, math, statistics as st
P=[(1877.51,850.104,44.66),(1918.37,853.437,47.16),(1936.07,803.198,53.37),(1927.61,758.436,51.45),(1890.64,753.471,48.72),(1908.31,809.657,38.70)]
M=("1112","1113","1114","1115")
for b in sys.argv[1:]:
    spans=[]
    for f in sorted(glob.glob(b+"/batch/realm*/events.tsv.gz")):
        pos={}; comb={}
        for line in gzip.open(f,"rt"):
            c=line.rstrip("\n").split("\t")
            if len(c)<8 or c[1]!="state" or c[2] not in ("1111",)+M: continue
            s=int(c[0])//1000
            if c[7].startswith("pos:"): pos[(s,c[2])]=tuple(map(float,c[7][4:].split(",")))
            elif c[7].startswith("resource:"): comb[(s,c[2])]="in_combat=true" in c[7]
        hit=[]
        for (s,u),t in sorted(pos.items()):
            if u!="1111" or comb.get((s,u),True) or min(math.dist(t,p) for p in P[:5])>10: continue
            o=[math.dist(pos[(s,v)],t) for v in M if (s,v) in pos]
            if o and max(o)>30: hit.append(s)
        start=None
        for i,s in enumerate(hit):
            if start is None: start=s
            if i+1==len(hit) or hit[i+1]-s>2:
                spans.append((s-start+1, f.split("/")[-2], start)); start=None
    spans.sort(reverse=True)
    print(b, "spans (farthest>30 yd while tank awaits)", len(spans), "total s", sum(x[0] for x in spans), "longest", spans[:5])
