import gzip, glob, sys, re, collections, math
TRASH={"30661","30961","30662","30962","30663","30918","30664","30963"}
ELITE={"30666","30667","30668","32191"}
KEEP={"30660","30695","30893"}
P=[(1877.51,850.104,44.66),(1918.37,853.437,47.16),(1936.07,803.198,53.37),(1927.61,758.436,51.45),(1890.64,753.471,48.72),(1908.31,809.657,38.70)]
cat=collections.Counter(); rows=[]
for b in sys.argv[1:]:
    for f in sorted(glob.glob(b+"/batch/realm*/events.tsv.gz")):
        first={}; ent={}; dmg=[]; deaths=[]; pos={}
        for line in gzip.open(f,"rt"):
            c=line.rstrip("\n").split("\t")
            if len(c)<8: continue
            t=int(c[0])
            if c[1]=="state":
                if c[7].startswith("unit:"):
                    first.setdefault(c[2],t); ent[c[2]]=c[5]
                elif c[7].startswith("pos:") and c[2].startswith("111"):
                    pos[c[2]]=tuple(map(float,c[7][4:].split(",")))
                elif c[7].startswith("resource:") and c[2].startswith("111") and "alive=false" in c[7] and (not deaths or deaths[-1][1]!=c[2] or t-deaths[-1][0]>60000):
                    if not any(d[1]==c[2] and t-d[0]<60000 for d in deaths): deaths.append((t,c[2],pos.get(c[2])))
            elif c[1]=="damage" and c[3].startswith("111") and c[3]!="1111":
                dmg.append((t,c[3],c[2],int(c[6] or 0)))
        for t,v,p in deaths:
            src=collections.Counter()
            for dt,dv,s,a in dmg:
                if dv==v and t-10000<=dt<=t: src[s]+=a
            if not src: continue
            top=src.most_common(1)[0][0]; e=ent.get(top,"self" if top==v else "?")
            age=(t-first.get(top,t))//1000
            k="keeper trash" if e in TRASH else "elite squad" if e in ELITE else "keeper" if e in KEEP else "self(reflect)" if e=="self" else "other:"+e
            d=min(math.dist(p,q) for q in P) if p else -1
            cat[k]+=1; rows.append((b,f.split("/")[-2],t//1000,v,k,age,round(d)))
for r in rows: print(*r)
print(cat)
