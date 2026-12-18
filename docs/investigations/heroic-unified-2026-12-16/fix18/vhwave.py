"""Violet Hold: portal waves (invaders, elite squads) that went for someone other than the tank first.

usage: vhwave.py <data dir holding batch dirs>   (every Violet Hold realm dir under it)
Per wave: the victim's distance to where the wave engaged 10, 6, 3 and 0 s before, the tank's at 0 s, whether victim
and tank were in combat 6, 3 and 1 s before. "tankAtSpawn": the tank within 8 yd of that point and the victim within
23 yd - the tank was on the portal and the wave still took another. Of those, "arriving_victim-_tank-" is a member
walking up out of combat to a tank waiting there, "arriving_victim-_tankC" one walking up to a tank already fighting.
"""
import glob,gzip,json,sys,math,collections,bisect
ADDS={"30661","30961","30662","30962","30663","30918","30664","30963","30666","30667","30668","32191"}
ROLE="abcde"; N=["tank","priest","rogue","mage","shaman"]
tot=collections.Counter()
for lane in sorted(glob.glob(sys.argv[1]+"/*/realm*")):
    try:
        if json.load(open(lane+"/terminal.json"))["scenario"].split("-")[1]!="vh": continue
    except Exception: continue
    tank=None; pos=collections.defaultdict(list); comb=collections.defaultdict(list); eng=[]; deaths=[]
    for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
        c=line.rstrip("\n").split("\t")
        if len(c)<8: continue
        t=int(c[0])/1000
        if c[7].startswith("pos:"):
            g=int(c[2])
            if tank is None: tank=g
            if tank<=g<=tank+4:
                x,y,z=c[7][4:].split(",")[:3]; pos[g-tank].append((t,float(x),float(y)))
        elif c[7].startswith("resource:") and tank is not None and tank<=int(c[2])<=tank+4:
            comb[int(c[2])-tank].append((t,"in_combat=true" in c[7]))
        elif c[5] in ADDS and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
            f=dict(k.split("=",1) for k in c[7][16:].split(" ") if "=" in k)
            px,py=f["pos"].split(",")[:2]
            eng.append((t,ROLE.index(f["victim"][6]) if len(f["victim"])>6 and f["victim"][6] in ROLE else -1,float(f["victim_dist"]),float(px),float(py)))
        elif c[1]=="death" and tank is not None and c[2].isdigit() and tank<=int(c[2])<=tank+4:
            deaths.append((t,int(c[2])-tank))
    waves=[]
    for e in eng:
        if waves and e[0]-waves[-1][-1][0]<1.5: waves[-1].append(e)
        else: waves.append([e])
    def at(r,t):
        p=pos[r]; i=bisect.bisect_right(p,(t,9e9,9e9))-1
        return p[max(i,0)] if p else None
    tot["runs"]+=1; tot["waves"]+=len(waves)
    for w in waves:
        nt=[e for e in w if e[1]>0]
        if not nt: continue
        tot["nontank"]+=1
        t0,r,d,px,py=nt[0]
        dd=[]
        for back in (10,6,3,0):
            p=at(r,t0-back); dd.append(math.hypot(p[1]-px,p[2]-py) if p else -1)
        tp=at(0,t0); td=math.hypot(tp[1]-px,tp[2]-py)
        def cb(r,t):
            p=comb[r]; i=bisect.bisect_right(p,(t,True))-1
            return "C" if p and p[max(i,0)][1] else "-"
        cs="victim combat -6/-3/-1: "+cb(r,t0-6)+cb(r,t0-3)+cb(r,t0-1)+" tank -6/-3/-1: "+cb(0,t0-6)+cb(0,t0-3)+cb(0,t0-1)
        kind="arriving" if dd[1]-dd[3]>8 or (dd[0]>30 and dd[3]<23) else ("leaving" if dd[3]-dd[2]>4 else "standing")
        tot[kind]+=1
        died=[N[x[1]] for x in deaths if 0<=x[0]-t0<15 and x[1]==r]
        if died: tot["died"]+=1
        print(f"{lane.split('/')[-2]}/{lane.split('/')[-1]} {t0:6.0f}s {N[r]:6s} engaged at {d:4.1f} yd by {len(nt)}/{len(w)} | his dist to spawn -10s {dd[0]:4.0f} -6s {dd[1]:4.0f} -3s {dd[2]:4.0f} 0s {dd[3]:4.0f} | tank {td:4.0f} | {kind} | {cs} {'DIED' if died else ''}")
        if td<=8 and dd[3]<23: tot['tankAtSpawn_'+kind+'_victim'+cb(r,t0-3)+'_tank'+cb(0,t0-3)]+=1; tot['tankAtSpawn']+=1
        if td<=8 and dd[3]<23 and died: tot['tankAtSpawn_died']+=1
print("TOTAL "+" ".join(f"{k}={v}" for k,v in sorted(tot.items())))
