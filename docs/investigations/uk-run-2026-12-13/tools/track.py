import gzip,sys
# usage: track.py dir victim death_s [step]
d,v,t=sys.argv[1],sys.argv[2],float(sys.argv[3]); step=int(sys.argv[4]) if len(sys.argv)>4 else 3
out={}
prog=None
for l in gzip.open(d+"/events.tsv.gz","rt"):
    r=l.rstrip("\n").split("\t")
    ts=int(r[0])/1000
    if ts<t-40 or ts>t+0.5: continue
    if r[1]=="state" and r[7].startswith("route_progress"): prog=r[7]
    if r[1]=="state" and r[7].startswith("pos:") and r[2] in (v,"1051"):
        s=int(ts)
        if s%step==0: out.setdefault(s,{})[r[2]]=r[7][4:20]
for s in sorted(out): print(s, "tank",out[s].get("1051"), "victim",out[s].get(v))
print(prog)
