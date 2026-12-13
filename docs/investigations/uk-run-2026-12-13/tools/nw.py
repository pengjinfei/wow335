import gzip,sys,math
# For each run: while tank within 6 yd of (377,-26), list members that come within 18 yd of pack206 (331.6,0.8) or pack214 (347.6,4.6) / 196 etc.
P206=(331.6,0.8); P214=(347.6,4.6)
for d in sys.argv[1:]:
    pos={}; first={}
    for l in gzip.open(d+"/events.tsv.gz","rt"):
        r=l.rstrip("\n").split("\t")
        if r[1]!="state" or not r[7].startswith("pos:"): continue
        if r[6]!="574": continue
        t=int(r[0])//1000
        x,y,z=map(float,r[7][4:].split(","))
        pos.setdefault(t,{})[r[2]]=(x,y)
    hits={}
    for t in sorted(pos):
        tk=pos[t].get("1051")
        if not tk or math.dist(tk,(377,-26))>6: continue
        for m,p in pos[t].items():
            if m=="1051": continue
            d206=math.dist(p,P206); d214=math.dist(p,P214)
            if min(d206,d214)<20:
                hits.setdefault(m,(t,round(d206,1),round(d214,1),round(math.dist(p,tk),1)))
    print(d.split("investigations/")[-1], hits)
