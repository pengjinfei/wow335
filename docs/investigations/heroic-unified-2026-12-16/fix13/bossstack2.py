"""bossstack.py split by whether the tank ranged-pulled the boss ("pull start - OK" within 6 s before its first engage).
Per boss pull: where the non-tanks stand 5 s after the boss first engages, and what they take in the first 12 s.
usage: bossstack.py <routes dir> <batch dir>...   -> one line per (era, dungeon, boss)"""
import sys,glob,gzip,json,math,re,collections,statistics as st
routes=sys.argv[1]; boss={}
for f in glob.glob(routes+"/*.route"):
    for l in open(f):
        m=re.match(r"boss \d+ .*entry=(\d+).*# 1x(.*)",l)
        if m: boss[m.group(1)]=m.group(2).strip()
def ERA(bd):
    try: n=[v for k,v in json.load(open(bd+"/inputs.json")).items() if "bin" in k.lower()][0]
    except Exception: return "0 older"
    m=re.search(r"ws-m(\d+)-",n); k=int(m.group(1)) if m else 0
    return "2 m12-13" if k>=12 else "1 m10-11" if k>=10 else "0 older"
rows=collections.defaultdict(list)
for bd in sys.argv[2:]:
    b=bd.rstrip("/").split("/")[-1]
    for lane in sorted(glob.glob(bd+"/realm*")):
        try: dg=json.load(open(lane+"/terminal.json"))["scenario"].split("-")[1]
        except Exception: continue
        pos={}; members=set(); open_={}; lastpull=-10**9  # creature guid -> [t0, entry, snapped, dmg]
        for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
            c=line.rstrip("\n").split("\t")
            if len(c)<8: continue
            t=int(c[0])
            if "pull start - OK" in line: lastpull=t
            if c[1]=="state" and c[7].startswith("pos:"):
                g=int(c[2]); members.add(g)
                try: pos[g]=tuple(map(float,c[7][4:].split()[0].split(",")[:2]))
                except Exception: pass
            elif c[1]=="state" and c[5] in boss and c[7].startswith("creature_engage:") and c[5] not in [o[1] for o in open_.values()]:
                open_[c[2]]=[t,c[5],None,0,t-lastpull<=6000]
            elif c[1]=="damage" and c[2] in open_ and t-open_[c[2]][0]<=12000 and c[3].isdigit() and int(c[3]) in members and int(c[3])!=min(members):
                open_[c[2]][3]+=int(c[6])
            for o in open_.values():
                if o[2] is None and t-o[0]>=5000 and members:
                    tank=min(members)
                    o[2]=[math.dist(pos[tank],pos[g]) for g in (tank+1,tank+3,tank+4) if g in pos and tank in pos]
        for t0,e,d,dmg,pulled in open_.values():
            if d: rows[(ERA(bd.rstrip('/')),dg,boss[e],'pulled' if pulled else 'walk-in')].append((min(d),dmg))
for k in sorted(rows,key=lambda k:(k[1],k[2],k[0],k[3])):
    v=rows[k]; print("%-9s %-6s %-28s %-7s n %3d  nearest caster<=5yd of tank at +5s: %3d  non-tank dmg first 12 s median %6d"%(k[0],k[1],k[2][:28],k[3],len(v),sum(x[0]<=5 for x in v),st.median(x[1] for x in v)))
