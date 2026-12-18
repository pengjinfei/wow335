"""Boss engages preceded within 6 s by the tank's "pull start - OK", by binary era and dungeon.
usage: bosspull.py <routes dir> <batch dir>..."""
import sys,glob,gzip,json,re,collections
routes=sys.argv[1]; boss=set()
for f in glob.glob(routes+"/*.route"):
    for l in open(f):
        m=re.match(r"boss \d+ .*entry=(\d+)",l)
        if m: boss.add(m.group(1))
def era(bd):
    try: n=[v for k,v in json.load(open(bd+"/inputs.json")).items() if "bin" in k.lower()][0]
    except Exception: return "0 older"
    m=re.search(r"ws-m(\d+)-",n); k=int(m.group(1)) if m else 0
    return "2 m12-13" if k>=12 else "1 m10-11" if k>=10 else "0 older"
n=collections.Counter(); p=collections.Counter()
for bd in sys.argv[2:]:
    bd=bd.rstrip("/")
    for lane in glob.glob(bd+"/realm*"):
        try: dg=json.load(open(lane+"/terminal.json"))["scenario"].split("-")[1]
        except Exception: continue
        last=-10**9; seen=set()
        for line in gzip.open(lane+"/events.tsv.gz","rt",errors="replace"):
            if "pull start - OK" in line: last=int(line.split("\t",1)[0])
            elif "creature_engage:" in line:
                c=line.split("\t")
                if c[5] in boss and c[5] not in seen:
                    seen.add(c[5]); k=(era(bd),dg); n[k]+=1; p[k]+=int(c[0])-last<=6000
for k in sorted(n,key=lambda k:(k[1],k[0])): print("%-9s %-6s boss engages %3d  ranged-pulled by the tank %3d"%(k[0],k[1],n[k],p[k]))
