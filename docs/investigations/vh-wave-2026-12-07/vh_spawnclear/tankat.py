import gzip, sys, math
P=[(1877.51,850.104,44.66),(1918.37,853.437,47.16),(1936.07,803.198,53.37),(1927.61,758.436,51.45),(1890.64,753.471,48.72),(1908.31,809.657,38.70)]
f=sys.argv[1]; times=[int(x) for x in sys.argv[2:]]
pos={}
for line in gzip.open(f,"rt"):
    c=line.rstrip("\n").split("\t")
    if len(c)>7 and c[1]=="state" and c[7].startswith("pos:") and c[2].startswith("111"):
        pos[(int(c[0])//1000,c[2])]=tuple(map(float,c[7][4:].split(",")))
for t in times:
    for s in (t-12,t-8,t-4,t-1):
        tk=pos.get((s,"1111"))
        o={u:pos.get((s,u)) for u in ("1112","1113","1114","1115")}
        if not tk: continue
        near=min(range(6),key=lambda i:math.dist(tk,P[i]))
        print(t,s,"tank->nearest portal",near,round(math.dist(tk,P[near]),1),"others->tank",[round(math.dist(v,tk)) if v else None for v in o.values()])
