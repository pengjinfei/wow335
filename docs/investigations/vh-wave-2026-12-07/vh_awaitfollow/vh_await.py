import gzip, glob, sys, math, statistics as st
P=[(1877.51,850.104,44.66),(1918.37,853.437,47.16),(1936.07,803.198,53.37),(1927.61,758.436,51.45),(1890.64,753.471,48.72),(1908.31,809.657,38.70)]
M=("1112","1113","1114","1115")
for b in sys.argv[1:]:
    d=[]
    for f in sorted(glob.glob(b+"/batch/realm*/events.tsv.gz")):
        pos={}; comb={}
        for line in gzip.open(f,"rt"):
            c=line.rstrip("\n").split("\t")
            if len(c)<8 or c[1]!="state" or c[2] not in ("1111",)+M: continue
            s=int(c[0])//1000
            if c[7].startswith("pos:"): pos[(s,c[2])]=tuple(map(float,c[7][4:].split(",")))
            elif c[7].startswith("resource:"): comb[(s,c[2])]="in_combat=true" in c[7]
        for (s,u),t in pos.items():
            if u!="1111" or comb.get((s,u),True): continue
            if min(math.dist(t,p) for p in P[:5])>10: continue  # tank waiting at an edge portal, out of combat
            o=[math.dist(pos[(s,v)],t) for v in M if (s,v) in pos]
            if o: d.append(st.median(o))
    print(b, "await seconds", len(d), "others->tank median", round(st.median(d),1), ">20yd", f"{sum(x>20 for x in d)/len(d):.0%}")
