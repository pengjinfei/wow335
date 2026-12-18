import sys,glob,gzip,json,collections,math
role=["tank","priest","rogue","mage","shaman"]; n=0; land=collections.Counter(); far=collections.Counter(); casts=0; emfh=collections.Counter(); dead=collections.Counter()
for d in sys.argv[1:]:
    for lane in sorted(glob.glob(d+"/realm*")):
        try:
            if json.load(open(lane+"/terminal.json"))["scenario"].split("-")[1]!="up": continue
        except Exception: continue
        n+=1; tank=None; pos=collections.defaultdict(list); on=[]; deaths=[]
        for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
            if "\tpos:" in line:
                c=line.split("\t"); g=int(c[2])
                if tank is None: tank=g
                if tank<=g<=tank+4: x,y=c[7][4:].split(",")[:2]; pos[g].append((int(c[0])/1000,float(x),float(y)))
            elif "\t49106\t" in line or "\t59752\t" in line:
                c=line.split("\t")
                if c[1]=="spell" and c[4]=="49106": casts+=1
                elif c[1]=="spell" and c[4]=="59752" and tank is not None: emfh[role[int(c[2])-tank]]+=1
                elif c[4]=="49106" and c[7].startswith("aura:on") and tank is not None and tank<=int(c[2])<=tank+4: on.append((int(c[0])/1000,int(c[2])))
            elif "\tdeath\t" in line:
                c=line.split("\t")
                if tank is not None and tank<=int(c[2])<=tank+4: deaths.append(int(c[0])/1000)
        for t,g in on:
            r=role[g-tank]; land[r]+=1
            a=[p for p in pos[g] if t-1.2<=p[0]<=t]; b=[p for p in pos[g] if t<p[0]<=t+5]
            if a and b and max(math.hypot(p[1]-a[-1][1],p[2]-a[-1][2]) for p in b)>=15: far[r]+=1
            if any(t<=x<=t+20 for x in deaths): dead[r]+=1
print("runs",n,"Terrify casts",casts,"landed",dict(land),"ran >=15 yd",dict(far),"a death within 20 s after",dict(dead),"EMFH casts",dict(emfh))
